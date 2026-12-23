# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86926 | 0.87916 |
| 3 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83714 | 0.84940 |
| 5 | unsw-nb15-binary | logistic | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86694 | 0.88033 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 42 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85661 | 0.86846 |
| 8 | unsw-nb15-binary | logistic | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86045 | 0.87119 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82396 | 0.83332 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00186 | +0.00252 |
| 4 | – | 3 | paired | -0.03064 | -0.02756 |
| 5 | – | 3 | paired | -0.00084 | +0.00337 |
| 7 | – | 1 | paired | -0.01079 | -0.00818 |
| 8 | – | 6 | paired | -0.00715 | -0.00558 |
| 9 | – | 6 | paired | -0.04363 | -0.04346 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00204 | +0.00010 |
| logistic | party_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02835 | -0.02640 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.7893 | 2.6054 | – | – | – |
| 2 | – | – | 3.2893 | 2.0057 | – | 25919488 | – |
| 3 | – | – | 8.6767 | 1.6871 | – | – | – |
| 4 | – | – | 3.9756 | 1.4464 | – | 3203072 | – |
| 5 | – | – | 3.5026 | 1.5269 | – | 24240128 | – |
| 6 | – | – | 11.0950 | 1.6895 | – | – | – |
| 7 | – | – | 2.8485 | 1.7205 | – | 3883008 | – |
| 8 | – | – | 4.5736 | 1.4644 | – | 23932928 | – |
| 9 | – | – | 4.7231 | 1.5745 | – | 3182592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
