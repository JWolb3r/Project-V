# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 1 | otto-group | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62054 | 0.71000 |
| 1 | otto-group | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66726 | 0.75485 |
| 1 | otto-group | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 1 | otto-group | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66884 | 0.76503 |
| 1 | otto-group | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 1 | otto-group | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 1 | otto-group | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 1 | otto-group | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66401 | 0.75420 |
| 1 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73284 | 0.78571 |
| 1 | otto-group | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62054 | 0.71000 |
| 1 | otto-group | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67184 | 0.76705 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58802 | 0.67380 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67597 | 0.76414 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67808 | 0.76689 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73608 | 0.78895 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67957 | 0.76713 |
| 4 | otto-group | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55351 | 0.67445 |
| 5 | otto-group | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54348 | 0.65789 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56932 | 0.68439 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56932 | 0.68439 |
| 9 | otto-group | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66294 | 0.76228 |
| 9 | otto-group | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |
| 9 | otto-group | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65264 | 0.75808 |
| 9 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73474 | 0.78919 |
| 9 | otto-group | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62738 | 0.73925 |
| 9 | otto-group | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66332 | 0.76277 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.07415 | -0.03087 |
| 1 | best_party | 2 | paired | -0.12544 | -0.08791 |
| 1 | cost_aware | 2 | paired | -0.07873 | -0.04307 |
| 1 | diversity_selection | 2 | paired | -0.07415 | -0.03087 |
| 1 | dynamic_selection | 2 | paired | -0.07715 | -0.03289 |
| 1 | equal_weights | 2 | paired | -0.07415 | -0.03087 |
| 1 | exhaustive_selection | 2 | paired | -0.07415 | -0.03087 |
| 1 | forward_selection | 2 | paired | -0.07415 | -0.03087 |
| 1 | learned_weights | 2 | paired | -0.08198 | -0.04371 |
| 1 | stacking | 2 | paired | -0.01315 | -0.01220 |
| 1 | threshold | 2 | paired | -0.12544 | -0.08791 |
| 1 | top_k | 2 | paired | -0.07415 | -0.03087 |
| 3 | backward_elimination | 6 | paired | -0.06689 | -0.03192 |
| 3 | best_party | 6 | paired | -0.15844 | -0.12524 |
| 3 | cost_aware | 6 | paired | -0.06689 | -0.03192 |
| 3 | diversity_selection | 6 | paired | -0.06689 | -0.03192 |
| 3 | dynamic_selection | 6 | paired | -0.07048 | -0.03491 |
| 3 | equal_weights | 6 | paired | -0.06689 | -0.03192 |
| 3 | exhaustive_selection | 6 | paired | -0.06689 | -0.03192 |
| 3 | forward_selection | 6 | paired | -0.06689 | -0.03192 |
| 3 | learned_weights | 6 | paired | -0.06838 | -0.03216 |
| 3 | stacking | 6 | paired | -0.01038 | -0.01010 |
| 3 | threshold | 6 | paired | -0.06689 | -0.03192 |
| 3 | top_k | 6 | paired | -0.06689 | -0.03192 |
| 4 | – | 2 | paired | -0.19248 | -0.12346 |
| 5 | – | 6 | paired | -0.20298 | -0.14116 |
| 7 | – | 8 | paired | -0.17850 | -0.11587 |
| 9 | backward_elimination | 8 | paired | -0.08451 | -0.03749 |
| 9 | best_party | 8 | paired | -0.17850 | -0.11587 |
| 9 | cost_aware | 8 | paired | -0.08451 | -0.03749 |
| 9 | diversity_selection | 8 | paired | -0.08451 | -0.03749 |
| 9 | dynamic_selection | 8 | paired | -0.08488 | -0.03798 |
| 9 | equal_weights | 8 | paired | -0.08451 | -0.03749 |
| 9 | exhaustive_selection | 8 | paired | -0.08451 | -0.03749 |
| 9 | forward_selection | 8 | paired | -0.08451 | -0.03749 |
| 9 | learned_weights | 8 | paired | -0.09519 | -0.04218 |
| 9 | stacking | 8 | paired | -0.01308 | -0.01107 |
| 9 | threshold | 8 | paired | -0.12045 | -0.06101 |
| 9 | top_k | 8 | paired | -0.08451 | -0.03749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10426 | -0.06028 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01220 | -0.01112 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15413 | -0.10967 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08185 | -0.03935 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07671 | -0.03749 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07751 | -0.03526 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07518 | -0.03342 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19132 | -0.12683 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6347 | – | backward_elimination 0.2880, best_party 0.0937, cost_aware 0.2004, diversity_selection 0.2979, dynamic_selection 0.3510, equal_weights 0.3609, exhaustive_selection 0.3044, forward_selection 0.2776, learned_weights 0.2757, stacking 0.3076, threshold 0.1213, top_k 0.3285 | – | – |
| 2 | – | – | 4.4684 | 0.1266 | – | – | – |
| 3 | – | – | 5.7235 | – | backward_elimination 0.3324, best_party 0.1295, cost_aware 0.3395, diversity_selection 0.2956, dynamic_selection 0.2859, equal_weights 0.2766, exhaustive_selection 0.2762, forward_selection 0.2775, learned_weights 0.2764, stacking 0.2895, threshold 0.2744, top_k 0.2743 | – | – |
| 4 | – | – | 0.0168 | 0.1113 | – | – | – |
| 5 | – | – | 0.0159 | 0.1018 | – | – | – |
| 6 | – | – | 4.4568 | 0.1260 | – | – | – |
| 7 | – | – | 0.0160 | 0.1023 | – | – | – |
| 8 | – | – | 4.8929 | 0.1432 | – | – | – |
| 9 | – | – | 6.2034 | – | backward_elimination 0.2751, best_party 0.0931, cost_aware 0.3097, diversity_selection 0.3435, dynamic_selection 0.3432, equal_weights 0.3125, exhaustive_selection 0.2775, forward_selection 0.2806, learned_weights 0.2766, stacking 0.2777, threshold 0.1800, top_k 0.2703 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
