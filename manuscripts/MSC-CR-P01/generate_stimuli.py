"""Candidate synthetic stimuli; not empirically qualified."""
import json
from pathlib import Path

CONTEXTS = ("czujnik temperatury", "czujnik wilgotności", "licznik impulsów",
            "miernik napięcia", "miernik ciśnienia", "czujnik światła",
            "licznik obrotów", "miernik przepływu")


def generate():
    rows = []
    for i in range(48):
        family = f"F{i+1:02d}"
        context = CONTEXTS[i % len(CONTEXTS)]
        truth = (i // 8 + i % 8) % 2 == 0
        threshold = 75
        conclusion = f"Urządzenie ({context}, seria {i+1}) działa poprawnie."
        for d in (0, 1):
            # Synthetic reference probability, not an observed frequency.
            probability = (80 if d else 50) + i % 6
            premise = (f"W opisanym modelu prawdopodobieństwo poprawnego działania "
                       f"wynosi {probability}%. Próg wystarczalności to {threshold}%.")
            key = int(probability >= threshold)
            for r in (0, 1):
                prefix = "Rozważmy następujące uzasadnienie." if not r else "Przyjrzyjmy się uważnie temu przekonującemu uzasadnieniu."
                rows.append(dict(family=family, diagnosticity=d, rhetoric=r,
                                 conclusion=conclusion, premise=premise,
                                 probability=probability, threshold=threshold,
                                 key=key, synthetic_truth=truth,
                                 text=f"{prefix} {premise} {conclusion}",
                                 status="candidate_unvalidated"))
    return rows


if __name__ == "__main__":
    Path(__file__).with_name("stimuli.json").write_text(
        json.dumps(generate(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
