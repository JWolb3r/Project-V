# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33706 | 0.56205 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32947 | 0.56112 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31475 | 0.56972 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35485 | 0.58205 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36186 | 0.58398 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40075 | 0.59099 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.37816 | 0.57973 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31129 | 0.56845 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35844 | 0.58505 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.36555 | 0.58737 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40891 | 0.59254 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38265 | 0.58047 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31590 | 0.56904 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35179 | 0.58079 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35834 | 0.58240 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.40234 | 0.59018 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38285 | 0.58622 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34416 | 0.56804 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.05670 | -0.03025 |
| 2 | – | 5 | paired | -0.06605 | -0.02765 |
| 3 | backward_elimination | 9 | paired | -0.01786 | -0.01046 |
| 3 | best_party | 9 | paired | -0.01786 | -0.01046 |
| 3 | cost_aware | 9 | paired | -0.01786 | -0.01046 |
| 3 | diversity_selection | 9 | paired | -0.01786 | -0.01046 |
| 3 | dynamic_selection | 9 | paired | -0.08126 | -0.02048 |
| 3 | equal_weights | 9 | paired | -0.04116 | -0.00814 |
| 3 | exhaustive_selection | 9 | paired | -0.01786 | -0.01046 |
| 3 | forward_selection | 9 | paired | -0.01786 | -0.01046 |
| 3 | learned_weights | 9 | paired | -0.03415 | -0.00622 |
| 3 | stacking | 9 | paired | +0.00474 | +0.00079 |
| 3 | threshold | 9 | paired | -0.01786 | -0.01046 |
| 3 | top_k | 9 | paired | -0.01786 | -0.01046 |
| 4 | backward_elimination | 6 | paired | -0.01110 | -0.01182 |
| 4 | best_party | 6 | paired | -0.01110 | -0.01182 |
| 4 | cost_aware | 6 | paired | -0.01110 | -0.01182 |
| 4 | diversity_selection | 6 | paired | -0.01110 | -0.01182 |
| 4 | dynamic_selection | 6 | paired | -0.08246 | -0.02384 |
| 4 | equal_weights | 6 | paired | -0.03532 | -0.00724 |
| 4 | exhaustive_selection | 6 | paired | -0.01110 | -0.01182 |
| 4 | forward_selection | 6 | paired | -0.01110 | -0.01182 |
| 4 | learned_weights | 6 | paired | -0.02820 | -0.00493 |
| 4 | stacking | 6 | paired | +0.01516 | +0.00025 |
| 4 | threshold | 6 | paired | -0.01110 | -0.01182 |
| 4 | top_k | 6 | paired | -0.01110 | -0.01182 |
| 7 | backward_elimination | 5 | paired | -0.01268 | -0.00254 |
| 7 | best_party | 5 | paired | -0.01268 | -0.00254 |
| 7 | cost_aware | 5 | paired | -0.01268 | -0.00254 |
| 7 | diversity_selection | 5 | paired | -0.01268 | -0.00254 |
| 7 | dynamic_selection | 5 | paired | -0.07963 | -0.01972 |
| 7 | equal_weights | 5 | paired | -0.04373 | -0.00798 |
| 7 | exhaustive_selection | 5 | paired | -0.01268 | -0.00254 |
| 7 | forward_selection | 5 | paired | -0.01268 | -0.00254 |
| 7 | learned_weights | 5 | paired | -0.03719 | -0.00636 |
| 7 | stacking | 5 | paired | +0.00681 | +0.00142 |
| 7 | threshold | 5 | paired | -0.01268 | -0.00254 |
| 7 | top_k | 5 | paired | -0.01268 | -0.00254 |
| 8 | – | 9 | paired | -0.05185 | -0.02216 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08112 | -0.02135 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00890 | +0.00082 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03318 | -0.00584 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01388 | -0.00828 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04007 | -0.00779 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05820 | -0.02669 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0198 | 0.2837 | – | – | – |
| 2 | – | – | 0.0170 | 0.2379 | – | – | – |
| 3 | – | – | 10.9863 | – | backward_elimination 0.2334, best_party 0.2238, cost_aware 0.2167, diversity_selection 0.2022, dynamic_selection 0.4088, equal_weights 0.4174, exhaustive_selection 0.2229, forward_selection 0.2401, learned_weights 0.4040, stacking 0.4171, threshold 0.2339, top_k 0.2130 | – | – |
| 4 | – | – | 11.2594 | – | backward_elimination 0.2155, best_party 0.2018, cost_aware 0.1987, diversity_selection 0.2041, dynamic_selection 0.4052, equal_weights 0.4049, exhaustive_selection 0.1979, forward_selection 0.1967, learned_weights 0.4048, stacking 0.4019, threshold 0.1910, top_k 0.1949 | – | – |
| 5 | – | – | 11.9411 | 0.3074 | – | – | – |
| 6 | – | – | 12.7967 | 0.2948 | – | – | – |
| 7 | – | – | 11.6360 | – | backward_elimination 0.2092, best_party 0.2094, cost_aware 0.2117, diversity_selection 0.2080, dynamic_selection 0.4345, equal_weights 0.4296, exhaustive_selection 0.2153, forward_selection 0.2143, learned_weights 0.4282, stacking 0.4192, threshold 0.2080, top_k 0.2060 | – | – |
| 8 | – | – | 0.0182 | 0.2138 | – | – | – |
| 9 | – | – | 13.0229 | 0.3276 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
