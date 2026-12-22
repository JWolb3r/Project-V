# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60772 | 0.76699 |
| 1 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51655 | 0.74864 |
| 1 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62653 | 0.75262 |
| 1 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70266 | 0.77779 |
| 1 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 1 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62570 | 0.74965 |
| 2 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15562 | 0.51197 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21512 | 0.51686 |
| 5 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54725 | 0.74817 |
| 5 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55727 | 0.75109 |
| 5 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48947 | 0.73772 |
| 5 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55341 | 0.73295 |
| 5 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66645 | 0.76432 |
| 5 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54640 | 0.71605 |
| 6 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 7 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54395 | 0.74629 |
| 7 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54906 | 0.75033 |
| 7 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47839 | 0.73505 |
| 7 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55700 | 0.73519 |
| 7 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67326 | 0.76446 |
| 7 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55391 | 0.71421 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.19791 | 0.51396 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.12216 | -0.06308 |
| 1 | best_party | 3 | paired | -0.12216 | -0.06308 |
| 1 | cost_aware | 3 | paired | -0.12216 | -0.06308 |
| 1 | diversity_selection | 3 | paired | -0.12216 | -0.06308 |
| 1 | dynamic_selection | 3 | paired | -0.14013 | -0.04574 |
| 1 | equal_weights | 3 | paired | -0.23131 | -0.06409 |
| 1 | exhaustive_selection | 3 | paired | -0.12216 | -0.06308 |
| 1 | forward_selection | 3 | paired | -0.12216 | -0.06308 |
| 1 | learned_weights | 3 | paired | -0.12132 | -0.06011 |
| 1 | stacking | 3 | paired | -0.04520 | -0.03495 |
| 1 | threshold | 3 | paired | -0.12216 | -0.06308 |
| 1 | top_k | 3 | paired | -0.12216 | -0.06308 |
| 2 | – | 3 | paired | -0.59224 | -0.30077 |
| 4 | – | 8 | paired | -0.53572 | -0.29422 |
| 5 | backward_elimination | 8 | paired | -0.20444 | -0.09503 |
| 5 | best_party | 8 | paired | -0.20444 | -0.09503 |
| 5 | cost_aware | 8 | paired | -0.20444 | -0.09503 |
| 5 | diversity_selection | 8 | paired | -0.20359 | -0.06291 |
| 5 | dynamic_selection | 8 | paired | -0.19357 | -0.05999 |
| 5 | equal_weights | 8 | paired | -0.26137 | -0.07336 |
| 5 | exhaustive_selection | 8 | paired | -0.20444 | -0.09503 |
| 5 | forward_selection | 8 | paired | -0.20444 | -0.09503 |
| 5 | learned_weights | 8 | paired | -0.19743 | -0.07813 |
| 5 | stacking | 8 | paired | -0.08439 | -0.04676 |
| 5 | threshold | 8 | paired | -0.20444 | -0.09503 |
| 5 | top_k | 8 | paired | -0.20444 | -0.09503 |
| 7 | backward_elimination | 6 | paired | -0.19866 | -0.09421 |
| 7 | best_party | 6 | paired | -0.19866 | -0.09421 |
| 7 | cost_aware | 6 | paired | -0.19866 | -0.09421 |
| 7 | diversity_selection | 6 | paired | -0.20862 | -0.06213 |
| 7 | dynamic_selection | 6 | paired | -0.20351 | -0.05809 |
| 7 | equal_weights | 6 | paired | -0.27418 | -0.07337 |
| 7 | exhaustive_selection | 6 | paired | -0.19866 | -0.09421 |
| 7 | forward_selection | 6 | paired | -0.19866 | -0.09421 |
| 7 | learned_weights | 6 | paired | -0.19556 | -0.07323 |
| 7 | stacking | 6 | paired | -0.07931 | -0.04396 |
| 7 | threshold | 6 | paired | -0.19866 | -0.09421 |
| 7 | top_k | 6 | paired | -0.19866 | -0.09421 |
| 9 | – | 6 | paired | -0.55465 | -0.29446 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.25562 | -0.07028 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17812 | -0.06271 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.56087 | -0.29648 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17144 | -0.07049 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06963 | -0.04189 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.17907 | -0.05461 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.3992 | – | backward_elimination 0.5496, best_party 0.5513, cost_aware 0.5420, diversity_selection 0.5402, dynamic_selection 1.5394, equal_weights 1.5037, exhaustive_selection 0.5462, forward_selection 0.5417, learned_weights 1.5015, stacking 1.4828, threshold 0.5164, top_k 0.5162 | – | – |
| 2 | – | – | 0.0345 | 0.5002 | – | – | – |
| 3 | – | – | 13.2236 | 0.6531 | – | – | – |
| 4 | – | – | 0.0298 | 0.5654 | – | – | – |
| 5 | – | – | 18.4815 | – | backward_elimination 0.5308, best_party 0.5158, cost_aware 0.5320, diversity_selection 1.0052, dynamic_selection 1.5150, equal_weights 1.5111, exhaustive_selection 0.5208, forward_selection 0.5213, learned_weights 1.5045, stacking 1.4977, threshold 0.5094, top_k 0.5001 | – | – |
| 6 | – | – | 12.8383 | 0.6076 | – | – | – |
| 7 | – | – | 18.6299 | – | backward_elimination 0.5189, best_party 0.5147, cost_aware 0.5122, diversity_selection 0.9963, dynamic_selection 1.5080, equal_weights 1.5119, exhaustive_selection 0.5156, forward_selection 0.5246, learned_weights 1.5091, stacking 1.5240, threshold 0.5196, top_k 0.5237 | – | – |
| 8 | – | – | 13.3994 | 0.6521 | – | – | – |
| 9 | – | – | 0.0457 | 0.5761 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
