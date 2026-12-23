# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84763 | 0.85621 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80897 | 0.81748 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84763 | 0.85621 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88319 | 0.89223 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89289 | 0.90233 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88865 | 0.89777 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84763 | 0.85621 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84763 | 0.85621 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89254 | 0.90152 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.90116 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88865 | 0.89777 |
| 2 | unsw-nb15-binary | knn | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84763 | 0.85621 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89786 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80037 | 0.80876 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82544 | 0.83331 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89786 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89393 | 0.90295 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88780 | 0.89696 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89786 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89786 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88489 | 0.89372 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89323 | 0.90204 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88340 | 0.89212 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88923 | 0.89786 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81437 | 0.82327 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83473 | 0.84331 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88906 | 0.89846 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88359 | 0.89288 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88688 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84260 | 0.85181 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88938 | 0.89862 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88359 | 0.89288 |
| 4 | unsw-nb15-binary | knn | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87792 | 0.88688 |
| 5 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 6 | unsw-nb15-binary | knn | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81437 | 0.82327 |
| 7 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 8 | unsw-nb15-binary | knn | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80897 | 0.81748 |
| 9 | unsw-nb15-binary | knn | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86616 | 0.87803 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.01826 | -0.01877 |
| 2 | best_party | 7 | paired | -0.05692 | -0.05751 |
| 2 | cost_aware | 7 | paired | -0.01826 | -0.01877 |
| 2 | diversity_selection | 7 | paired | +0.01730 | +0.01725 |
| 2 | dynamic_selection | 7 | paired | +0.02700 | +0.02734 |
| 2 | equal_weights | 7 | paired | +0.02276 | +0.02278 |
| 2 | exhaustive_selection | 7 | paired | -0.01826 | -0.01877 |
| 2 | forward_selection | 7 | paired | -0.01826 | -0.01877 |
| 2 | learned_weights | 7 | paired | +0.02665 | +0.02654 |
| 2 | stacking | 7 | paired | +0.02629 | +0.02618 |
| 2 | threshold | 7 | paired | +0.02276 | +0.02278 |
| 2 | top_k | 7 | paired | -0.01826 | -0.01877 |
| 3 | backward_elimination | 5 | paired | +0.02357 | +0.02308 |
| 3 | best_party | 5 | paired | -0.06529 | -0.06601 |
| 3 | cost_aware | 5 | paired | -0.04022 | -0.04146 |
| 3 | diversity_selection | 5 | paired | +0.02357 | +0.02308 |
| 3 | dynamic_selection | 5 | paired | +0.02827 | +0.02818 |
| 3 | equal_weights | 5 | paired | +0.02214 | +0.02218 |
| 3 | exhaustive_selection | 5 | paired | +0.02357 | +0.02308 |
| 3 | forward_selection | 5 | paired | +0.02357 | +0.02308 |
| 3 | learned_weights | 5 | paired | +0.01923 | +0.01894 |
| 3 | stacking | 5 | paired | +0.02757 | +0.02726 |
| 3 | threshold | 5 | paired | +0.01774 | +0.01735 |
| 3 | top_k | 5 | paired | +0.02357 | +0.02308 |
| 4 | backward_elimination | 1 | paired | +0.01282 | +0.01267 |
| 4 | best_party | 1 | paired | -0.05073 | -0.05094 |
| 4 | cost_aware | 1 | paired | -0.03037 | -0.03091 |
| 4 | diversity_selection | 1 | paired | +0.01282 | +0.01267 |
| 4 | dynamic_selection | 1 | paired | +0.02396 | +0.02424 |
| 4 | equal_weights | 1 | paired | +0.01849 | +0.01867 |
| 4 | exhaustive_selection | 1 | paired | +0.01282 | +0.01267 |
| 4 | forward_selection | 1 | paired | +0.01282 | +0.01267 |
| 4 | learned_weights | 1 | paired | -0.02250 | -0.02240 |
| 4 | stacking | 1 | paired | +0.02428 | +0.02441 |
| 4 | threshold | 1 | paired | +0.01849 | +0.01867 |
| 4 | top_k | 1 | paired | +0.01282 | +0.01267 |
| 6 | – | 1 | paired | -0.05073 | -0.05094 |
| 8 | – | 7 | paired | -0.05692 | -0.05751 |
| 9 | – | 5 | paired | +0.00050 | +0.00326 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00604 | +0.00566 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00604 | +0.00566 |
| knn | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00604 | +0.00566 |
| knn | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05764 | -0.05816 |
| knn | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00779 | +0.00769 |
| knn | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02113 | +0.02121 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01790 | +0.01767 |
| knn | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02605 | +0.02595 |
| knn | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03572 | -0.03507 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02641 | +0.02659 |
| knn | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02961 | -0.03038 |
| knn | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00604 | +0.00566 |
| knn | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01967 | +0.01960 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1241 | 264.0436 | – | – | – |
| 2 | – | – | 2.5328 | – | backward_elimination 235.6999, best_party 13.0801, cost_aware 220.2763, diversity_selection 303.7510, dynamic_selection 325.1317, equal_weights 324.6390, exhaustive_selection 218.3839, forward_selection 216.6128, learned_weights 314.8493, stacking 318.1081, threshold 313.7531, top_k 195.4088 | 24768512 | – |
| 3 | – | – | 2.8127 | – | backward_elimination 255.2250, best_party 57.4579, cost_aware 61.4431, diversity_selection 260.7389, dynamic_selection 319.7071, equal_weights 311.8150, exhaustive_selection 266.6117, forward_selection 279.2230, learned_weights 318.4682, stacking 310.1286, threshold 179.0384, top_k 195.7274 | 26370048 | – |
| 4 | – | – | 2.7265 | – | backward_elimination 292.7637, best_party 15.3004, cost_aware 99.7938, diversity_selection 302.5389, dynamic_selection 327.7335, equal_weights 295.3985, exhaustive_selection 253.5336, forward_selection 282.1001, learned_weights 303.0710, stacking 299.0788, threshold 296.2333, top_k 304.3993 | 24322048 | – |
| 5 | – | – | 0.8613 | 267.0739 | – | – | – |
| 6 | – | – | 0.0770 | 11.7735 | – | 2867200 | – |
| 7 | – | – | 0.5505 | 275.7305 | – | – | – |
| 8 | – | – | 0.1002 | 13.0775 | – | 2596864 | – |
| 9 | – | – | 0.1973 | 21.2356 | – | 3432448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
