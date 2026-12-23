# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 2 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47896 | 0.91924 |
| 3 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50750 | 0.91913 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47914 | 0.91917 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50738 | 0.91893 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47999 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50210 | 0.91882 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48034 | 0.91917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01499 | -0.00057 |
| 2 | – | 4 | paired | -0.01744 | -0.00036 |
| 5 | backward_elimination | 8 | paired | -0.01808 | -0.00011 |
| 5 | best_party | 8 | paired | -0.01790 | -0.00021 |
| 5 | cost_aware | 8 | paired | -0.01790 | -0.00021 |
| 5 | diversity_selection | 8 | paired | -0.01790 | -0.00021 |
| 5 | dynamic_selection | 8 | paired | -0.01808 | -0.00011 |
| 5 | equal_weights | 8 | paired | -0.01808 | -0.00011 |
| 5 | exhaustive_selection | 8 | paired | -0.01790 | -0.00021 |
| 5 | forward_selection | 8 | paired | -0.01790 | -0.00021 |
| 5 | learned_weights | 8 | paired | -0.01808 | -0.00011 |
| 5 | stacking | 8 | paired | +0.01045 | -0.00026 |
| 5 | threshold | 8 | paired | -0.01808 | -0.00011 |
| 5 | top_k | 8 | paired | -0.01790 | -0.00021 |
| 6 | backward_elimination | 4 | paired | -0.01743 | -0.00033 |
| 6 | best_party | 4 | paired | -0.01641 | -0.00028 |
| 6 | cost_aware | 4 | paired | -0.01641 | -0.00028 |
| 6 | diversity_selection | 4 | paired | -0.01641 | -0.00028 |
| 6 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 6 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 6 | exhaustive_selection | 4 | paired | -0.01641 | -0.00028 |
| 6 | forward_selection | 4 | paired | -0.01641 | -0.00028 |
| 6 | learned_weights | 4 | paired | -0.01743 | -0.00033 |
| 6 | stacking | 4 | paired | +0.01098 | -0.00067 |
| 6 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 6 | top_k | 4 | paired | -0.01641 | -0.00028 |
| 7 | – | 8 | paired | -0.01808 | -0.00011 |
| 9 | backward_elimination | 3 | paired | -0.01499 | -0.00057 |
| 9 | best_party | 3 | paired | -0.01499 | -0.00057 |
| 9 | cost_aware | 3 | paired | -0.01499 | -0.00057 |
| 9 | diversity_selection | 3 | paired | -0.01499 | -0.00057 |
| 9 | dynamic_selection | 3 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 3 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 3 | paired | -0.01499 | -0.00057 |
| 9 | forward_selection | 3 | paired | -0.01499 | -0.00057 |
| 9 | learned_weights | 3 | paired | -0.01637 | -0.00047 |
| 9 | stacking | 3 | paired | +0.00676 | -0.00093 |
| 9 | threshold | 3 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 3 | paired | -0.01499 | -0.00057 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01683 | -0.00034 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01644 | -0.00035 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00940 | -0.00062 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01729 | -0.00030 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01684 | -0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2229 | 0.8777 | – | 7372800 | – |
| 2 | – | – | 0.1692 | 0.8085 | – | 8351744 | – |
| 3 | – | – | 20.4228 | 1.5264 | – | – | – |
| 4 | – | – | 19.2740 | 1.3003 | – | – | – |
| 5 | – | – | 15.8829 | – | backward_elimination 0.6494, best_party 0.6577, cost_aware 0.5742, diversity_selection 0.5950, dynamic_selection 3.6891, equal_weights 3.4630, exhaustive_selection 1.0072, forward_selection 0.5177, learned_weights 2.8861, stacking 2.8281, threshold 3.0604, top_k 0.5398 | 13938688 | – |
| 6 | – | – | 15.6023 | – | backward_elimination 0.7229, best_party 0.9185, cost_aware 0.5377, diversity_selection 0.4525, dynamic_selection 3.2936, equal_weights 3.4090, exhaustive_selection 0.9759, forward_selection 0.7066, learned_weights 2.7867, stacking 3.4598, threshold 2.9468, top_k 0.6503 | 34848768 | – |
| 7 | – | – | 0.1004 | 0.7656 | – | 9043968 | – |
| 8 | – | – | 19.2770 | 1.1189 | – | – | – |
| 9 | – | – | 20.6030 | – | backward_elimination 0.4896, best_party 0.5749, cost_aware 0.5164, diversity_selection 0.4014, dynamic_selection 2.1157, equal_weights 2.4466, exhaustive_selection 0.5820, forward_selection 0.6340, learned_weights 2.6201, stacking 3.3559, threshold 2.7258, top_k 0.6096 | 30044160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
