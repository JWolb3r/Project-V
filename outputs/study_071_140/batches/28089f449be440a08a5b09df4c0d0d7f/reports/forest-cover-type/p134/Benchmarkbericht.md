# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 3 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19791 | 0.51396 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60772 | 0.76699 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51655 | 0.74864 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62653 | 0.75262 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70266 | 0.77779 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.62570 | 0.74965 |
| 5 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54725 | 0.74817 |
| 5 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55727 | 0.75109 |
| 5 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48947 | 0.73772 |
| 5 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55341 | 0.73295 |
| 5 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66645 | 0.76432 |
| 5 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 5 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54640 | 0.71605 |
| 6 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 7 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54395 | 0.74629 |
| 7 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54906 | 0.75033 |
| 7 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47839 | 0.73505 |
| 7 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55700 | 0.73519 |
| 7 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67326 | 0.76446 |
| 7 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 7 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55391 | 0.71421 |
| 8 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.21512 | 0.51686 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15562 | 0.51197 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.55465 | -0.29446 |
| 4 | backward_elimination | 1 | paired | -0.12216 | -0.06308 |
| 4 | best_party | 1 | paired | -0.12216 | -0.06308 |
| 4 | cost_aware | 1 | paired | -0.12216 | -0.06308 |
| 4 | diversity_selection | 1 | paired | -0.12216 | -0.06308 |
| 4 | dynamic_selection | 1 | paired | -0.14013 | -0.04574 |
| 4 | equal_weights | 1 | paired | -0.23131 | -0.06409 |
| 4 | exhaustive_selection | 1 | paired | -0.12216 | -0.06308 |
| 4 | forward_selection | 1 | paired | -0.12216 | -0.06308 |
| 4 | learned_weights | 1 | paired | -0.12132 | -0.06011 |
| 4 | stacking | 1 | paired | -0.04520 | -0.03495 |
| 4 | threshold | 1 | paired | -0.12216 | -0.06308 |
| 4 | top_k | 1 | paired | -0.12216 | -0.06308 |
| 5 | backward_elimination | 6 | paired | -0.20444 | -0.09503 |
| 5 | best_party | 6 | paired | -0.20444 | -0.09503 |
| 5 | cost_aware | 6 | paired | -0.20444 | -0.09503 |
| 5 | diversity_selection | 6 | paired | -0.20359 | -0.06291 |
| 5 | dynamic_selection | 6 | paired | -0.19357 | -0.05999 |
| 5 | equal_weights | 6 | paired | -0.26137 | -0.07336 |
| 5 | exhaustive_selection | 6 | paired | -0.20444 | -0.09503 |
| 5 | forward_selection | 6 | paired | -0.20444 | -0.09503 |
| 5 | learned_weights | 6 | paired | -0.19743 | -0.07813 |
| 5 | stacking | 6 | paired | -0.08439 | -0.04676 |
| 5 | threshold | 6 | paired | -0.20444 | -0.09503 |
| 5 | top_k | 6 | paired | -0.20444 | -0.09503 |
| 7 | backward_elimination | 2 | paired | -0.19866 | -0.09421 |
| 7 | best_party | 2 | paired | -0.19866 | -0.09421 |
| 7 | cost_aware | 2 | paired | -0.19866 | -0.09421 |
| 7 | diversity_selection | 2 | paired | -0.20862 | -0.06213 |
| 7 | dynamic_selection | 2 | paired | -0.20351 | -0.05809 |
| 7 | equal_weights | 2 | paired | -0.27418 | -0.07337 |
| 7 | exhaustive_selection | 2 | paired | -0.19866 | -0.09421 |
| 7 | forward_selection | 2 | paired | -0.19866 | -0.09421 |
| 7 | learned_weights | 2 | paired | -0.19556 | -0.07323 |
| 7 | stacking | 2 | paired | -0.07931 | -0.04396 |
| 7 | threshold | 2 | paired | -0.19866 | -0.09421 |
| 7 | top_k | 2 | paired | -0.19866 | -0.09421 |
| 8 | – | 6 | paired | -0.53572 | -0.29422 |
| 9 | – | 1 | paired | -0.59224 | -0.30077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06963 | -0.04189 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.25562 | -0.07028 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.56087 | -0.29648 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17812 | -0.06271 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17907 | -0.05461 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17144 | -0.07049 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17509 | -0.08411 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0382 | 0.6102 | – | – | – |
| 2 | – | – | 12.9503 | 0.6036 | – | – | – |
| 3 | – | – | 0.0430 | 0.6020 | – | – | – |
| 4 | – | – | 17.9806 | – | backward_elimination 0.5276, best_party 0.5311, cost_aware 0.5229, diversity_selection 0.5202, dynamic_selection 1.4744, equal_weights 1.4462, exhaustive_selection 0.5192, forward_selection 0.5274, learned_weights 1.4678, stacking 1.4476, threshold 0.5215, top_k 0.5223 | – | – |
| 5 | – | – | 18.6363 | – | backward_elimination 0.5223, best_party 0.5132, cost_aware 0.5436, diversity_selection 1.0454, dynamic_selection 1.5831, equal_weights 1.5676, exhaustive_selection 0.5408, forward_selection 0.5421, learned_weights 1.5574, stacking 1.5697, threshold 0.5252, top_k 0.5152 | – | – |
| 6 | – | – | 12.9644 | 0.6327 | – | – | – |
| 7 | – | – | 19.2141 | – | backward_elimination 0.5361, best_party 0.5248, cost_aware 0.5175, diversity_selection 1.0510, dynamic_selection 1.5738, equal_weights 1.5888, exhaustive_selection 0.5353, forward_selection 0.5260, learned_weights 1.5734, stacking 1.5800, threshold 0.5428, top_k 0.5283 | – | – |
| 8 | – | – | 0.0343 | 0.5838 | – | – | – |
| 9 | – | – | 0.0425 | 0.5303 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
