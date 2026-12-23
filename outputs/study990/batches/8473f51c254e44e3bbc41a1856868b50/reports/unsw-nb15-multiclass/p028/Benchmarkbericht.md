# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15567 | 0.52629 |
| 2 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19517 | 0.55364 |
| 3 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22674 | 0.63253 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.16962 | 0.53022 |
| 5 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 6 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26040 | 0.61727 |
| 7 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.18062 | 0.54506 |
| 8 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.20922 | 0.55930 |
| 9 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 10 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19258 | 0.56814 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.17081 | 0.53241 |
| 12 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 13 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.14224 | 0.52840 |
| 14 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19441 | 0.53680 |
| 15 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.19455 | 0.58311 |
| 16 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.22761 | 0.60458 |
| 17 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.21300 | 0.59873 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.15253 | 0.52741 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.19216 | -0.19105 |
| 2 | – | 9 | paired | -0.15428 | -0.16401 |
| 3 | – | 5 | paired | -0.12109 | -0.08481 |
| 4 | – | 5 | paired | -0.17820 | -0.18713 |
| 6 | – | 5 | paired | -0.08743 | -0.10008 |
| 7 | – | 12 | paired | -0.16808 | -0.17488 |
| 8 | – | 12 | paired | -0.13948 | -0.16064 |
| 10 | – | 9 | paired | -0.15686 | -0.14950 |
| 11 | – | 9 | paired | -0.17863 | -0.18524 |
| 13 | – | 5 | paired | -0.20559 | -0.18894 |
| 14 | – | 12 | paired | -0.15430 | -0.18314 |
| 15 | – | 9 | paired | -0.15490 | -0.13454 |
| 16 | – | 12 | paired | -0.12109 | -0.11536 |
| 17 | – | 9 | paired | -0.13644 | -0.11892 |
| 18 | – | 12 | paired | -0.19617 | -0.19253 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17151 | -0.17665 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.16731 | -0.16636 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.14343 | -0.13416 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12905 | -0.13356 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17027 | -0.16619 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0593 | 0.7317 | – | 3977216 | – |
| 2 | – | – | 6.0368 | 0.7326 | – | 3551232 | – |
| 3 | – | – | 7.2304 | 0.8022 | – | 25825280 | – |
| 4 | – | – | 5.7633 | 0.6964 | – | 3448832 | – |
| 5 | – | – | 42.7919 | 2.0718 | – | – | – |
| 6 | – | – | 23.4492 | 1.5873 | – | 4284416 | – |
| 7 | – | – | 6.9277 | 0.8517 | – | 2691072 | – |
| 8 | – | – | 6.5996 | 0.8443 | – | 3092480 | – |
| 9 | – | – | 46.5141 | 1.9235 | – | – | – |
| 10 | – | – | 8.0494 | 0.7888 | – | 3227648 | – |
| 11 | – | – | 6.6582 | 0.5617 | – | 3534848 | – |
| 12 | – | – | 44.5507 | 3.2162 | – | – | – |
| 13 | – | – | 5.1162 | 0.7618 | – | 4227072 | – |
| 14 | – | – | 5.7571 | 0.5048 | – | 27287552 | – |
| 15 | – | – | 4.8466 | 0.7732 | – | 23728128 | – |
| 16 | – | – | 22.9840 | 1.7262 | – | 3596288 | – |
| 17 | – | – | 22.0075 | 1.7385 | – | 4390912 | – |
| 18 | – | – | 6.0492 | 0.7522 | – | 3330048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
