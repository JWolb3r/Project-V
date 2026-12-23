# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68340 | 0.99891 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55032 | 0.99875 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68254 | 0.99896 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83019 | 0.99933 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82125 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83612 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58568 | 0.99865 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69330 | 0.99900 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73977 | 0.99909 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80537 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82415 | 0.99932 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82185 | 0.99926 |
| 7 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55032 | 0.99875 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62615 | 0.99886 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80612 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83604 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78683 | 0.99919 |
| 8 | credit-card-fraud | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79665 | 0.99909 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.07822 | -0.00039 |
| 3 | – | 2 | paired | -0.19147 | -0.00056 |
| 4 | backward_elimination | 2 | paired | -0.03875 | -0.00012 |
| 4 | best_party | 2 | paired | -0.03875 | -0.00012 |
| 4 | cost_aware | 2 | paired | -0.03875 | -0.00012 |
| 4 | diversity_selection | 2 | paired | -0.03875 | -0.00012 |
| 4 | dynamic_selection | 2 | paired | -0.32455 | -0.00072 |
| 4 | equal_weights | 2 | paired | -0.19233 | -0.00051 |
| 4 | exhaustive_selection | 2 | paired | -0.03875 | -0.00012 |
| 4 | forward_selection | 2 | paired | -0.03875 | -0.00012 |
| 4 | learned_weights | 2 | paired | -0.04468 | -0.00014 |
| 4 | stacking | 2 | paired | -0.05362 | -0.00018 |
| 4 | threshold | 2 | paired | -0.03875 | -0.00012 |
| 4 | top_k | 2 | paired | -0.03875 | -0.00012 |
| 5 | – | 9 | paired | -0.28918 | -0.00083 |
| 6 | backward_elimination | 9 | paired | -0.05302 | -0.00021 |
| 6 | best_party | 9 | paired | -0.05302 | -0.00021 |
| 6 | cost_aware | 9 | paired | -0.05302 | -0.00021 |
| 6 | diversity_selection | 9 | paired | -0.05302 | -0.00021 |
| 6 | dynamic_selection | 9 | paired | -0.18157 | -0.00047 |
| 6 | equal_weights | 9 | paired | -0.13510 | -0.00039 |
| 6 | exhaustive_selection | 9 | paired | -0.05302 | -0.00021 |
| 6 | forward_selection | 9 | paired | -0.05302 | -0.00021 |
| 6 | learned_weights | 9 | paired | -0.06950 | -0.00021 |
| 6 | stacking | 9 | paired | -0.05072 | -0.00016 |
| 6 | threshold | 9 | paired | -0.08261 | -0.00025 |
| 6 | top_k | 9 | paired | -0.05302 | -0.00021 |
| 8 | backward_elimination | 7 | paired | -0.07822 | -0.00039 |
| 8 | best_party | 7 | paired | -0.07822 | -0.00039 |
| 8 | cost_aware | 7 | paired | -0.07822 | -0.00039 |
| 8 | diversity_selection | 7 | paired | -0.07822 | -0.00039 |
| 8 | dynamic_selection | 7 | paired | -0.32455 | -0.00072 |
| 8 | equal_weights | 7 | paired | -0.24872 | -0.00061 |
| 8 | exhaustive_selection | 7 | paired | -0.07822 | -0.00039 |
| 8 | forward_selection | 7 | paired | -0.07822 | -0.00039 |
| 8 | learned_weights | 7 | paired | -0.06875 | -0.00023 |
| 8 | stacking | 7 | paired | -0.03883 | -0.00014 |
| 8 | threshold | 7 | paired | -0.08803 | -0.00028 |
| 8 | top_k | 7 | paired | -0.07822 | -0.00039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04772 | -0.00016 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.19205 | -0.00050 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06980 | -0.00022 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.27689 | -0.00064 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.18629 | -0.00059 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06098 | -0.00019 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05666 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0130 | 0.1083 | – | – | – |
| 2 | – | – | 1.1982 | 0.0874 | – | – | – |
| 3 | – | – | 0.0116 | 0.0823 | – | – | – |
| 4 | – | – | 3.2727 | – | backward_elimination 0.0347, best_party 0.0326, cost_aware 0.0317, diversity_selection 0.0332, dynamic_selection 0.1915, equal_weights 0.1699, exhaustive_selection 0.0379, forward_selection 0.0347, learned_weights 0.1606, stacking 0.1536, threshold 0.0318, top_k 0.0363 | – | – |
| 5 | – | – | 0.0132 | 0.0873 | – | – | – |
| 6 | – | – | 3.2277 | – | backward_elimination 0.0329, best_party 0.0300, cost_aware 0.0317, diversity_selection 0.0326, dynamic_selection 0.1668, equal_weights 0.1576, exhaustive_selection 0.0338, forward_selection 0.0319, learned_weights 0.1684, stacking 0.1499, threshold 0.0558, top_k 0.0356 | – | – |
| 7 | – | – | 1.2780 | 0.0926 | – | – | – |
| 8 | – | – | 3.1945 | – | backward_elimination 0.0337, best_party 0.0313, cost_aware 0.0320, diversity_selection 0.0306, dynamic_selection 0.2142, equal_weights 0.1655, exhaustive_selection 0.0338, forward_selection 0.0324, learned_weights 0.1671, stacking 0.1538, threshold 0.0617, top_k 0.0335 | – | – |
| 9 | – | – | 1.4327 | 0.1081 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
