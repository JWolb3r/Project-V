# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82210 | 0.98725 |
| 1 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79192 | 0.98506 |
| 1 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79192 | 0.98506 |
| 1 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79192 | 0.98506 |
| 1 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78175 | 0.98544 |
| 1 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81608 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82210 | 0.98725 |
| 1 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79192 | 0.98506 |
| 1 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81551 | 0.98700 |
| 1 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86906 | 0.98981 |
| 1 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81608 | 0.98706 |
| 1 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.82210 | 0.98725 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 5 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.76899 | 0.98350 |
| 6 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81245 | 0.98687 |
| 6 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78639 | 0.98456 |
| 6 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78639 | 0.98456 |
| 6 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78639 | 0.98456 |
| 6 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77200 | 0.98506 |
| 6 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81245 | 0.98687 |
| 6 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81204 | 0.98669 |
| 6 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78639 | 0.98456 |
| 6 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81557 | 0.98694 |
| 6 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86689 | 0.98950 |
| 6 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81245 | 0.98687 |
| 6 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81204 | 0.98669 |
| 7 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80115 | 0.98544 |
| 8 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81295 | 0.98700 |
| 8 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79736 | 0.98506 |
| 8 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79736 | 0.98506 |
| 8 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79736 | 0.98506 |
| 8 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.78527 | 0.98575 |
| 8 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81295 | 0.98700 |
| 8 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80992 | 0.98681 |
| 8 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79736 | 0.98506 |
| 8 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83136 | 0.98781 |
| 8 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87242 | 0.98987 |
| 8 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81295 | 0.98700 |
| 8 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81295 | 0.98700 |
| 9 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79736 | 0.98506 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01360 | -0.00050 |
| 1 | best_party | 3 | paired | -0.04377 | -0.00269 |
| 1 | cost_aware | 3 | paired | -0.04377 | -0.00269 |
| 1 | diversity_selection | 3 | paired | -0.04377 | -0.00269 |
| 1 | dynamic_selection | 3 | paired | -0.05395 | -0.00231 |
| 1 | equal_weights | 3 | paired | -0.01962 | -0.00069 |
| 1 | exhaustive_selection | 3 | paired | -0.01360 | -0.00050 |
| 1 | forward_selection | 3 | paired | -0.04377 | -0.00269 |
| 1 | learned_weights | 3 | paired | -0.02019 | -0.00075 |
| 1 | stacking | 3 | paired | +0.03336 | +0.00206 |
| 1 | threshold | 3 | paired | -0.01962 | -0.00069 |
| 1 | top_k | 3 | paired | -0.01360 | -0.00050 |
| 5 | – | 3 | paired | -0.06670 | -0.00425 |
| 6 | backward_elimination | 2 | paired | -0.01968 | -0.00013 |
| 6 | best_party | 2 | paired | -0.04574 | -0.00244 |
| 6 | cost_aware | 2 | paired | -0.04574 | -0.00244 |
| 6 | diversity_selection | 2 | paired | -0.04574 | -0.00244 |
| 6 | dynamic_selection | 2 | paired | -0.06013 | -0.00194 |
| 6 | equal_weights | 2 | paired | -0.01968 | -0.00013 |
| 6 | exhaustive_selection | 2 | paired | -0.02009 | -0.00031 |
| 6 | forward_selection | 2 | paired | -0.04574 | -0.00244 |
| 6 | learned_weights | 2 | paired | -0.01656 | -0.00006 |
| 6 | stacking | 2 | paired | +0.03476 | +0.00250 |
| 6 | threshold | 2 | paired | -0.01968 | -0.00013 |
| 6 | top_k | 2 | paired | -0.02009 | -0.00031 |
| 7 | – | 2 | paired | -0.03098 | -0.00156 |
| 8 | backward_elimination | 4 | paired | -0.01987 | -0.00038 |
| 8 | best_party | 4 | paired | -0.03546 | -0.00231 |
| 8 | cost_aware | 4 | paired | -0.03546 | -0.00231 |
| 8 | diversity_selection | 4 | paired | -0.03546 | -0.00231 |
| 8 | dynamic_selection | 4 | paired | -0.04756 | -0.00162 |
| 8 | equal_weights | 4 | paired | -0.01987 | -0.00038 |
| 8 | exhaustive_selection | 4 | paired | -0.02290 | -0.00056 |
| 8 | forward_selection | 4 | paired | -0.03546 | -0.00231 |
| 8 | learned_weights | 4 | paired | -0.00146 | +0.00044 |
| 8 | stacking | 4 | paired | +0.03960 | +0.00250 |
| 8 | threshold | 4 | paired | -0.01987 | -0.00038 |
| 8 | top_k | 4 | paired | -0.01987 | -0.00038 |
| 9 | – | 4 | paired | -0.03546 | -0.00231 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01274 | -0.00013 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04438 | -0.00271 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01972 | -0.00040 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03591 | +0.00235 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01972 | -0.00040 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05388 | -0.00196 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01772 | -0.00033 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01786 | -0.00040 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01886 | -0.00046 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5393 | – | backward_elimination 8.8602, best_party 2.6976, cost_aware 3.0732, diversity_selection 3.9419, dynamic_selection 15.6155, equal_weights 13.7889, exhaustive_selection 8.0945, forward_selection 3.8480, learned_weights 19.9956, stacking 18.1516, threshold 31.4085, top_k 21.0999 | 23691264 | – |
| 2 | – | – | 1.2453 | 11.3448 | – | – | – |
| 3 | – | – | 1.0039 | 10.0346 | – | – | – |
| 4 | – | – | 1.0697 | 12.0345 | – | – | – |
| 5 | – | – | 0.1784 | 4.1079 | – | 5070848 | – |
| 6 | – | – | 2.8388 | – | backward_elimination 23.9920, best_party 3.8978, cost_aware 5.6627, diversity_selection 4.5134, dynamic_selection 27.9261, equal_weights 30.3552, exhaustive_selection 11.5966, forward_selection 6.9403, learned_weights 25.5680, stacking 31.0263, threshold 24.9372, top_k 15.6381 | 23322624 | – |
| 7 | – | – | 0.2352 | 4.1614 | – | 4050944 | – |
| 8 | – | – | 2.3809 | – | backward_elimination 21.7421, best_party 3.2033, cost_aware 3.2369, diversity_selection 3.8793, dynamic_selection 26.2239, equal_weights 27.2182, exhaustive_selection 17.7980, forward_selection 6.4695, learned_weights 31.9652, stacking 29.6968, threshold 30.4256, top_k 32.8536 | 23736320 | – |
| 9 | – | – | 0.2378 | 3.0023 | – | 4452352 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
