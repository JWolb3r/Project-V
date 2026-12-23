# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52333 | 0.77056 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48663 | 0.76102 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48761 | 0.75629 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49774 | 0.76072 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49900 | 0.75621 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.46509 | 0.76360 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49774 | 0.76072 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49672 | 0.75557 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50381 | 0.75516 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51815 | 0.76246 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48041 | 0.76933 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.51663 | 0.76084 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52333 | 0.77056 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39609 | 0.73820 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.44504 | 0.74970 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.45990 | 0.76440 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47391 | 0.75576 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00281 | +0.00966 |
| 2 | – | 7 | paired | -0.03472 | -0.00024 |
| 4 | backward_elimination | 8 | paired | -0.01845 | -0.00650 |
| 4 | best_party | 8 | paired | -0.01845 | -0.00650 |
| 4 | cost_aware | 8 | paired | -0.01845 | -0.00650 |
| 4 | diversity_selection | 8 | paired | -0.01845 | -0.00650 |
| 4 | dynamic_selection | 8 | paired | -0.02756 | -0.00578 |
| 4 | equal_weights | 8 | paired | -0.01743 | -0.00134 |
| 4 | exhaustive_selection | 8 | paired | -0.01845 | -0.00650 |
| 4 | forward_selection | 8 | paired | -0.01845 | -0.00650 |
| 4 | learned_weights | 8 | paired | -0.01617 | -0.00586 |
| 4 | stacking | 8 | paired | -0.05008 | +0.00154 |
| 4 | threshold | 8 | paired | -0.01743 | -0.00134 |
| 4 | top_k | 8 | paired | -0.01845 | -0.00650 |
| 5 | – | 8 | paired | -0.01845 | -0.00650 |
| 6 | backward_elimination | 7 | paired | -0.00472 | -0.00042 |
| 6 | best_party | 7 | paired | -0.00472 | -0.00042 |
| 6 | cost_aware | 7 | paired | -0.00472 | -0.00042 |
| 6 | diversity_selection | 7 | paired | -0.00472 | -0.00042 |
| 6 | dynamic_selection | 7 | paired | -0.01754 | -0.00610 |
| 6 | equal_weights | 7 | paired | -0.00321 | +0.00120 |
| 6 | exhaustive_selection | 7 | paired | -0.00472 | -0.00042 |
| 6 | forward_selection | 7 | paired | -0.00472 | -0.00042 |
| 6 | learned_weights | 7 | paired | -0.00472 | -0.00042 |
| 6 | stacking | 7 | paired | -0.04094 | +0.00807 |
| 6 | threshold | 7 | paired | -0.00472 | -0.00042 |
| 6 | top_k | 7 | paired | -0.00472 | -0.00042 |
| 9 | backward_elimination | 3 | paired | -0.04662 | -0.00514 |
| 9 | best_party | 3 | paired | +0.00281 | +0.00966 |
| 9 | cost_aware | 3 | paired | -0.04662 | -0.00514 |
| 9 | diversity_selection | 3 | paired | -0.04662 | -0.00514 |
| 9 | dynamic_selection | 3 | paired | -0.12443 | -0.02270 |
| 9 | equal_weights | 3 | paired | -0.04662 | -0.00514 |
| 9 | exhaustive_selection | 3 | paired | -0.04662 | -0.00514 |
| 9 | forward_selection | 3 | paired | -0.04662 | -0.00514 |
| 9 | learned_weights | 3 | paired | -0.07548 | -0.01120 |
| 9 | stacking | 3 | paired | -0.06062 | +0.00350 |
| 9 | threshold | 3 | paired | -0.04662 | -0.00514 |
| 9 | top_k | 3 | paired | -0.04662 | -0.00514 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03212 | -0.00582 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05055 | +0.00437 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00679 | +0.00091 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05651 | -0.01153 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01679 | +0.00097 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02292 | -0.00230 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02326 | -0.00402 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02242 | -0.00176 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0232 | 1.9214 | – | – | – |
| 2 | – | – | 0.0254 | 1.9469 | – | – | – |
| 3 | – | – | 17.4120 | 1.8415 | – | – | – |
| 4 | – | – | 17.8051 | – | backward_elimination 1.9278, best_party 1.8623, cost_aware 1.7902, diversity_selection 1.7759, dynamic_selection 3.7016, equal_weights 3.6697, exhaustive_selection 1.8456, forward_selection 1.7962, learned_weights 3.6367, stacking 3.6423, threshold 3.6565, top_k 1.7878 | – | – |
| 5 | – | – | 0.0242 | 1.7780 | – | – | – |
| 6 | – | – | 18.8950 | – | backward_elimination 1.8737, best_party 1.8391, cost_aware 1.7768, diversity_selection 1.7356, dynamic_selection 3.6943, equal_weights 3.7925, exhaustive_selection 1.8792, forward_selection 1.8656, learned_weights 3.9029, stacking 3.6204, threshold 1.9272, top_k 1.8086 | – | – |
| 7 | – | – | 18.6517 | 1.9018 | – | – | – |
| 8 | – | – | 17.3926 | 1.8078 | – | – | – |
| 9 | – | – | 17.9988 | – | backward_elimination 3.6121, best_party 1.8096, cost_aware 3.6005, diversity_selection 3.5223, dynamic_selection 3.5442, equal_weights 3.5361, exhaustive_selection 3.5477, forward_selection 3.5674, learned_weights 3.5496, stacking 3.6910, threshold 3.5432, top_k 3.5531 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
