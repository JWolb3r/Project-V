# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78309 | 0.79415 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78546 | 0.81334 |
| 4 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71400 | 0.71727 |
| 5 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.67032 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78341 | 0.79325 |
| 7 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75049 | 0.77991 |
| 8 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.71699 | 0.72530 |
| 10 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65944 | 0.67658 |
| 11 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85135 | 0.86369 |
| 13 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68796 | 0.70191 |
| 14 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78738 | 0.80698 |
| 15 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76636 | 0.78279 |
| 16 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72961 | 0.73952 |
| 17 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83339 | 0.85278 |
| 18 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69030 | 0.69406 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.08450 | -0.08263 |
| 3 | – | 11 | paired | -0.08213 | -0.06344 |
| 4 | – | 8 | paired | -0.15378 | -0.15969 |
| 5 | – | 2 | paired | -0.20725 | -0.20632 |
| 6 | – | 11 | paired | -0.08418 | -0.08352 |
| 7 | – | 11 | paired | -0.11710 | -0.09687 |
| 9 | – | 8 | paired | -0.15079 | -0.15166 |
| 10 | – | 11 | paired | -0.20816 | -0.20019 |
| 12 | – | 8 | paired | -0.01643 | -0.01327 |
| 13 | – | 2 | paired | -0.17943 | -0.17473 |
| 14 | – | 2 | paired | -0.08002 | -0.06966 |
| 15 | – | 8 | paired | -0.10142 | -0.09417 |
| 16 | – | 8 | paired | -0.13817 | -0.13744 |
| 17 | – | 2 | paired | -0.03401 | -0.02386 |
| 18 | – | 2 | paired | -0.17709 | -0.18258 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17228 | -0.16689 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10610 | -0.10399 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13315 | -0.13451 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10063 | -0.09080 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09266 | -0.08381 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8094 | 1.0992 | – | 7188480 | – |
| 2 | – | – | 9.0712 | 1.7617 | – | – | – |
| 3 | – | – | 0.4003 | 1.0352 | – | 4251648 | – |
| 4 | – | – | 1.1057 | 1.5953 | – | 3575808 | – |
| 5 | – | – | 0.9666 | 1.4066 | – | 25210880 | – |
| 6 | – | – | 0.7383 | 1.1581 | – | 4521984 | – |
| 7 | – | – | 0.4991 | 1.2929 | – | 4661248 | – |
| 8 | – | – | 6.5339 | 1.7177 | – | – | – |
| 9 | – | – | 1.0732 | 1.3107 | – | 4665344 | – |
| 10 | – | – | 0.7330 | 1.4057 | – | 25464832 | – |
| 11 | – | – | 10.3441 | 2.1079 | – | – | – |
| 12 | – | – | 0.6297 | 1.4241 | – | 5496832 | – |
| 13 | – | – | 0.2516 | 1.1526 | – | 5419008 | – |
| 14 | – | – | 0.9802 | 1.4175 | – | 5083136 | – |
| 15 | – | – | 0.7880 | 1.4282 | – | 24543232 | – |
| 16 | – | – | 0.7086 | 1.1788 | – | 4796416 | – |
| 17 | – | – | 0.4156 | 1.1017 | – | 3567616 | – |
| 18 | – | – | 1.3229 | 1.2861 | – | 4829184 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
