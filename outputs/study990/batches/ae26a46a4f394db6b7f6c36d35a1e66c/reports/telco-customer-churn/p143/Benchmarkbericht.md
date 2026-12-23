# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65443 | 0.75656 |
| 2 | telco-customer-churn | xgboost | 456 | central | identity / 1 | 0.72240 | 0.79489 |
| 3 | telco-customer-churn | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 4 | telco-customer-churn | xgboost | 123 | central | identity / 1 | 0.74608 | 0.81405 |
| 5 | telco-customer-churn | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59723 | 0.73598 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57591 | 0.77360 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62745 | 0.78353 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67891 | 0.79276 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71323 | 0.80270 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65867 | 0.78850 |
| 6 | telco-customer-churn | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67699 | 0.77573 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66404 | 0.75373 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61154 | 0.77644 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63447 | 0.77999 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70569 | 0.79915 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72289 | 0.80057 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69646 | 0.79702 |
| 7 | telco-customer-churn | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67800 | 0.77218 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67911 | 0.78779 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56473 | 0.76721 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60346 | 0.77289 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67884 | 0.78921 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70913 | 0.80057 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69242 | 0.79915 |
| 8 | telco-customer-churn | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70594 | 0.78992 |
| 9 | telco-customer-churn | xgboost | 42 | central | identity / 1 | 0.70254 | 0.78637 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.09165 | -0.05749 |
| 3 | – | 9 | paired | -0.02555 | -0.01065 |
| 5 | – | 2 | paired | -0.12518 | -0.05891 |
| 6 | backward_elimination | 9 | paired | -0.02555 | -0.01065 |
| 6 | best_party | 9 | paired | -0.02555 | -0.01065 |
| 6 | cost_aware | 9 | paired | -0.02555 | -0.01065 |
| 6 | diversity_selection | 9 | paired | -0.02555 | -0.01065 |
| 6 | dynamic_selection | 9 | paired | -0.12664 | -0.01278 |
| 6 | equal_weights | 9 | paired | -0.07509 | -0.00284 |
| 6 | exhaustive_selection | 9 | paired | -0.02555 | -0.01065 |
| 6 | forward_selection | 9 | paired | -0.02555 | -0.01065 |
| 6 | learned_weights | 9 | paired | -0.02363 | +0.00639 |
| 6 | stacking | 9 | paired | +0.01069 | +0.01632 |
| 6 | threshold | 9 | paired | -0.04388 | +0.00213 |
| 6 | top_k | 9 | paired | -0.02555 | -0.01065 |
| 7 | backward_elimination | 2 | paired | -0.05836 | -0.04116 |
| 7 | best_party | 2 | paired | -0.04440 | -0.02271 |
| 7 | cost_aware | 2 | paired | -0.04440 | -0.02271 |
| 7 | diversity_selection | 2 | paired | -0.04440 | -0.02271 |
| 7 | dynamic_selection | 2 | paired | -0.11086 | -0.01845 |
| 7 | equal_weights | 2 | paired | -0.08793 | -0.01490 |
| 7 | exhaustive_selection | 2 | paired | -0.04440 | -0.02271 |
| 7 | forward_selection | 2 | paired | -0.04440 | -0.02271 |
| 7 | learned_weights | 2 | paired | -0.01672 | +0.00426 |
| 7 | stacking | 2 | paired | +0.00048 | +0.00568 |
| 7 | threshold | 2 | paired | -0.02595 | +0.00213 |
| 7 | top_k | 2 | paired | -0.04440 | -0.02271 |
| 8 | backward_elimination | 4 | paired | -0.04015 | -0.02413 |
| 8 | best_party | 4 | paired | -0.04015 | -0.02413 |
| 8 | cost_aware | 4 | paired | -0.04015 | -0.02413 |
| 8 | diversity_selection | 4 | paired | -0.06697 | -0.02626 |
| 8 | dynamic_selection | 4 | paired | -0.18135 | -0.04684 |
| 8 | equal_weights | 4 | paired | -0.14262 | -0.04116 |
| 8 | exhaustive_selection | 4 | paired | -0.04015 | -0.02413 |
| 8 | forward_selection | 4 | paired | -0.04015 | -0.02413 |
| 8 | learned_weights | 4 | paired | -0.06724 | -0.02484 |
| 8 | stacking | 4 | paired | -0.03695 | -0.01348 |
| 8 | threshold | 4 | paired | -0.05367 | -0.01490 |
| 8 | top_k | 4 | paired | -0.04015 | -0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04135 | -0.02531 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03670 | -0.01916 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03670 | -0.01916 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03670 | -0.01916 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04564 | -0.01987 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03670 | -0.01916 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10188 | -0.01964 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03670 | -0.01916 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04116 | -0.00355 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03586 | -0.00473 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08079 | -0.04235 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13962 | -0.02602 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00859 | +0.00284 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1131 | 0.0309 | – | 32768 | – |
| 2 | – | – | 0.3826 | 0.0726 | – | – | – |
| 3 | – | – | 0.0969 | 0.0487 | – | 57344 | – |
| 4 | – | – | 0.3137 | 0.0871 | – | – | – |
| 5 | – | – | 0.1069 | 0.0342 | – | 57344 | – |
| 6 | – | – | 1.7287 | – | backward_elimination 0.0800, best_party 0.0616, cost_aware 0.0292, diversity_selection 0.0236, dynamic_selection 0.1606, equal_weights 0.1922, exhaustive_selection 0.0207, forward_selection 0.0199, learned_weights 0.0888, stacking 0.0893, threshold 0.0774, top_k 0.0225 | 5812224 | – |
| 7 | – | – | 1.3367 | – | backward_elimination 0.0195, best_party 0.0169, cost_aware 0.0168, diversity_selection 0.0250, dynamic_selection 0.1446, equal_weights 0.1337, exhaustive_selection 0.0272, forward_selection 0.0378, learned_weights 0.1400, stacking 0.1676, threshold 0.0487, top_k 0.0172 | 4775936 | – |
| 8 | – | – | 1.2418 | – | backward_elimination 0.0162, best_party 0.0148, cost_aware 0.0143, diversity_selection 0.0559, dynamic_selection 0.1390, equal_weights 0.1459, exhaustive_selection 0.0242, forward_selection 0.0171, learned_weights 0.0808, stacking 0.0778, threshold 0.0489, top_k 0.0226 | 4902912 | – |
| 9 | – | – | 0.7703 | 0.0885 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
