# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22145 | 0.56548 |
| 2 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24697 | 0.60582 |
| 3 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22709 | 0.57470 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16463 | 0.53862 |
| 5 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 6 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20833 | 0.59634 |
| 7 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.15829 | 0.50538 |
| 9 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 10 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30292 | 0.68415 |
| 11 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22272 | 0.62914 |
| 12 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.21043 | 0.59300 |
| 13 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24303 | 0.60386 |
| 14 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23500 | 0.57680 |
| 15 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22814 | 0.58374 |
| 16 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18143 | 0.54530 |
| 17 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23576 | 0.60139 |
| 18 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27466 | 0.68249 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.12637 | -0.15187 |
| 2 | – | 5 | paired | -0.10086 | -0.11153 |
| 3 | – | 5 | paired | -0.12073 | -0.14264 |
| 4 | – | 9 | paired | -0.18408 | -0.18132 |
| 6 | – | 9 | paired | -0.14037 | -0.12360 |
| 8 | – | 5 | paired | -0.18953 | -0.21196 |
| 10 | – | 5 | paired | -0.04490 | -0.03319 |
| 11 | – | 9 | paired | -0.12598 | -0.09080 |
| 12 | – | 7 | paired | -0.13901 | -0.12465 |
| 13 | – | 7 | paired | -0.10642 | -0.11379 |
| 14 | – | 9 | paired | -0.11370 | -0.14314 |
| 15 | – | 7 | paired | -0.12130 | -0.13390 |
| 16 | – | 7 | paired | -0.16801 | -0.17235 |
| 17 | – | 7 | paired | -0.11368 | -0.11626 |
| 18 | – | 9 | paired | -0.07404 | -0.03745 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14012 | -0.13834 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14132 | -0.13916 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13897 | -0.15712 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09723 | -0.09020 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10536 | -0.10466 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4444 | 1.5299 | – | 25747456 | – |
| 2 | – | – | 6.5164 | 1.4432 | – | 3682304 | – |
| 3 | – | – | 8.9091 | 1.8898 | – | 4935680 | – |
| 4 | – | – | 11.2986 | 1.1090 | – | 4792320 | – |
| 5 | – | – | 41.4763 | 1.7138 | – | – | – |
| 6 | – | – | 8.8754 | 1.2855 | – | 3620864 | – |
| 7 | – | – | 44.4282 | 2.2631 | – | – | – |
| 8 | – | – | 9.3685 | 1.5194 | – | 2981888 | – |
| 9 | – | – | 45.9556 | 2.4835 | – | – | – |
| 10 | – | – | 7.7101 | 1.7208 | – | 5533696 | – |
| 11 | – | – | 9.6448 | 1.8611 | – | 25931776 | – |
| 12 | – | – | 11.4256 | 1.3611 | – | 3264512 | – |
| 13 | – | – | 8.9844 | 1.4957 | – | 5734400 | – |
| 14 | – | – | 9.9159 | 1.9620 | – | 3612672 | – |
| 15 | – | – | 7.9226 | 1.7130 | – | 5492736 | – |
| 16 | – | – | 9.8181 | 1.3912 | – | 24154112 | – |
| 17 | – | – | 7.8194 | 2.0815 | – | 2338816 | – |
| 18 | – | – | 6.2734 | 1.7391 | – | 3706880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
