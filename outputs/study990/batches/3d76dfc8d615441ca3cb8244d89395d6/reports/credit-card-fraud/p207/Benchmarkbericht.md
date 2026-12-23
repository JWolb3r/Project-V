# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85698 | 0.99937 |
| 2 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76450 | 0.99916 |
| 2 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 2 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 3 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80805 | 0.99910 |
| 5 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 6 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88004 | 0.99949 |
| 6 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 6 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89989 | 0.99956 |
| 7 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76025 | 0.99900 |
| 8 | credit-card-fraud | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84767 | 0.99939 |
| 8 | credit-card-fraud | knn | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86961 | 0.99946 |
| 8 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87195 | 0.99942 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85698 | 0.99937 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.06228 | -0.00021 |
| 2 | best_party | 3 | paired | -0.04134 | -0.00018 |
| 2 | cost_aware | 3 | paired | -0.06228 | -0.00021 |
| 2 | diversity_selection | 3 | paired | -0.06228 | -0.00021 |
| 2 | dynamic_selection | 3 | paired | -0.13383 | -0.00039 |
| 2 | equal_weights | 3 | paired | -0.11968 | -0.00035 |
| 2 | exhaustive_selection | 3 | paired | -0.06228 | -0.00021 |
| 2 | forward_selection | 3 | paired | -0.06228 | -0.00021 |
| 2 | learned_weights | 3 | paired | -0.05936 | -0.00019 |
| 2 | stacking | 3 | paired | -0.05936 | -0.00019 |
| 2 | threshold | 3 | paired | -0.06228 | -0.00021 |
| 2 | top_k | 3 | paired | -0.06228 | -0.00021 |
| 4 | – | 5 | paired | -0.09028 | -0.00044 |
| 6 | backward_elimination | 5 | paired | -0.02346 | -0.00007 |
| 6 | best_party | 5 | paired | +0.00157 | +0.00002 |
| 6 | cost_aware | 5 | paired | +0.00157 | +0.00002 |
| 6 | diversity_selection | 5 | paired | +0.00157 | +0.00002 |
| 6 | dynamic_selection | 5 | paired | -0.10606 | -0.00032 |
| 6 | equal_weights | 5 | paired | -0.07417 | -0.00023 |
| 6 | exhaustive_selection | 5 | paired | +0.00157 | +0.00002 |
| 6 | forward_selection | 5 | paired | +0.00157 | +0.00002 |
| 6 | learned_weights | 5 | paired | +0.00157 | +0.00002 |
| 6 | stacking | 5 | paired | -0.01829 | -0.00005 |
| 6 | threshold | 5 | paired | +0.00157 | +0.00002 |
| 6 | top_k | 5 | paired | +0.00157 | +0.00002 |
| 7 | – | 1 | paired | -0.13807 | -0.00054 |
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
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04546 | -0.00015 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11532 | -0.00034 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04100 | -0.00013 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02903 | -0.00011 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08733 | -0.00026 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08989 | -0.00039 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02205 | -0.00009 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03545 | -0.00011 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02812 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5692 | 47.0569 | – | – | – |
| 2 | – | – | 6.0996 | – | backward_elimination 9.8552, best_party 4.5332, cost_aware 9.3225, diversity_selection 9.2402, dynamic_selection 33.7922, equal_weights 30.4555, exhaustive_selection 8.1713, forward_selection 7.6477, learned_weights 24.1073, stacking 23.5095, threshold 7.9494, top_k 11.0782 | 9228288 | – |
| 3 | – | – | 0.5614 | 46.9050 | – | – | – |
| 4 | – | – | 0.1924 | 5.4519 | – | 8744960 | – |
| 5 | – | – | 0.5954 | 44.5495 | – | – | – |
| 6 | – | – | 5.7981 | – | backward_elimination 12.9076, best_party 6.2874, cost_aware 6.4988, diversity_selection 5.0046, dynamic_selection 38.0704, equal_weights 46.6008, exhaustive_selection 7.8934, forward_selection 8.3181, learned_weights 44.3611, stacking 54.3086, threshold 6.7948, top_k 8.4852 | 9453568 | – |
| 7 | – | – | 0.1888 | 6.5857 | – | 9584640 | – |
| 8 | – | – | 6.1839 | – | backward_elimination 26.8755, best_party 7.8737, cost_aware 4.6235, diversity_selection 9.0139, dynamic_selection 39.0043, equal_weights 46.7155, exhaustive_selection 6.1232, forward_selection 9.2251, learned_weights 33.4845, stacking 40.4164, threshold 10.6019, top_k 5.6411 | 10145792 | – |
| 9 | – | – | 0.1929 | 4.9161 | – | 9420800 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
