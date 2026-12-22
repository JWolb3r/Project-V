# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 2 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64159 | 0.73222 |
| 2 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 2 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 2 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67973 | 0.76753 |
| 2 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66596 | 0.76463 |
| 2 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 2 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 2 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64821 | 0.73748 |
| 2 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73246 | 0.78854 |
| 2 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64159 | 0.73222 |
| 2 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.76325 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63725 | 0.73198 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66922 | 0.75889 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67084 | 0.76164 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64807 | 0.74055 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74253 | 0.79137 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63725 | 0.73198 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67414 | 0.76147 |
| 4 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64637 | 0.73303 |
| 5 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64159 | 0.73222 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 8 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 8 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64637 | 0.73303 |
| 8 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 8 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 8 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68031 | 0.76398 |
| 8 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66660 | 0.76002 |
| 8 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 8 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 8 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65141 | 0.73675 |
| 8 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72973 | 0.78434 |
| 8 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64637 | 0.73303 |
| 8 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68556 | 0.76479 |
| 9 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63725 | 0.73198 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.06456 | -0.03701 |
| 2 | best_party | 7 | paired | -0.10623 | -0.06803 |
| 2 | cost_aware | 7 | paired | -0.06456 | -0.03701 |
| 2 | diversity_selection | 7 | paired | -0.06456 | -0.03701 |
| 2 | dynamic_selection | 7 | paired | -0.06809 | -0.03272 |
| 2 | equal_weights | 7 | paired | -0.08186 | -0.03563 |
| 2 | exhaustive_selection | 7 | paired | -0.06456 | -0.03701 |
| 2 | forward_selection | 7 | paired | -0.06456 | -0.03701 |
| 2 | learned_weights | 7 | paired | -0.09961 | -0.06278 |
| 2 | stacking | 7 | paired | -0.01536 | -0.01172 |
| 2 | threshold | 7 | paired | -0.10623 | -0.06803 |
| 2 | top_k | 7 | paired | -0.06456 | -0.03701 |
| 3 | backward_elimination | 6 | paired | -0.07231 | -0.03757 |
| 3 | best_party | 6 | paired | -0.10921 | -0.06707 |
| 3 | cost_aware | 6 | paired | -0.07231 | -0.03757 |
| 3 | diversity_selection | 6 | paired | -0.07231 | -0.03757 |
| 3 | dynamic_selection | 6 | paired | -0.07724 | -0.04016 |
| 3 | equal_weights | 6 | paired | -0.07562 | -0.03741 |
| 3 | exhaustive_selection | 6 | paired | -0.07231 | -0.03757 |
| 3 | forward_selection | 6 | paired | -0.07231 | -0.03757 |
| 3 | learned_weights | 6 | paired | -0.09839 | -0.05850 |
| 3 | stacking | 6 | paired | -0.00393 | -0.00768 |
| 3 | threshold | 6 | paired | -0.10921 | -0.06707 |
| 3 | top_k | 6 | paired | -0.07231 | -0.03757 |
| 4 | – | 1 | paired | -0.09962 | -0.06488 |
| 5 | – | 7 | paired | -0.10623 | -0.06803 |
| 8 | backward_elimination | 1 | paired | -0.06043 | -0.03313 |
| 8 | best_party | 1 | paired | -0.09962 | -0.06488 |
| 8 | cost_aware | 1 | paired | -0.06043 | -0.03313 |
| 8 | diversity_selection | 1 | paired | -0.06043 | -0.03313 |
| 8 | dynamic_selection | 1 | paired | -0.06568 | -0.03394 |
| 8 | equal_weights | 1 | paired | -0.07939 | -0.03790 |
| 8 | exhaustive_selection | 1 | paired | -0.06043 | -0.03313 |
| 8 | forward_selection | 1 | paired | -0.06043 | -0.03313 |
| 8 | learned_weights | 1 | paired | -0.09458 | -0.06117 |
| 8 | stacking | 1 | paired | -0.01626 | -0.01357 |
| 8 | threshold | 1 | paired | -0.09962 | -0.06488 |
| 8 | top_k | 1 | paired | -0.06043 | -0.03313 |
| 9 | – | 6 | paired | -0.10921 | -0.06707 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07033 | -0.03561 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10502 | -0.06666 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07896 | -0.03698 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01185 | -0.01099 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09753 | -0.06082 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06577 | -0.03590 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.1981 | 0.1302 | – | – | – |
| 2 | – | – | 5.5037 | – | backward_elimination 0.2537, best_party 0.1266, cost_aware 0.2446, diversity_selection 0.2234, dynamic_selection 0.2998, equal_weights 0.2801, exhaustive_selection 0.1867, forward_selection 0.2337, learned_weights 0.3014, stacking 0.3600, threshold 0.1040, top_k 0.2019 | – | – |
| 3 | – | – | 5.3549 | – | backward_elimination 0.2092, best_party 0.1002, cost_aware 0.2011, diversity_selection 0.1987, dynamic_selection 0.3217, equal_weights 0.3004, exhaustive_selection 0.1820, forward_selection 0.1813, learned_weights 0.2726, stacking 0.2727, threshold 0.0911, top_k 0.1864 | – | – |
| 4 | – | – | 0.0163 | 0.1013 | – | – | – |
| 5 | – | – | 0.0168 | 0.1041 | – | – | – |
| 6 | – | – | 4.3069 | 0.1166 | – | – | – |
| 7 | – | – | 4.8904 | 0.1147 | – | – | – |
| 8 | – | – | 5.4831 | – | backward_elimination 0.2469, best_party 0.1003, cost_aware 0.2002, diversity_selection 0.1879, dynamic_selection 0.2912, equal_weights 0.2757, exhaustive_selection 0.1823, forward_selection 0.1816, learned_weights 0.2725, stacking 0.2735, threshold 0.0915, top_k 0.1827 | – | – |
| 9 | – | – | 0.0163 | 0.1040 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
