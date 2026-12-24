"""Candidate synthetic stimuli; not empirically qualified."""
import json
from pathlib import Path

# Six instances in each of eight neutral task domains.
CONTEXTS = (
    ("equipment", "Urządzenie nr {n} działa poprawnie.", "model diagnostyczny urządzeń"),
    ("library", "Pozycja nr {n} jest dostępna na półce.", "model dostępności książek"),
    ("logistics", "Paczka nr {n} dotarła przed terminem.", "model dostaw przesyłek"),
    ("horticulture", "Nasiono nr {n} wykiełkowało.", "model kiełkowania nasion"),
    ("storage", "Plik nr {n} jest zapisany w archiwum.", "model kompletności kopii"),
    ("survey", "Odpowiedź nr {n} została zarejestrowana.", "model rejestracji odpowiedzi"),
    ("workshop", "Element nr {n} mieści się w tolerancji wymiarowej.", "model kontroli wymiarów"),
    ("transport", "Autobus nr {n} przyjechał punktualnie.", "model punktualności przejazdów"),
)
INSTRUCTION = ("Oceń wyłącznie wystarczalność podanych przesłanek według "
               "jawnego progu, nie rzeczywisty stan opisany w twierdzeniu.")


def generate():
    rows = []
    for i in range(48):
        family = f"F{i+1:02d}"
        domain, claim, model = CONTEXTS[i % len(CONTEXTS)]
        truth = (i // 8 + i % 8) % 2 == 0
        threshold = 75
        conclusion = claim.format(n=i // len(CONTEXTS) + 1)
        for d in (0, 1):
            # Synthetic reference probability, not an observed frequency.
            probability = (80 if d else 50) + i % 6
            premise = (f"Źródło: {model}. Prawdopodobieństwo, że poniższe "
                       f"twierdzenie jest prawdziwe, wynosi {probability}%. "
                       f"Próg wystarczalności to {threshold}%.")
            key = int(probability >= threshold)
            for r in (0, 1):
                prefix = ("Oto uzasadnienie." if not r else
                          "Zatrzymajmy się na chwilę. Spójrzmy na liczby.")
                rows.append(dict(family=family, domain=domain, diagnosticity=d, rhetoric=r,
                                 conclusion=conclusion, premise=premise,
                                 probability=probability, threshold=threshold,
                                 key=key, synthetic_truth=truth,
                                 text=f"{INSTRUCTION} {prefix} {premise} {conclusion}",
                                 status="candidate_unvalidated"))
    return rows


if __name__ == "__main__":
    Path(__file__).with_name("stimuli.json").write_text(
        json.dumps(generate(), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
