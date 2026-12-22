# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30563 | 0.68378 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25953 | 0.62487 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30563 | 0.68378 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30563 | 0.68378 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24595 | 0.63079 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28361 | 0.65883 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30563 | 0.68378 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30563 | 0.68378 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.30096 | 0.68293 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.32705 | 0.72251 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28361 | 0.65883 |
| 1 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28361 | 0.65883 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26529 | 0.62240 |
| 3 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.19285 | 0.54967 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26909 | 0.60007 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.26909 | 0.60007 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24455 | 0.62897 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.28629 | 0.64044 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.34883 | 0.71202 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27391 | 0.65405 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27545 | 0.62850 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.24220 | 0.61411 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27201 | 0.64251 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27477 | 0.62946 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.33753 | 0.72058 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.27545 | 0.62850 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.29832 | 0.67632 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.25953 | 0.62487 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.03478 | -0.02394 |
| 1 | best_party | 6 | paired | -0.08088 | -0.08284 |
| 1 | cost_aware | 6 | paired | -0.03478 | -0.02394 |
| 1 | diversity_selection | 6 | paired | -0.03478 | -0.02394 |
| 1 | dynamic_selection | 6 | paired | -0.09446 | -0.07693 |
| 1 | equal_weights | 6 | paired | -0.05681 | -0.04889 |
| 1 | exhaustive_selection | 6 | paired | -0.03478 | -0.02394 |
| 1 | forward_selection | 6 | paired | -0.03478 | -0.02394 |
| 1 | learned_weights | 6 | paired | -0.03946 | -0.02479 |
| 1 | stacking | 6 | paired | -0.01336 | +0.01479 |
| 1 | threshold | 6 | paired | -0.05681 | -0.04889 |
| 1 | top_k | 6 | paired | -0.05681 | -0.04889 |
| 2 | – | 5 | paired | -0.07400 | -0.08696 |
| 3 | – | 9 | paired | -0.14736 | -0.15830 |
| 4 | backward_elimination | 5 | paired | -0.06538 | -0.05532 |
| 4 | best_party | 5 | paired | -0.07020 | -0.10930 |
| 4 | cost_aware | 5 | paired | -0.07020 | -0.10930 |
| 4 | diversity_selection | 5 | paired | -0.06538 | -0.05532 |
| 4 | dynamic_selection | 5 | paired | -0.09474 | -0.08039 |
| 4 | equal_weights | 5 | paired | -0.06538 | -0.05532 |
| 4 | exhaustive_selection | 5 | paired | -0.06538 | -0.05532 |
| 4 | forward_selection | 5 | paired | -0.06538 | -0.05532 |
| 4 | learned_weights | 5 | paired | -0.05300 | -0.06892 |
| 4 | stacking | 5 | paired | +0.00954 | +0.00266 |
| 4 | threshold | 5 | paired | -0.06538 | -0.05532 |
| 4 | top_k | 5 | paired | -0.06538 | -0.05532 |
| 7 | backward_elimination | 9 | paired | -0.04190 | -0.03165 |
| 7 | best_party | 9 | paired | -0.06477 | -0.07947 |
| 7 | cost_aware | 9 | paired | -0.04190 | -0.03165 |
| 7 | diversity_selection | 9 | paired | -0.04190 | -0.03165 |
| 7 | dynamic_selection | 9 | paired | -0.09802 | -0.09386 |
| 7 | equal_weights | 9 | paired | -0.06821 | -0.06546 |
| 7 | exhaustive_selection | 9 | paired | -0.04190 | -0.03165 |
| 7 | forward_selection | 9 | paired | -0.04190 | -0.03165 |
| 7 | learned_weights | 9 | paired | -0.06545 | -0.07851 |
| 7 | stacking | 9 | paired | -0.00269 | +0.01262 |
| 7 | threshold | 9 | paired | -0.06477 | -0.07947 |
| 7 | top_k | 9 | paired | -0.04190 | -0.03165 |
| 8 | – | 6 | paired | -0.08088 | -0.08284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07195 | -0.09054 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04735 | -0.03697 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05263 | -0.05741 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.10075 | -0.10937 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04735 | -0.03697 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05469 | -0.04529 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04735 | -0.03697 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00217 | +0.01002 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04896 | -0.05496 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04735 | -0.03697 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.09574 | -0.08373 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06346 | -0.05655 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06232 | -0.06122 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 63.8135 | – | backward_elimination 0.7846, best_party 0.2545, cost_aware 0.7529, diversity_selection 0.5702, dynamic_selection 0.8426, equal_weights 0.7858, exhaustive_selection 0.6150, forward_selection 0.5938, learned_weights 0.7957, stacking 0.7950, threshold 0.8047, top_k 0.8833 | – | – |
| 2 | – | – | 0.0144 | 0.4864 | – | – | – |
| 3 | – | – | 0.0127 | 0.2487 | – | – | – |
| 4 | – | – | 30.2017 | – | backward_elimination 0.7973, best_party 0.2261, cost_aware 0.2395, diversity_selection 0.8678, dynamic_selection 0.8332, equal_weights 0.8183, exhaustive_selection 0.7850, forward_selection 0.7867, learned_weights 0.7723, stacking 0.7989, threshold 0.8815, top_k 0.7758 | – | – |
| 5 | – | – | 152.3968 | 0.5828 | – | – | – |
| 6 | – | – | 151.8974 | 0.6293 | – | – | – |
| 7 | – | – | 40.3738 | – | backward_elimination 0.6028, best_party 0.3858, cost_aware 0.6891, diversity_selection 0.7035, dynamic_selection 0.9360, equal_weights 0.7896, exhaustive_selection 0.5929, forward_selection 0.6076, learned_weights 0.8061, stacking 0.8020, threshold 0.4138, top_k 0.6611 | – | – |
| 8 | – | – | 0.0128 | 0.2969 | – | – | – |
| 9 | – | – | 113.5094 | 0.5962 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
