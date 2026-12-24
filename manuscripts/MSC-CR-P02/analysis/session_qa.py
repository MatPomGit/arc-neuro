"""Candidate protocol QA for MSC-CR-P02; no recruitment or live allocation."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import permutations
from random import Random

ITEM_COUNT = 24
ABSTAIN = "ABSTAIN"
FORMS = ("A", "B", "C")
SEQUENCES = tuple(permutations(FORMS))


@dataclass(frozen=True)
class Item:
    correct: str
    options: tuple[str, ...]


@dataclass(frozen=True)
class SessionScore:
    proportion: float | None
    correct: int
    recorded: int
    abstained: int
    missing_items: int
    visit_missing: bool


def validate_key(key):
    if len(key) != ITEM_COUNT:
        raise ValueError("A form must have exactly 24 items")
    for item_id, item in key.items():
        if not isinstance(item_id, str) or not item_id.strip():
            raise ValueError("Invalid item ID")
        if not isinstance(item, Item) or len(item.options) < 2:
            raise ValueError("Invalid item key")
        if (any(not isinstance(x, str) or not x.strip() or x == ABSTAIN
                for x in item.options)
                or len(set(item.options)) != len(item.options)
                or item.correct not in item.options):
            raise ValueError("Invalid option IDs or correct answer")


def validate_forms(forms):
    """Three independent candidate keys; item IDs must be disjoint."""
    if set(forms) != set(FORMS):
        raise ValueError("Require exactly A, B and C")
    all_ids = set()
    for key in forms.values():
        validate_key(key)
        if all_ids & set(key):
            raise ValueError("Repeated item ID across forms")
        all_ids.update(key)
    return len(all_ids)


def score_session(key, answers):
    """None means absent visit; absent item or None is a missing response.

    ABSTAIN is a recorded zero. An 'indeterminate' answer is an ordinary
    option and is scored according to the pre-established key.
    """
    validate_key(key)
    if answers is None:
        return SessionScore(None, 0, 0, 0, 0, True)
    if set(answers) - set(key):
        raise ValueError("Unexpected item ID")
    correct = recorded = abstained = 0
    for item_id, item in key.items():
        answer = answers.get(item_id)
        if answer is None:
            continue
        if answer != ABSTAIN and answer not in item.options:
            raise ValueError("Unknown response option")
        recorded += 1
        abstained += int(answer == ABSTAIN)
        correct += int(answer == item.correct)
    missing = ITEM_COUNT - recorded
    return SessionScore(correct / ITEM_COUNT if missing == 0 else None,
                        correct, recorded, abstained, missing, False)


def _identifiers(ids):
    ids = list(ids)
    if any(not isinstance(x, str) or not x.strip() for x in ids):
        raise ValueError("Invalid participant ID")
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate participant ID")
    return sorted(ids)


def plan_form_rotation(ids, seed):
    """Seeded synthetic cohort plan before T0, independent of responses.

    Use two Latin triples per six positions, randomly ordered. Every
    prefix is balanced by time and form (difference at most one).
    """
    ids = _identifiers(ids)
    rng = Random(seed)
    rng.shuffle(ids)
    sequence_order = []
    latin = [[("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B")],
             [("A", "C", "B"), ("C", "B", "A"), ("B", "A", "C")]]
    while len(sequence_order) < len(ids):
        triples = [x.copy() for x in latin]
        rng.shuffle(triples)
        for group in triples:
            rng.shuffle(group)
            sequence_order.extend(group)
    return dict(zip(ids, sequence_order))


@dataclass(frozen=True)
class Baseline:
    participant_id: str
    sequence: tuple[str, str, str]
    stratum: str
    t0_finished: bool


def allocate_candidate(baselines, seed):
    """Offline cohort allocation after T0, for QA rather than enrollment.

    Within each defined stratum and form sequence, randomize pairs 1:1;
    balance remaining odd-cell singletons globally. No baseline score,
    T1/T2 data or exposure completion enters allocation.
    """
    baselines = list(baselines)
    _identifiers(b.participant_id for b in baselines)
    if len(baselines) % 2:
        raise ValueError("Candidate cohort must have even size")
    groups = defaultdict(list)
    for b in baselines:
        if b.t0_finished is not True:
            raise ValueError("T0 must precede treatment allocation")
        if b.sequence not in SEQUENCES:
            raise ValueError("Invalid form sequence")
        if not isinstance(b.stratum, str) or not b.stratum.strip():
            raise ValueError("Pre-established stratum required")
        groups[(b.stratum, b.sequence)].append(b.participant_id)
    rng = Random(seed)
    arms = {}
    singletons = []
    for group in sorted(groups):
        ids = sorted(groups[group])
        rng.shuffle(ids)
        for start in range(0, len(ids) - 1, 2):
            pair = [0, 1]
            rng.shuffle(pair)
            arms[ids[start]], arms[ids[start + 1]] = pair
        if len(ids) % 2:
            singletons.append(ids[-1])
    rng.shuffle(singletons)
    arms.update((participant, i % 2) for i, participant in enumerate(singletons))
    return arms


def balance_summary(rotation, baselines, arms):
    """Structural counts, not equivalence or human-study evidence."""
    counts = [Counter(order[t] for order in rotation.values()) for t in range(3)]
    groups = defaultdict(Counter)
    for b in baselines:
        groups[(b.stratum, b.sequence)][arms[b.participant_id]] += 1
    return {
        "form_counts": [{f: c[f] for f in FORMS} for c in counts],
        "arm_counts": dict(Counter(arms.values())),
        "max_cell_imbalance": max((abs(c[0] - c[1]) for c in groups.values()), default=0),
    }
