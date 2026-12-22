# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64745 | 0.99891 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82726 | 0.99932 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.75721 | 0.99914 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.77864 | 0.99919 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81175 | 0.99928 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83317 | 0.99933 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78552 | 0.99921 |
| 5 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 6 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78658 | 0.99903 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82726 | 0.99932 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82726 | 0.99932 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80537 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81801 | 0.99930 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 7 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69975 | 0.99900 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73977 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78952 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.22741 | -0.00056 |
| 3 | – | 2 | paired | -0.04761 | -0.00016 |
| 5 | backward_elimination | 4 | paired | -0.08829 | -0.00044 |
| 5 | best_party | 4 | paired | -0.08829 | -0.00044 |
| 5 | cost_aware | 4 | paired | -0.08829 | -0.00044 |
| 5 | diversity_selection | 4 | paired | -0.08829 | -0.00044 |
| 5 | dynamic_selection | 4 | paired | -0.11766 | -0.00033 |
| 5 | equal_weights | 4 | paired | -0.09622 | -0.00028 |
| 5 | exhaustive_selection | 4 | paired | -0.08829 | -0.00044 |
| 5 | forward_selection | 4 | paired | -0.08829 | -0.00044 |
| 5 | learned_weights | 4 | paired | -0.06312 | -0.00019 |
| 5 | stacking | 4 | paired | -0.04170 | -0.00014 |
| 5 | threshold | 4 | paired | -0.08935 | -0.00026 |
| 5 | top_k | 4 | paired | -0.08829 | -0.00044 |
| 6 | – | 4 | paired | -0.08829 | -0.00044 |
| 7 | backward_elimination | 2 | paired | -0.03875 | -0.00012 |
| 7 | best_party | 2 | paired | -0.04761 | -0.00016 |
| 7 | cost_aware | 2 | paired | -0.04761 | -0.00016 |
| 7 | diversity_selection | 2 | paired | -0.03875 | -0.00012 |
| 7 | dynamic_selection | 2 | paired | -0.06950 | -0.00021 |
| 7 | equal_weights | 2 | paired | -0.05686 | -0.00018 |
| 7 | exhaustive_selection | 2 | paired | -0.03875 | -0.00012 |
| 7 | forward_selection | 2 | paired | -0.03875 | -0.00012 |
| 7 | learned_weights | 2 | paired | -0.03292 | -0.00011 |
| 7 | stacking | 2 | paired | -0.03292 | -0.00011 |
| 7 | threshold | 2 | paired | -0.03875 | -0.00012 |
| 7 | top_k | 2 | paired | -0.03875 | -0.00012 |
| 8 | backward_elimination | 9 | paired | -0.03875 | -0.00012 |
| 8 | best_party | 9 | paired | -0.03875 | -0.00012 |
| 8 | cost_aware | 9 | paired | -0.03875 | -0.00012 |
| 8 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 8 | dynamic_selection | 9 | paired | -0.17512 | -0.00047 |
| 8 | equal_weights | 9 | paired | -0.13510 | -0.00039 |
| 8 | exhaustive_selection | 9 | paired | -0.03875 | -0.00012 |
| 8 | forward_selection | 9 | paired | -0.03875 | -0.00012 |
| 8 | learned_weights | 9 | paired | -0.03875 | -0.00012 |
| 8 | stacking | 9 | paired | -0.04170 | -0.00014 |
| 8 | threshold | 9 | paired | -0.08535 | -0.00026 |
| 8 | top_k | 9 | paired | -0.03875 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05821 | -0.00024 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05821 | -0.00024 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12076 | -0.00034 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12110 | -0.00039 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05526 | -0.00023 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07115 | -0.00022 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09606 | -0.00028 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04493 | -0.00014 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03877 | -0.00013 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05526 | -0.00023 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0115 | 0.0837 | – | – | – |
| 2 | – | – | 1.3554 | 0.1029 | – | – | – |
| 3 | – | – | 0.0145 | 0.0881 | – | – | – |
| 4 | – | – | 1.3286 | 0.1016 | – | – | – |
| 5 | – | – | 2.2160 | – | backward_elimination 0.0358, best_party 0.0327, cost_aware 0.0349, diversity_selection 0.0329, dynamic_selection 0.1148, equal_weights 0.0945, exhaustive_selection 0.0401, forward_selection 0.0359, learned_weights 0.1424, stacking 0.1271, threshold 0.0844, top_k 0.0366 | – | – |
| 6 | – | – | 0.0130 | 0.0896 | – | – | – |
| 7 | – | – | 2.2231 | – | backward_elimination 0.0826, best_party 0.0348, cost_aware 0.0353, diversity_selection 0.0672, dynamic_selection 0.1102, equal_weights 0.0947, exhaustive_selection 0.0648, forward_selection 0.0663, learned_weights 0.0989, stacking 0.0909, threshold 0.0645, top_k 0.0640 | – | – |
| 8 | – | – | 2.2038 | – | backward_elimination 0.0359, best_party 0.0356, cost_aware 0.0378, diversity_selection 0.0371, dynamic_selection 0.1137, equal_weights 0.1129, exhaustive_selection 0.0398, forward_selection 0.0379, learned_weights 0.1443, stacking 0.1288, threshold 0.0789, top_k 0.0500 | – | – |
| 9 | – | – | 1.3616 | 0.1063 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
