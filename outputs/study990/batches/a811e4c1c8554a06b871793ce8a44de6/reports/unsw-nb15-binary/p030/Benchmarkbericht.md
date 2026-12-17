# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65358 | 0.67440 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59382 | 0.60121 |
| 3 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 4 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72155 | 0.73594 |
| 5 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86798 | 0.88080 |
| 6 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.67046 | 0.68759 |
| 7 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88133 | 0.89672 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71731 | 0.73541 |
| 9 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 10 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64411 | 0.66628 |
| 11 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86766 | 0.88110 |
| 12 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 13 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.69003 |
| 14 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68995 | 0.69388 |
| 15 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66688 | 0.68323 |
| 16 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65176 | 0.67007 |
| 17 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72459 | 0.73201 |
| 18 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72127 | 0.74068 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.21381 | -0.20224 |
| 2 | – | 9 | paired | -0.27396 | -0.27575 |
| 4 | – | 12 | paired | -0.14604 | -0.14083 |
| 5 | – | 3 | paired | +0.00058 | +0.00416 |
| 6 | – | 9 | paired | -0.19732 | -0.18937 |
| 7 | – | 9 | paired | +0.01355 | +0.01976 |
| 8 | – | 12 | paired | -0.15028 | -0.14137 |
| 10 | – | 12 | paired | -0.22348 | -0.21049 |
| 11 | – | 12 | paired | +0.00007 | +0.00432 |
| 13 | – | 3 | paired | -0.18355 | -0.18661 |
| 14 | – | 9 | paired | -0.17783 | -0.18308 |
| 15 | – | 3 | paired | -0.20052 | -0.19341 |
| 16 | – | 9 | paired | -0.21602 | -0.20689 |
| 17 | – | 3 | paired | -0.14281 | -0.14463 |
| 18 | – | 12 | paired | -0.14632 | -0.13609 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.21154 | -0.20070 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.17489 | -0.17086 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.20260 | -0.20124 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16829 | -0.16412 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00473 | +0.00942 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2668 | 0.4729 | – | 2465792 | – |
| 2 | – | – | 0.4789 | 0.6843 | – | 4194304 | – |
| 3 | – | – | 10.8996 | 1.9419 | – | – | – |
| 4 | – | – | 0.1637 | 0.4842 | – | 4231168 | – |
| 5 | – | – | 1.9948 | 1.2443 | – | 26075136 | – |
| 6 | – | – | 0.1707 | 0.5670 | – | 4124672 | – |
| 7 | – | – | 3.5250 | 1.1679 | – | 25174016 | – |
| 8 | – | – | 0.2323 | 0.4701 | – | 3854336 | – |
| 9 | – | – | 8.3501 | 1.7535 | – | – | – |
| 10 | – | – | 0.1561 | 0.6813 | – | 3432448 | – |
| 11 | – | – | 2.6583 | 1.1246 | – | 25391104 | – |
| 12 | – | – | 11.0554 | 1.5788 | – | – | – |
| 13 | – | – | 0.5643 | 0.5258 | – | 4050944 | – |
| 14 | – | – | 0.2257 | 0.4022 | – | 5451776 | – |
| 15 | – | – | 0.2332 | 0.4267 | – | 3129344 | – |
| 16 | – | – | 0.1793 | 0.4520 | – | 4276224 | – |
| 17 | – | – | 0.1685 | 0.4168 | – | 5042176 | – |
| 18 | – | – | 0.5005 | 0.6236 | – | 4243456 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
