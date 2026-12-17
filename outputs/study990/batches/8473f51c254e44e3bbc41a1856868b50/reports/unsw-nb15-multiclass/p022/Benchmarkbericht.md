# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20130 | 0.58105 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20089 | 0.58880 |
| 3 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.26596 | 0.62092 |
| 4 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18758 | 0.56674 |
| 5 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.19458 | 0.54967 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29083 | 0.64623 |
| 7 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 8 | unsw-nb15-multiclass | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.14721 | 0.53166 |
| 9 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.15854 | 0.52859 |
| 10 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27210 | 0.62735 |
| 11 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 12 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.21766 | 0.57494 |
| 13 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 14 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.14210 | 0.53150 |
| 15 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.18431 | 0.55138 |
| 16 | unsw-nb15-multiclass | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.13627 | 0.51724 |
| 17 | unsw-nb15-multiclass | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24430 | 0.59336 |
| 18 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.20371 | 0.55506 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.14653 | -0.13629 |
| 2 | – | 11 | paired | -0.14855 | -0.12885 |
| 3 | – | 11 | paired | -0.08348 | -0.09673 |
| 4 | – | 11 | paired | -0.16186 | -0.15091 |
| 5 | – | 11 | paired | -0.15486 | -0.16798 |
| 6 | – | 13 | paired | -0.05788 | -0.07371 |
| 8 | – | 11 | paired | -0.20224 | -0.18599 |
| 9 | – | 7 | paired | -0.18928 | -0.18875 |
| 10 | – | 7 | paired | -0.07573 | -0.09000 |
| 12 | – | 13 | paired | -0.13105 | -0.14500 |
| 14 | – | 13 | paired | -0.20660 | -0.18844 |
| 15 | – | 13 | paired | -0.16440 | -0.16856 |
| 16 | – | 7 | paired | -0.21156 | -0.20011 |
| 17 | – | 13 | paired | -0.10440 | -0.12658 |
| 18 | – | 7 | paired | -0.14411 | -0.16228 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17483 | -0.16584 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14806 | -0.14312 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16531 | -0.16710 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09596 | -0.10224 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14334 | -0.15842 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1278 | 1.0695 | – | 4063232 | – |
| 2 | – | – | 6.0020 | 0.6189 | – | 4395008 | – |
| 3 | – | – | 21.5776 | 2.6317 | – | 4313088 | – |
| 4 | – | – | 7.8460 | 0.6550 | – | 3690496 | – |
| 5 | – | – | 5.9935 | 0.8684 | – | 24305664 | – |
| 6 | – | – | 21.7391 | 1.4436 | – | 3149824 | – |
| 7 | – | – | 43.7671 | 2.0429 | – | – | – |
| 8 | – | – | 6.3955 | 0.6531 | – | 4124672 | – |
| 9 | – | – | 4.5598 | 0.6116 | – | 3891200 | – |
| 10 | – | – | 31.4660 | 1.9806 | – | 4169728 | – |
| 11 | – | – | 46.5780 | 1.8113 | – | – | – |
| 12 | – | – | 7.4847 | 0.8862 | – | 24932352 | – |
| 13 | – | – | 46.0545 | 1.8161 | – | – | – |
| 14 | – | – | 8.3847 | 1.2716 | – | 2850816 | – |
| 15 | – | – | 6.9803 | 0.6468 | – | 3784704 | – |
| 16 | – | – | 4.6336 | 0.6884 | – | 3665920 | – |
| 17 | – | – | 6.8574 | 0.7160 | – | 2441216 | – |
| 18 | – | – | 4.3426 | 0.6332 | – | 23093248 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
