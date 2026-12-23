# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79226 | 0.99923 |
| 2 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82415 | 0.99932 |
| 2 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88004 | 0.99949 |
| 2 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 2 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89989 | 0.99956 |
| 3 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76025 | 0.99900 |
| 5 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80805 | 0.99910 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |
| 7 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76450 | 0.99916 |
| 7 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77864 | 0.99919 |
| 7 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | knn | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85698 | 0.99937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.02346 | -0.00007 |
| 2 | best_party | 6 | paired | +0.00157 | +0.00002 |
| 2 | cost_aware | 6 | paired | +0.00157 | +0.00002 |
| 2 | diversity_selection | 6 | paired | +0.00157 | +0.00002 |
| 2 | dynamic_selection | 6 | paired | -0.10606 | -0.00032 |
| 2 | equal_weights | 6 | paired | -0.07417 | -0.00023 |
| 2 | exhaustive_selection | 6 | paired | +0.00157 | +0.00002 |
| 2 | forward_selection | 6 | paired | +0.00157 | +0.00002 |
| 2 | learned_weights | 6 | paired | +0.00157 | +0.00002 |
| 2 | stacking | 6 | paired | -0.01829 | -0.00005 |
| 2 | threshold | 6 | paired | +0.00157 | +0.00002 |
| 2 | top_k | 6 | paired | +0.00157 | +0.00002 |
| 4 | – | 1 | paired | -0.13807 | -0.00054 |
| 5 | – | 6 | paired | -0.09028 | -0.00044 |
| 7 | backward_elimination | 3 | paired | -0.06228 | -0.00021 |
| 7 | best_party | 3 | paired | -0.04134 | -0.00018 |
| 7 | cost_aware | 3 | paired | -0.06228 | -0.00021 |
| 7 | diversity_selection | 3 | paired | -0.06228 | -0.00021 |
| 7 | dynamic_selection | 3 | paired | -0.13383 | -0.00039 |
| 7 | equal_weights | 3 | paired | -0.11968 | -0.00035 |
| 7 | exhaustive_selection | 3 | paired | -0.06228 | -0.00021 |
| 7 | forward_selection | 3 | paired | -0.06228 | -0.00021 |
| 7 | learned_weights | 3 | paired | -0.05936 | -0.00019 |
| 7 | stacking | 3 | paired | -0.05936 | -0.00019 |
| 7 | threshold | 3 | paired | -0.06228 | -0.00021 |
| 7 | top_k | 3 | paired | -0.06228 | -0.00021 |
| 8 | backward_elimination | 1 | paired | -0.05065 | -0.00016 |
| 8 | best_party | 1 | paired | -0.02638 | -0.00012 |
| 8 | cost_aware | 1 | paired | -0.02638 | -0.00012 |
| 8 | diversity_selection | 1 | paired | -0.02638 | -0.00012 |
| 8 | dynamic_selection | 1 | paired | -0.10606 | -0.00032 |
| 8 | equal_weights | 1 | paired | -0.06813 | -0.00021 |
| 8 | exhaustive_selection | 1 | paired | -0.02638 | -0.00012 |
| 8 | forward_selection | 1 | paired | -0.02638 | -0.00012 |
| 8 | learned_weights | 1 | paired | -0.02656 | -0.00009 |
| 8 | stacking | 1 | paired | -0.02871 | -0.00009 |
| 8 | threshold | 1 | paired | -0.06228 | -0.00021 |
| 8 | top_k | 1 | paired | -0.02638 | -0.00012 |
| 9 | – | 3 | paired | -0.04134 | -0.00018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08989 | -0.00039 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11532 | -0.00034 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08733 | -0.00026 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02205 | -0.00009 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02812 | -0.00009 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03545 | -0.00011 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04546 | -0.00015 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04100 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6647 | 45.7835 | – | – | – |
| 2 | – | – | 5.9004 | – | backward_elimination 16.2047, best_party 3.8093, cost_aware 6.2501, diversity_selection 4.4486, dynamic_selection 23.4347, equal_weights 21.4898, exhaustive_selection 4.4343, forward_selection 6.2129, learned_weights 23.2247, stacking 26.6464, threshold 4.0905, top_k 4.8855 | 10166272 | – |
| 3 | – | – | 0.7573 | 43.6679 | – | – | – |
| 4 | – | – | 0.1665 | 7.3590 | – | 6918144 | – |
| 5 | – | – | 0.2891 | 4.4514 | – | 9457664 | – |
| 6 | – | – | 0.5479 | 44.9513 | – | – | – |
| 7 | – | – | 5.9829 | – | backward_elimination 6.4768, best_party 3.3947, cost_aware 10.1934, diversity_selection 6.7216, dynamic_selection 35.3545, equal_weights 45.8673, exhaustive_selection 14.4827, forward_selection 14.7871, learned_weights 43.0298, stacking 52.9137, threshold 17.2714, top_k 14.8371 | 10375168 | – |
| 8 | – | – | 6.7445 | – | backward_elimination 34.7355, best_party 6.3550, cost_aware 7.7362, diversity_selection 8.6751, dynamic_selection 35.8037, equal_weights 44.2641, exhaustive_selection 9.0729, forward_selection 11.0906, learned_weights 37.3929, stacking 38.8309, threshold 13.8233, top_k 5.6300 | 10321920 | – |
| 9 | – | – | 0.2035 | 5.1840 | – | 8273920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
