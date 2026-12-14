"""T04 synthetic composite DGP; no participant data or clinical calibration."""
from dataclasses import dataclass
import random

from simulate import inference, truth


@dataclass(frozen=True)
class Config:
    availability: float = .8
    selection: float = .2
    carryover: float = .1
    retention: float = 0.
    d0: float = .03
    d1: float = .15
    heterogeneity: float = .06
    stop_base: float = .05
    stop_action: float = .02
    stop_context: float = .02
    withdrawal: float = .02
    withdrawal_stop: float = .2
    joint_loss: float = .1
    component_loss: float = 0.
    execution_failure: float = 0.
    mechanism: str = 'MCAR'

    def __post_init__(self):
        for name in ('availability', 'retention', 'stop_base', 'withdrawal',
                     'withdrawal_stop', 'joint_loss', 'component_loss', 'execution_failure'):
            if not 0 <= getattr(self, name) <= 1:
                raise ValueError(name)
        if self.mechanism not in ('MCAR', 'MAR', 'MAR_H', 'MNAR'):
            raise ValueError('mechanism')


def prob(x):
    return min(1., max(0., x))


def composite(y, stop):
    """y: 0, 1 or None; stop: True, False or None (unknown)."""
    if stop is True or y == 0:
        return 0
    return 1 if y == 1 and stop is False else None


def classify_y(y, stop, execution_failure, outcome_loss):
    """Observed status; execution incident has an independent incident log."""
    if y is not None:
        return 'OBSERVED'
    if execution_failure:
        return 'TRUNCATED'
    if stop is True:
        return 'TRUNCATED_AMBIGUOUS' if outcome_loss else 'TRUNCATED'
    return 'MISSING' if stop is False else 'UNRESOLVED'


def schedule(rng):
    """Two sessions, five 2+2 blocks each; independent from allocation RNG."""
    for _ in range(10):
        block = [0, 0, 1, 1]
        rng.shuffle(block)
        yield from block


@dataclass(frozen=True)
class Opportunity:
    i: int
    t: int
    x: int
    c: int
    status: str
    last_a: float
    a: int | None = None
    p0: float | None = None
    p1: float | None = None
    y: int | None = None
    y_status: str | None = None
    stop: bool | None = None
    w: int | None = None
    latent_w: int | None = None
    actual_stop: bool | None = None
    execution_failure: bool = False
    joint_loss: bool = False


def generate(n, cfg, seed):
    """All 40 planned slots retained. W risks assume functioning execution.

    STOP ends the session; withdrawal is monotone. Session 2 re-entry is a
    synthetic assumption, not authorization. Latent W drives DGP selection even after an execution failure;
    this is not observed history. MNAR deliberately uses latent W. The
    reference contrasts repair execution in the current window only, on
    histories generated with failures, not on globally repaired trajectories.
    """
    if n < 1:
        raise ValueError('n')
    rng = random.Random(seed)
    contexts = random.Random(seed ^ 0x574354)
    people = []
    for i in range(n):
        x = rng.choice((-1, 1))
        u = rng.uniform(-1, 1)
        last_a = last_w = .5
        withdrawn = ended = False
        rows = []
        for t, c in enumerate(schedule(contexts)):
            if t == 20:
                ended = False
                last_a = .5 + cfg.retention * (last_a - .5)
                last_w = .5 + cfg.retention * (last_w - .5)
            ui, ua, uy, us, ut, uf, ul, uly, uls, ud = (rng.random() for _ in range(10))
            if withdrawn or ended:
                status = 'WITHDRAWN' if withdrawn else 'SESSION_ENDED'
                rows.append(Opportunity(i, t, x, c, status, last_a))
                continue
            if ui >= prob(cfg.availability + cfg.selection * (last_w - .5)):
                rows.append(Opportunity(i, t, x, c, 'UNAVAILABLE', last_a))
                continue
            a = int(ua < .5)
            y0 = prob(.46 + .08*x + .07*u + .06*c + cfg.carryover*(last_a-.5))
            y1 = prob(y0 + (cfg.d1 if c else cfg.d0) + cfg.heterogeneity*(x+u)/2)
            s0 = prob(cfg.stop_base + cfg.stop_context*c)
            s1 = prob(s0 + cfg.stop_action)
            p0, p1 = y0*(1-s0), y1*(1-s1)
            success = uy < (y1 if a else y0)
            stop = us < (s1 if a else s0)
            # Synthetic candidate success at 20 s; uniform STOP time in 30 s.
            # Ties are resolved in favour of STOP. This is not a timing model.
            early_stop = stop and ut*30 <= 20
            failure = not stop and uf < cfg.execution_failure
            latent_w = int(success and not stop)
            y = None if failure or (stop and (early_stop or not success)) else int(success)
            known_stop = stop
            loss = cfg.joint_loss
            if cfg.mechanism == 'MAR':
                loss *= .5 + .5*c + .5*a
            elif cfg.mechanism == 'MAR_H':
                loss *= .5 + .5*c + .5*a + .25*(x+1)
            elif cfg.mechanism == 'MNAR':
                loss *= .5 + latent_w
            joint = ul < prob(loss)
            outcome_loss = joint or uly < cfg.component_loss
            if outcome_loss:
                y = None
            if joint or uls < cfg.component_loss:
                known_stop = None
            y_status = classify_y(y, known_stop, failure, outcome_loss)
            w = composite(y, known_stop)
            rows.append(Opportunity(i, t, x, c, 'ALLOCATED', last_a, a, p0, p1,
                                    y, y_status, known_stop, w, latent_w, stop, failure, joint))
            last_a, last_w = a, latent_w
            ended = stop or failure
            withdrawn = ud < prob(cfg.withdrawal + cfg.withdrawal_stop*stop)
        people.append(rows)
    return people


def estimator_rows(people):
    """Adapter to existing T03 HT/bootstrap/truth; keep empty clusters."""
    return [[(r.i, r.t, r.x, r.c, r.last_a, r.p0, r.p1, r.a, r.w, r.latent_w)
             for r in person if r.status == 'ALLOCATED'] for person in people]


def diagnostics(people):
    """Observed counts and separately labelled synthetic truth, by C,A."""
    fields = ('allocated', 'w_observed', 'w_success', 'stop_observed',
              'stop_unknown', 'execution_incident', 'joint_loss_truth',
              'actual_stop_truth')
    cells = {f'{c}:{a}': dict.fromkeys(fields, 0) for c in (0, 1) for a in (0, 1)}
    not_allocated = {str(c): dict.fromkeys(('UNAVAILABLE', 'SESSION_ENDED', 'WITHDRAWN'), 0)
                     for c in (0, 1)}
    for person in people:
        for r in person:
            if r.status != 'ALLOCATED':
                not_allocated[str(r.c)][r.status] += 1
                continue
            cell = cells[f'{r.c}:{r.a}']
            flags = (True, r.w is not None, r.w == 1, r.stop is True,
                     r.stop is None, r.execution_failure, r.joint_loss, r.actual_stop)
            for k, flag in zip(fields, flags):
                cell[k] += int(flag)
    return dict(cells=cells, not_allocated=not_allocated)


def analyze(people, cfg, bootstrap, seed):
    """Diagnostic estimates only; no H1 decision or empirical qualification.

    Joint MAR with no execution/component loss matches the existing saturated
    q model. Component loss can induce outcome-dependent observation even when
    component loss itself is random. Execution loss needs a hypothetical target.
    """
    rows = estimator_rows(people)
    est, ci, fail = inference(rows, bootstrap, seed, cfg.mechanism == 'MAR_H')
    reference = truth(rows) if len(rows) >= 2 and {r[3] for p in rows for r in p} == {0, 1} else None
    return dict(estimate=est, ci=ci, bootstrap_fail=fail,
                reference_on_histories=reference,
                hypothetical_scenario=cfg.execution_failure > 0,
                execution_failure_realized=any(r.execution_failure for p in people for r in p),
                q_matches_joint_loss_design=(cfg.mechanism != 'MNAR' and
                                             cfg.execution_failure == cfg.component_loss == 0),
                diagnostics=diagnostics(people),
                observation_model_qualified=False, h1_decision=None)
