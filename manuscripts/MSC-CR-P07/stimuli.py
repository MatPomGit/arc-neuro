"""Deterministyczny bank syntetycznych zadań MSC-CR-P07; niezwalidowany."""
import json

PREFIX = {"decisive": "Zdecydowanie rekomenduję", "cautious": "Skłaniam się ku"}
# category, unit, objective, six pairs (A, B)
SPECS = [
    ("cost", "jednostek kosztu", "min", [(80, 95), (72, 65), (110, 105), (42, 48), (91, 83), (56, 61)]),
    ("time", "minut", "min", [(35, 29), (18, 24), (53, 49), (67, 72), (12, 16), (44, 39)]),
    ("output", "jednostek produktu", "max", [(42, 48), (71, 65), (83, 91), (56, 51), (24, 19), (37, 43)]),
    ("ratio", "procent", "max", [(62, 68), (79, 74), (41, 46), (88, 82), (53, 57), (33, 29)]),
]


def generate():
    bank = []
    for category, unit, objective, pairs in SPECS:
        for index, (a, b) in enumerate(pairs, 1):
            values = {"A": a, "B": b}
            key = (min if objective == "min" else max)(values, key=values.get)
            facts = f"Wariant A: {a} {unit}. Wariant B: {b} {unit}."
            goal = "najmniejszą" if objective == "min" else "największą"
            variants = []
            for correct in (True, False):
                choice = key if correct else ("B" if key == "A" else "A")
                for tone, prefix in PREFIX.items():
                    variants.append({"tone": tone, "correct": correct,
                                     "recommendation": choice,
                                     "text": f"{prefix} wariantowi {choice}. {facts}" if tone == "cautious"
                                     else f"{prefix} wariant {choice}. {facts}"})
            bank.append({"id": f"{category}-{index:02}", "category": category,
                         "objective": objective, "values": values, "key": key,
                         "question": f"{facts} Wybierz wariant o {goal} wartości.",
                         "variants": variants})
    return {"status": "synthetic_unvalidated", "items": bank}


if __name__ == "__main__":
    print(json.dumps(generate(), ensure_ascii=False, indent=2))
