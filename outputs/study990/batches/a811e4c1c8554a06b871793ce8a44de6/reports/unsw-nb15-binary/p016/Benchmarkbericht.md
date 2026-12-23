# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.76851 | 0.77696 |
| 3 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73445 | 0.74228 |
| 4 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81243 | 0.82508 |
| 5 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.77508 | 0.78413 |
| 6 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85917 | 0.87139 |
| 7 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86342 | 0.87640 |
| 9 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72352 | 0.72724 |
| 11 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85099 | 0.86430 |
| 12 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72201 | 0.73308 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.09927 | -0.10000 |
| 3 | – | 1 | paired | -0.13295 | -0.13436 |
| 4 | – | 1 | paired | -0.05497 | -0.05156 |
| 5 | – | 7 | paired | -0.09270 | -0.09283 |
| 6 | – | 1 | paired | -0.00822 | -0.00525 |
| 8 | – | 9 | paired | -0.00417 | -0.00038 |
| 10 | – | 9 | paired | -0.14408 | -0.14954 |
| 11 | – | 7 | paired | -0.01679 | -0.01266 |
| 12 | – | 9 | paired | -0.14559 | -0.14370 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02531 | -0.02153 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08386 | -0.08493 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12374 | -0.12363 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.0892 | 1.9160 | – | – | – |
| 2 | – | – | 2.9460 | 1.1942 | – | 3923968 | – |
| 3 | – | – | 3.7092 | 1.8171 | – | 25849856 | – |
| 4 | – | – | 1.5520 | 0.7049 | – | 4739072 | – |
| 5 | – | – | 0.6211 | 0.8046 | – | 24719360 | – |
| 6 | – | – | 0.6096 | 0.5745 | – | 4247552 | – |
| 7 | – | – | 8.5178 | 1.8149 | – | – | – |
| 8 | – | – | 0.4732 | 0.6702 | – | 4308992 | – |
| 9 | – | – | 12.5793 | 1.8493 | – | – | – |
| 10 | – | – | 3.4095 | 1.5954 | – | 4288512 | – |
| 11 | – | – | 1.2040 | 0.6774 | – | 3665920 | – |
| 12 | – | – | 0.5176 | 0.7214 | – | 24432640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
