# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71105 | 0.79205 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57067 | 0.77289 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62081 | 0.78282 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69249 | 0.79063 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70221 | 0.79347 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68575 | 0.79063 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70556 | 0.79418 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71135 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69670 | 0.77502 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69670 | 0.77502 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71135 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63791 | 0.78141 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67218 | 0.78566 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71135 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71135 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70755 | 0.79489 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71942 | 0.79702 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67218 | 0.78566 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69670 | 0.77502 |
| 3 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66044 | 0.73953 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72313 | 0.80625 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72144 | 0.79560 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72144 | 0.79560 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72313 | 0.80625 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46332 | 0.74237 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61085 | 0.77857 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72313 | 0.80625 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72313 | 0.80625 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72031 | 0.80341 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71891 | 0.80199 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72013 | 0.80199 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72144 | 0.79560 |
| 5 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 6 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01320 | +0.04897 |
| 1 | best_party | 5 | paired | +0.01869 | +0.04684 |
| 1 | cost_aware | 5 | paired | +0.01320 | +0.04897 |
| 1 | diversity_selection | 5 | paired | +0.01320 | +0.04897 |
| 1 | dynamic_selection | 5 | paired | -0.12169 | +0.02768 |
| 1 | equal_weights | 5 | paired | -0.07155 | +0.03762 |
| 1 | exhaustive_selection | 5 | paired | +0.01320 | +0.04897 |
| 1 | forward_selection | 5 | paired | +0.01320 | +0.04897 |
| 1 | learned_weights | 5 | paired | +0.00013 | +0.04542 |
| 1 | stacking | 5 | paired | +0.00985 | +0.04826 |
| 1 | threshold | 5 | paired | -0.00661 | +0.04542 |
| 1 | top_k | 5 | paired | +0.01320 | +0.04897 |
| 2 | backward_elimination | 8 | paired | -0.02995 | -0.01490 |
| 2 | best_party | 8 | paired | -0.04460 | -0.03478 |
| 2 | cost_aware | 8 | paired | -0.04460 | -0.03478 |
| 2 | diversity_selection | 8 | paired | -0.02995 | -0.01490 |
| 2 | dynamic_selection | 8 | paired | -0.10339 | -0.02839 |
| 2 | equal_weights | 8 | paired | -0.06912 | -0.02413 |
| 2 | exhaustive_selection | 8 | paired | -0.02995 | -0.01490 |
| 2 | forward_selection | 8 | paired | -0.02995 | -0.01490 |
| 2 | learned_weights | 8 | paired | -0.03375 | -0.01490 |
| 2 | stacking | 8 | paired | -0.02188 | -0.01278 |
| 2 | threshold | 8 | paired | -0.06912 | -0.02413 |
| 2 | top_k | 8 | paired | -0.04460 | -0.03478 |
| 3 | – | 8 | paired | -0.08086 | -0.07026 |
| 4 | backward_elimination | 9 | paired | +0.04553 | +0.04258 |
| 4 | best_party | 9 | paired | +0.04385 | +0.03194 |
| 4 | cost_aware | 9 | paired | +0.04385 | +0.03194 |
| 4 | diversity_selection | 9 | paired | +0.04553 | +0.04258 |
| 4 | dynamic_selection | 9 | paired | -0.21427 | -0.02129 |
| 4 | equal_weights | 9 | paired | -0.06675 | +0.01490 |
| 4 | exhaustive_selection | 9 | paired | +0.04553 | +0.04258 |
| 4 | forward_selection | 9 | paired | +0.04553 | +0.04258 |
| 4 | learned_weights | 9 | paired | +0.04272 | +0.03974 |
| 4 | stacking | 9 | paired | +0.04132 | +0.03833 |
| 4 | threshold | 9 | paired | +0.04254 | +0.03833 |
| 4 | top_k | 9 | paired | +0.04385 | +0.03194 |
| 6 | – | 5 | paired | -0.26887 | -0.01065 |
| 7 | – | 9 | paired | -0.25411 | -0.02910 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14645 | -0.00733 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00598 | +0.01467 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00303 | +0.02342 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00960 | +0.02555 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01106 | +0.01987 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00960 | +0.02555 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06914 | +0.00946 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00976 | +0.02460 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00415 | +0.01538 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.20128 | -0.03667 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00415 | +0.01538 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00960 | +0.02555 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00960 | +0.02555 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.1054 | – | backward_elimination 0.0432, best_party 0.0162, cost_aware 0.0381, diversity_selection 0.0421, dynamic_selection 0.0919, equal_weights 0.1087, exhaustive_selection 0.0761, forward_selection 0.0707, learned_weights 0.1607, stacking 0.0950, threshold 0.0642, top_k 0.0323 | 6647808 | – |
| 2 | – | – | 20.1699 | – | backward_elimination 0.0348, best_party 0.0149, cost_aware 0.0141, diversity_selection 0.0277, dynamic_selection 0.0670, equal_weights 0.0665, exhaustive_selection 0.0265, forward_selection 0.0256, learned_weights 0.0691, stacking 0.0687, threshold 0.0669, top_k 0.0138 | 5472256 | – |
| 3 | – | – | 0.0156 | 0.0236 | – | 94208 | – |
| 4 | – | – | 12.0382 | – | backward_elimination 0.0269, best_party 0.0136, cost_aware 0.0440, diversity_selection 0.0837, dynamic_selection 0.3495, equal_weights 0.2147, exhaustive_selection 0.0925, forward_selection 0.1165, learned_weights 0.2314, stacking 0.2547, threshold 0.1266, top_k 0.0513 | 4554752 | – |
| 5 | – | – | 4.8784 | 0.0942 | – | – | – |
| 6 | – | – | 0.0171 | 0.0210 | – | 126976 | – |
| 7 | – | – | 0.0243 | 0.0178 | – | 45056 | – |
| 8 | – | – | 4.9501 | 0.0417 | – | – | – |
| 9 | – | – | 5.4378 | 0.0482 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
