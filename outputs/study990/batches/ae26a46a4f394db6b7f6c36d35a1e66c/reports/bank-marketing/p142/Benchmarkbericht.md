# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.53181 | 0.88157 |
| 2 | bank-marketing | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49306 | 0.88289 |
| 3 | bank-marketing | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46987 | 0.88300 |
| 3 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 3 | bank-marketing | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52168 | 0.88709 |
| 3 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61368 | 0.89174 |
| 3 | bank-marketing | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58197 | 0.89218 |
| 3 | bank-marketing | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60723 | 0.89074 |
| 4 | bank-marketing | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47088 | 0.88322 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52519 | 0.88765 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.60935 | 0.89119 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56920 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59887 | 0.89152 |
| 7 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 8 | bank-marketing | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46991 | 0.88311 |
| 8 | bank-marketing | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47181 | 0.88322 |
| 8 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 8 | bank-marketing | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57931 | 0.89085 |
| 8 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61681 | 0.89097 |
| 8 | bank-marketing | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57471 | 0.89185 |
| 8 | bank-marketing | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62135 | 0.89141 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.09607 | -0.00929 |
| 2 | – | 9 | paired | -0.15139 | -0.01150 |
| 3 | backward_elimination | 5 | paired | -0.03793 | -0.00288 |
| 3 | best_party | 5 | paired | -0.03793 | -0.00288 |
| 3 | cost_aware | 5 | paired | -0.03793 | -0.00288 |
| 3 | diversity_selection | 5 | paired | -0.03793 | -0.00288 |
| 3 | dynamic_selection | 5 | paired | -0.17623 | -0.01062 |
| 3 | equal_weights | 5 | paired | -0.17529 | -0.01062 |
| 3 | exhaustive_selection | 5 | paired | -0.03793 | -0.00288 |
| 3 | forward_selection | 5 | paired | -0.03793 | -0.00288 |
| 3 | learned_weights | 5 | paired | -0.12348 | -0.00652 |
| 3 | stacking | 5 | paired | -0.03148 | -0.00188 |
| 3 | threshold | 5 | paired | -0.06319 | -0.00144 |
| 3 | top_k | 5 | paired | -0.03793 | -0.00288 |
| 4 | – | 5 | paired | -0.17623 | -0.01062 |
| 6 | backward_elimination | 7 | paired | -0.02901 | +0.00066 |
| 6 | best_party | 7 | paired | -0.02901 | +0.00066 |
| 6 | cost_aware | 7 | paired | -0.02901 | +0.00066 |
| 6 | diversity_selection | 7 | paired | -0.02901 | +0.00066 |
| 6 | dynamic_selection | 7 | paired | -0.15895 | -0.00785 |
| 6 | equal_weights | 7 | paired | -0.15701 | -0.00763 |
| 6 | exhaustive_selection | 7 | paired | -0.02901 | +0.00066 |
| 6 | forward_selection | 7 | paired | -0.02901 | +0.00066 |
| 6 | learned_weights | 7 | paired | -0.10270 | -0.00321 |
| 6 | stacking | 7 | paired | -0.01853 | +0.00033 |
| 6 | threshold | 7 | paired | -0.05868 | +0.00066 |
| 6 | top_k | 7 | paired | -0.02901 | +0.00066 |
| 8 | backward_elimination | 9 | paired | -0.02310 | -0.00299 |
| 8 | best_party | 9 | paired | -0.02310 | -0.00299 |
| 8 | cost_aware | 9 | paired | -0.02310 | -0.00299 |
| 8 | diversity_selection | 9 | paired | -0.02310 | -0.00299 |
| 8 | dynamic_selection | 9 | paired | -0.17454 | -0.01128 |
| 8 | equal_weights | 9 | paired | -0.17264 | -0.01117 |
| 8 | exhaustive_selection | 9 | paired | -0.02310 | -0.00299 |
| 8 | forward_selection | 9 | paired | -0.02310 | -0.00299 |
| 8 | learned_weights | 9 | paired | -0.06513 | -0.00354 |
| 8 | stacking | 9 | paired | -0.02764 | -0.00343 |
| 8 | threshold | 9 | paired | -0.06974 | -0.00254 |
| 8 | top_k | 9 | paired | -0.02310 | -0.00299 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09710 | -0.00442 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16831 | -0.00981 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02589 | -0.00166 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06387 | -0.00111 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14123 | -0.01047 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03001 | -0.00173 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16991 | -0.00992 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0148 | 0.0381 | – | 434176 | – |
| 2 | – | – | 0.0157 | 0.0331 | – | 28672 | – |
| 3 | – | – | 0.7231 | – | backward_elimination 0.0381, best_party 0.0378, cost_aware 0.0370, diversity_selection 0.0529, dynamic_selection 0.1936, equal_weights 0.2549, exhaustive_selection 0.0540, forward_selection 0.0375, learned_weights 0.1867, stacking 0.1341, threshold 0.0570, top_k 0.0390 | 5713920 | – |
| 4 | – | – | 0.0138 | 0.0337 | – | 557056 | – |
| 5 | – | – | 0.4102 | 0.0526 | – | – | – |
| 6 | – | – | 0.7414 | – | backward_elimination 0.0374, best_party 0.0325, cost_aware 0.0367, diversity_selection 0.0333, dynamic_selection 0.1390, equal_weights 0.1588, exhaustive_selection 0.0470, forward_selection 0.0332, learned_weights 0.1389, stacking 0.1340, threshold 0.0852, top_k 0.0494 | 5541888 | – |
| 7 | – | – | 2.0628 | 0.0538 | – | – | – |
| 8 | – | – | 0.6775 | – | backward_elimination 0.0448, best_party 0.0396, cost_aware 0.0611, diversity_selection 0.0457, dynamic_selection 0.2281, equal_weights 0.1839, exhaustive_selection 0.0331, forward_selection 0.0384, learned_weights 0.1407, stacking 0.1600, threshold 0.1176, top_k 0.0541 | 6070272 | – |
| 9 | – | – | 0.4099 | 0.0497 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
