# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87159 | 0.88076 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 4 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.74970 | 0.75655 |
| 5 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 6 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86191 | 0.87258 |
| 7 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87828 | 0.88972 |
| 8 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.81792 | 0.82994 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76575 | 0.77537 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00419 | +0.00412 |
| 4 | – | 2 | paired | -0.11770 | -0.12009 |
| 6 | – | 3 | paired | -0.00587 | -0.00438 |
| 7 | – | 5 | paired | +0.01069 | +0.01295 |
| 8 | – | 3 | paired | -0.04986 | -0.04702 |
| 9 | – | 5 | paired | -0.10184 | -0.10140 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08980 | -0.08950 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00300 | +0.00423 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.5054 | 1.5928 | – | 24223744 | – |
| 2 | – | – | 15.5056 | 2.0114 | – | – | – |
| 3 | – | – | 9.9051 | 1.8081 | – | – | – |
| 4 | – | – | 3.3459 | 1.6280 | – | 4136960 | – |
| 5 | – | – | 15.2144 | 1.9501 | – | – | – |
| 6 | – | – | 4.6105 | 1.4648 | – | 23080960 | – |
| 7 | – | – | 4.3855 | 2.0933 | – | 24596480 | – |
| 8 | – | – | 3.5235 | 1.3737 | – | 4222976 | – |
| 9 | – | – | 3.2362 | 1.6036 | – | 5836800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
