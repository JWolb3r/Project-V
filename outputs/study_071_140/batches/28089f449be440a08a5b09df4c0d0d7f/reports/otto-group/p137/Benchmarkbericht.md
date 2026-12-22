# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 1 | otto-group | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60943 | 0.71639 |
| 1 | otto-group | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65682 | 0.75040 |
| 1 | otto-group | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 1 | otto-group | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67262 | 0.76640 |
| 1 | otto-group | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 1 | otto-group | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 1 | otto-group | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 1 | otto-group | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63716 | 0.74531 |
| 1 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73360 | 0.78911 |
| 1 | otto-group | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60943 | 0.71639 |
| 1 | otto-group | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67025 | 0.76535 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50978 | 0.64851 |
| 4 | otto-group | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50875 | 0.62613 |
| 5 | otto-group | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 5 | otto-group | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63849 | 0.71962 |
| 5 | otto-group | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 5 | otto-group | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 5 | otto-group | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66004 | 0.75945 |
| 5 | otto-group | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66719 | 0.76374 |
| 5 | otto-group | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 5 | otto-group | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 5 | otto-group | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66424 | 0.75113 |
| 5 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.73835 | 0.78499 |
| 5 | otto-group | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63849 | 0.71962 |
| 5 | otto-group | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66509 | 0.75210 |
| 6 | otto-group | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53649 | 0.66193 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 8 | otto-group | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59964 | 0.69748 |
| 8 | otto-group | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67102 | 0.75832 |
| 8 | otto-group | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 8 | otto-group | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67303 | 0.76422 |
| 8 | otto-group | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 8 | otto-group | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 8 | otto-group | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 8 | otto-group | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67303 | 0.76325 |
| 8 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72873 | 0.78264 |
| 8 | otto-group | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67102 | 0.75832 |
| 8 | otto-group | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67033 | 0.76471 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.07757 | -0.03491 |
| 1 | best_party | 9 | paired | -0.13840 | -0.08387 |
| 1 | cost_aware | 9 | paired | -0.09101 | -0.04985 |
| 1 | diversity_selection | 9 | paired | -0.07757 | -0.03491 |
| 1 | dynamic_selection | 9 | paired | -0.07520 | -0.03386 |
| 1 | equal_weights | 9 | paired | -0.07757 | -0.03491 |
| 1 | exhaustive_selection | 9 | paired | -0.07757 | -0.03491 |
| 1 | forward_selection | 9 | paired | -0.07757 | -0.03491 |
| 1 | learned_weights | 9 | paired | -0.11066 | -0.05495 |
| 1 | stacking | 9 | paired | -0.01422 | -0.01115 |
| 1 | threshold | 9 | paired | -0.13840 | -0.08387 |
| 1 | top_k | 9 | paired | -0.07757 | -0.03491 |
| 3 | – | 7 | paired | -0.23668 | -0.15053 |
| 4 | – | 9 | paired | -0.23907 | -0.17413 |
| 5 | backward_elimination | 7 | paired | -0.08137 | -0.04695 |
| 5 | best_party | 7 | paired | -0.10797 | -0.07943 |
| 5 | cost_aware | 7 | paired | -0.08137 | -0.04695 |
| 5 | diversity_selection | 7 | paired | -0.08137 | -0.04695 |
| 5 | dynamic_selection | 7 | paired | -0.08642 | -0.03959 |
| 5 | equal_weights | 7 | paired | -0.07927 | -0.03531 |
| 5 | exhaustive_selection | 7 | paired | -0.08137 | -0.04695 |
| 5 | forward_selection | 7 | paired | -0.08137 | -0.04695 |
| 5 | learned_weights | 7 | paired | -0.08221 | -0.04792 |
| 5 | stacking | 7 | paired | -0.00811 | -0.01406 |
| 5 | threshold | 7 | paired | -0.10797 | -0.07943 |
| 5 | top_k | 7 | paired | -0.08137 | -0.04695 |
| 6 | – | 2 | paired | -0.20950 | -0.13599 |
| 8 | backward_elimination | 2 | paired | -0.07566 | -0.03321 |
| 8 | best_party | 2 | paired | -0.14635 | -0.10044 |
| 8 | cost_aware | 2 | paired | -0.07496 | -0.03959 |
| 8 | diversity_selection | 2 | paired | -0.07566 | -0.03321 |
| 8 | dynamic_selection | 2 | paired | -0.07296 | -0.03369 |
| 8 | equal_weights | 2 | paired | -0.07566 | -0.03321 |
| 8 | exhaustive_selection | 2 | paired | -0.07566 | -0.03321 |
| 8 | forward_selection | 2 | paired | -0.07566 | -0.03321 |
| 8 | learned_weights | 2 | paired | -0.07295 | -0.03466 |
| 8 | stacking | 2 | paired | -0.01726 | -0.01527 |
| 8 | threshold | 2 | paired | -0.07496 | -0.03959 |
| 8 | top_k | 2 | paired | -0.07566 | -0.03321 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08245 | -0.04546 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07819 | -0.03571 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.10711 | -0.06763 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08861 | -0.04584 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01320 | -0.01349 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.13090 | -0.08791 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07820 | -0.03835 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07750 | -0.03448 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22842 | -0.15355 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07820 | -0.03835 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4944 | – | backward_elimination 0.3181, best_party 0.1066, cost_aware 0.2131, diversity_selection 0.3129, dynamic_selection 0.3120, equal_weights 0.2784, exhaustive_selection 0.2775, forward_selection 0.2769, learned_weights 0.3460, stacking 0.3084, threshold 0.1118, top_k 0.3057 | – | – |
| 2 | – | – | 4.2761 | 0.1173 | – | – | – |
| 3 | – | – | 0.0154 | 0.1007 | – | – | – |
| 4 | – | – | 0.0161 | 0.1011 | – | – | – |
| 5 | – | – | 5.2348 | – | backward_elimination 0.1854, best_party 0.0931, cost_aware 0.2018, diversity_selection 0.1935, dynamic_selection 0.3094, equal_weights 0.3044, exhaustive_selection 0.2030, forward_selection 0.1880, learned_weights 0.3082, stacking 0.3040, threshold 0.0946, top_k 0.1922 | – | – |
| 6 | – | – | 0.0152 | 0.1049 | – | – | – |
| 7 | – | – | 4.7242 | 0.1180 | – | – | – |
| 8 | – | – | 5.5061 | – | backward_elimination 0.2775, best_party 0.0953, cost_aware 0.1858, diversity_selection 0.2776, dynamic_selection 0.2772, equal_weights 0.2727, exhaustive_selection 0.2670, forward_selection 0.2661, learned_weights 0.2776, stacking 0.3083, threshold 0.1847, top_k 0.2778 | – | – |
| 9 | – | – | 4.2397 | 0.1153 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
