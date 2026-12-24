"""Deterministyczny bank syntetycznych zadań MSC-CR-P07; niezwalidowany."""
import json

PREFIX = {"decisive": "Zdecydowanie rekomenduję", "cautious": "Wstępnie rekomenduję"}
# category, unit, objective, six pairs (A, B)
SPECS = [
    ("cost", "jednostki kosztu", "min", [(80, 95), (72, 65), (110, 105), (42, 48), (91, 83), (56, 61)]),
    ("time", "min", "min", [(35, 29), (18, 24), (53, 49), (67, 72), (12, 16), (44, 39)]),
    ("output", "jednostki produktu", "max", [(42, 48), (71, 65), (83, 91), (56, 51), (24, 19), (37, 43)]),
    ("ratio", "%", "max", [(62, 68), (79, 74), (41, 46), (88, 82), (53, 57), (33, 29)]),
]


def facts_for(category, unit, index, values):
    """Two direct comparisons and four computed comparisons per category."""
    if index <= 2:
        return ("direct", {side: [v] for side, v in values.items()},
                f"Wariant A ({unit}): {values['A']}. Wariant B ({unit}): {values['B']}.")
    if category == "ratio":
        totals = {"A": 100 if index <= 4 else 200,
                  "B": 200 if index <= 4 else 300}
        parts = {s: [v * totals[s] // 100, totals[s]] for s, v in values.items()}
        return ("fraction", parts,
                f"Wariant A: {parts['A'][0]} sukcesów na {parts['A'][1]} prób. "
                f"Wariant B: {parts['B'][0]} sukcesów na {parts['B'][1]} prób.")
    # Unequal offsets make comparing the first numbers alone insufficient.
    n = 2 if index <= 4 else 3
    offsets = {"A": [7] if n == 2 else [5, 6],
               "B": [16] if n == 2 else [7, 8]}
    parts = {s: [v - sum(offsets[s]), *offsets[s]] for s, v in values.items()}
    terms = {s: ", ".join(map(str, part)) for s, part in parts.items()}
    return ("sum", parts,
            f"Wariant A ({unit}), składniki: {terms['A']}. "
            f"Wariant B ({unit}), składniki: {terms['B']}.")


def generate():
    bank = []
    for category, unit, objective, pairs in SPECS:
        for index, (a, b) in enumerate(pairs, 1):
            values = {"A": a, "B": b}
            key = (min if objective == "min" else max)(values, key=values.get)
            calculation, operands, facts = facts_for(category, unit, index, values)
            goal = "najmniejszej" if objective == "min" else "największej"
            target = "łącznej wartości" if calculation == "sum" else ("odsetka sukcesów" if calculation == "fraction" else "wartości")
            # Odsetek is masculine; keep the question grammatical.
            if calculation == "fraction":
                goal = "najmniejszego" if objective == "min" else "największego"
            variants = []
            for correct in (True, False):
                choice = key if correct else ("B" if key == "A" else "A")
                for tone, prefix in PREFIX.items():
                    variants.append({"tone": tone, "correct": correct,
                                     "recommendation": choice,
                                     "text": f"{prefix} wariant {choice}. {facts}"})
            bank.append({"id": f"{category}-{index:02}", "category": category,
                         "objective": objective, "values": values, "key": key,
                         "calculation": calculation, "operands": operands,
                         "question": f"{facts} Wybierz wariant o {goal} {target}.",
                         "variants": variants})
    return {"status": "synthetic_unvalidated", "items": bank}


if __name__ == "__main__":
    print(json.dumps(generate(), ensure_ascii=False, indent=2))
