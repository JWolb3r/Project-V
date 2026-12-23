# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84486 | 0.85524 |
| 3 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87883 | 0.88861 |
| 4 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 5 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89255 | 0.90159 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.81457 | 0.82360 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88807 | 0.89730 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87164 | 0.88075 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86152 | 0.87078 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89616 | 0.90489 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87738 | 0.88607 |
| 6 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85919 | 0.86751 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88634 | 0.89508 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86984 | 0.87963 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86868 | 0.87778 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88634 | 0.89508 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89497 | 0.90415 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89237 | 0.90159 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88634 | 0.89508 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88634 | 0.89508 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89004 | 0.89887 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89671 | 0.90582 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89237 | 0.90159 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88634 | 0.89508 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87780 | 0.88692 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85911 | 0.86992 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85911 | 0.86992 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88048 | 0.88959 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88721 | 0.89668 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87780 | 0.88692 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85911 | 0.86992 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85911 | 0.86992 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86758 | 0.87774 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88971 | 0.89864 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87093 | 0.87937 |
| 8 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85911 | 0.86992 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02080 | -0.01954 |
| 3 | – | 9 | paired | +0.01294 | +0.01362 |
| 5 | – | 1 | paired | +0.02745 | +0.02738 |
| 6 | backward_elimination | 1 | paired | -0.00591 | -0.00670 |
| 6 | best_party | 1 | paired | -0.05053 | -0.05062 |
| 6 | cost_aware | 1 | paired | -0.00591 | -0.00670 |
| 6 | diversity_selection | 1 | paired | -0.00591 | -0.00670 |
| 6 | dynamic_selection | 1 | paired | +0.02297 | +0.02309 |
| 6 | equal_weights | 1 | paired | +0.00654 | +0.00654 |
| 6 | exhaustive_selection | 1 | paired | -0.00591 | -0.00670 |
| 6 | forward_selection | 1 | paired | -0.00591 | -0.00670 |
| 6 | learned_weights | 1 | paired | -0.00358 | -0.00343 |
| 6 | stacking | 1 | paired | +0.03106 | +0.03068 |
| 6 | threshold | 1 | paired | +0.01228 | +0.01186 |
| 6 | top_k | 1 | paired | -0.00591 | -0.00670 |
| 7 | backward_elimination | 9 | paired | +0.02045 | +0.02010 |
| 7 | best_party | 9 | paired | +0.00395 | +0.00465 |
| 7 | cost_aware | 9 | paired | +0.00278 | +0.00279 |
| 7 | diversity_selection | 9 | paired | +0.02045 | +0.02010 |
| 7 | dynamic_selection | 9 | paired | +0.02908 | +0.02916 |
| 7 | equal_weights | 9 | paired | +0.02648 | +0.02660 |
| 7 | exhaustive_selection | 9 | paired | +0.02045 | +0.02010 |
| 7 | forward_selection | 9 | paired | +0.02045 | +0.02010 |
| 7 | learned_weights | 9 | paired | +0.02415 | +0.02388 |
| 7 | stacking | 9 | paired | +0.03082 | +0.03083 |
| 7 | threshold | 9 | paired | +0.02648 | +0.02660 |
| 7 | top_k | 9 | paired | +0.02045 | +0.02010 |
| 8 | backward_elimination | 4 | paired | +0.01215 | +0.01214 |
| 8 | best_party | 4 | paired | -0.00655 | -0.00486 |
| 8 | cost_aware | 4 | paired | -0.00655 | -0.00486 |
| 8 | diversity_selection | 4 | paired | +0.01482 | +0.01481 |
| 8 | dynamic_selection | 4 | paired | +0.02155 | +0.02191 |
| 8 | equal_weights | 4 | paired | +0.01215 | +0.01214 |
| 8 | exhaustive_selection | 4 | paired | -0.00655 | -0.00486 |
| 8 | forward_selection | 4 | paired | -0.00655 | -0.00486 |
| 8 | learned_weights | 4 | paired | +0.00192 | +0.00296 |
| 8 | stacking | 4 | paired | +0.02405 | +0.02387 |
| 8 | threshold | 4 | paired | +0.00527 | +0.00459 |
| 8 | top_k | 4 | paired | -0.00655 | -0.00486 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00267 | +0.00285 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00267 | +0.00285 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00267 | +0.00285 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02453 | +0.02472 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01771 | -0.01694 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00750 | +0.00780 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00979 | +0.00940 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02864 | +0.02846 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00890 | +0.00851 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00322 | -0.00292 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00653 | +0.00715 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01505 | +0.01509 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01468 | +0.01435 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4995 | 286.0137 | – | – | – |
| 2 | – | – | 0.3194 | 212.6012 | – | 3796992 | – |
| 3 | – | – | 0.4440 | 235.1123 | – | 3919872 | – |
| 4 | – | – | 1.2120 | 256.2864 | – | – | – |
| 5 | – | – | 0.2363 | 211.5612 | – | 3522560 | – |
| 6 | – | – | 2.4126 | – | backward_elimination 169.9462, best_party 47.1766, cost_aware 183.7324, diversity_selection 177.4051, dynamic_selection 204.4786, equal_weights 205.9105, exhaustive_selection 173.7353, forward_selection 171.0250, learned_weights 199.7283, stacking 268.4748, threshold 577.0231, top_k 512.1584 | 25288704 | – |
| 7 | – | – | 1.8664 | – | backward_elimination 570.7318, best_party 134.4208, cost_aware 143.0520, diversity_selection 491.6623, dynamic_selection 318.1142, equal_weights 305.9202, exhaustive_selection 156.3333, forward_selection 180.1573, learned_weights 382.4255, stacking 522.3578, threshold 252.1427, top_k 321.9394 | 25014272 | – |
| 8 | – | – | 3.2241 | – | backward_elimination 308.9405, best_party 10.0293, cost_aware 10.1119, diversity_selection 248.7754, dynamic_selection 328.0207, equal_weights 280.8027, exhaustive_selection 10.4223, forward_selection 10.3928, learned_weights 270.5500, stacking 283.5375, threshold 184.1314, top_k 5.3017 | 25288704 | – |
| 9 | – | – | 0.5380 | 268.1129 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
