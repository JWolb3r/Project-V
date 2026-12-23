# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65466 | 0.76684 |
| 2 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67767 | 0.77943 |
| 2 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65466 | 0.76684 |
| 2 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73064 | 0.78513 |
| 2 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 2 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68222 | 0.78105 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64900 | 0.76776 |
| 6 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65466 | 0.76684 |
| 7 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 7 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67838 | 0.77875 |
| 7 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67838 | 0.77875 |
| 7 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 7 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68919 | 0.78523 |
| 7 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 7 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 7 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 7 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67838 | 0.77875 |
| 7 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74543 | 0.79098 |
| 7 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67838 | 0.77875 |
| 7 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68602 | 0.78274 |
| 8 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64900 | 0.76776 |
| 8 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64900 | 0.76776 |
| 8 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66846 | 0.78161 |
| 8 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64962 | 0.76791 |
| 8 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72573 | 0.78720 |
| 8 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 8 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66477 | 0.77571 |
| 9 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67838 | 0.77875 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.06862 | -0.03003 |
| 2 | best_party | 4 | paired | -0.09618 | -0.04424 |
| 2 | cost_aware | 4 | paired | -0.06862 | -0.03003 |
| 2 | diversity_selection | 4 | paired | -0.06862 | -0.03003 |
| 2 | dynamic_selection | 4 | paired | -0.07317 | -0.03165 |
| 2 | equal_weights | 4 | paired | -0.06862 | -0.03003 |
| 2 | exhaustive_selection | 4 | paired | -0.06862 | -0.03003 |
| 2 | forward_selection | 4 | paired | -0.06862 | -0.03003 |
| 2 | learned_weights | 4 | paired | -0.09618 | -0.04424 |
| 2 | stacking | 4 | paired | -0.02019 | -0.02595 |
| 2 | threshold | 4 | paired | -0.06862 | -0.03003 |
| 2 | top_k | 4 | paired | -0.06862 | -0.03003 |
| 5 | – | 1 | paired | -0.09886 | -0.04497 |
| 6 | – | 4 | paired | -0.09618 | -0.04424 |
| 7 | backward_elimination | 3 | paired | -0.06655 | -0.02568 |
| 7 | best_party | 3 | paired | -0.07419 | -0.02967 |
| 7 | cost_aware | 3 | paired | -0.07419 | -0.02967 |
| 7 | diversity_selection | 3 | paired | -0.06655 | -0.02568 |
| 7 | dynamic_selection | 3 | paired | -0.06338 | -0.02319 |
| 7 | equal_weights | 3 | paired | -0.06655 | -0.02568 |
| 7 | exhaustive_selection | 3 | paired | -0.06655 | -0.02568 |
| 7 | forward_selection | 3 | paired | -0.06655 | -0.02568 |
| 7 | learned_weights | 3 | paired | -0.07419 | -0.02967 |
| 7 | stacking | 3 | paired | -0.00714 | -0.01744 |
| 7 | threshold | 3 | paired | -0.07419 | -0.02967 |
| 7 | top_k | 3 | paired | -0.06655 | -0.02568 |
| 8 | backward_elimination | 1 | paired | -0.08308 | -0.03702 |
| 8 | best_party | 1 | paired | -0.09886 | -0.04497 |
| 8 | cost_aware | 1 | paired | -0.09886 | -0.04497 |
| 8 | diversity_selection | 1 | paired | -0.08308 | -0.03702 |
| 8 | dynamic_selection | 1 | paired | -0.07939 | -0.03113 |
| 8 | equal_weights | 1 | paired | -0.08308 | -0.03702 |
| 8 | exhaustive_selection | 1 | paired | -0.08308 | -0.03702 |
| 8 | forward_selection | 1 | paired | -0.08308 | -0.03702 |
| 8 | learned_weights | 1 | paired | -0.09823 | -0.04482 |
| 8 | stacking | 1 | paired | -0.02212 | -0.02553 |
| 8 | threshold | 1 | paired | -0.08308 | -0.03702 |
| 8 | top_k | 1 | paired | -0.08308 | -0.03702 |
| 9 | – | 3 | paired | -0.07419 | -0.02967 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01648 | -0.02298 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08055 | -0.03489 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.02866 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07275 | -0.03091 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08974 | -0.03963 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08974 | -0.03963 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07530 | -0.03224 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08953 | -0.03958 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.7976 | 0.9067 | – | – | – |
| 2 | – | – | 17.6416 | – | backward_elimination 1.2596, best_party 0.6361, cost_aware 1.2407, diversity_selection 1.2289, dynamic_selection 1.2298, equal_weights 1.2379, exhaustive_selection 1.2724, forward_selection 1.2248, learned_weights 1.2322, stacking 1.1541, threshold 1.1303, top_k 1.1465 | – | – |
| 3 | – | – | 20.2662 | 0.8896 | – | – | – |
| 4 | – | – | 18.4803 | 0.7807 | – | – | – |
| 5 | – | – | 0.0498 | 0.8728 | – | – | – |
| 6 | – | – | 0.0430 | 0.7192 | – | – | – |
| 7 | – | – | 22.3140 | – | backward_elimination 1.1378, best_party 0.5745, cost_aware 0.5671, diversity_selection 1.1633, dynamic_selection 1.1460, equal_weights 1.1179, exhaustive_selection 1.1783, forward_selection 1.1185, learned_weights 1.1152, stacking 1.1273, threshold 0.5838, top_k 1.1551 | – | – |
| 8 | – | – | 22.5815 | – | backward_elimination 1.1259, best_party 0.5730, cost_aware 0.5750, diversity_selection 1.1220, dynamic_selection 1.1344, equal_weights 1.1234, exhaustive_selection 1.1209, forward_selection 1.1188, learned_weights 1.1234, stacking 1.1345, threshold 1.1292, top_k 1.1205 | – | – |
| 9 | – | – | 0.0494 | 0.8654 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
