# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 2 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86440 | 0.87419 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84805 | 0.85645 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85625 | 0.86513 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84805 | 0.85645 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85345 | 0.86244 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85914 | 0.86827 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84805 | 0.85645 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.84943 | 0.85847 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87482 | 0.88370 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85979 | 0.86827 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88280 | 0.89198 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85979 | 0.86827 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |
| 5 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86410 | 0.87405 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86410 | 0.87405 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86410 | 0.87405 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88868 | 0.89800 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87188 | 0.88120 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88527 | 0.89451 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 7 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86923 | 0.87785 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87609 | 0.88496 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00070 | -0.00002 |
| 3 | backward_elimination | 1 | paired | -0.01567 | -0.01574 |
| 3 | best_party | 1 | paired | -0.01567 | -0.01574 |
| 3 | cost_aware | 1 | paired | -0.01567 | -0.01574 |
| 3 | diversity_selection | 1 | paired | -0.01705 | -0.01776 |
| 3 | dynamic_selection | 1 | paired | -0.00885 | -0.00908 |
| 3 | equal_weights | 1 | paired | -0.01705 | -0.01776 |
| 3 | exhaustive_selection | 1 | paired | -0.01567 | -0.01574 |
| 3 | forward_selection | 1 | paired | -0.01567 | -0.01574 |
| 3 | learned_weights | 1 | paired | -0.01165 | -0.01177 |
| 3 | stacking | 1 | paired | -0.00596 | -0.00594 |
| 3 | threshold | 1 | paired | -0.01705 | -0.01776 |
| 3 | top_k | 1 | paired | -0.01567 | -0.01574 |
| 4 | backward_elimination | 6 | paired | +0.01043 | +0.01018 |
| 4 | best_party | 6 | paired | +0.01043 | +0.01018 |
| 4 | cost_aware | 6 | paired | +0.01043 | +0.01018 |
| 4 | diversity_selection | 6 | paired | +0.01043 | +0.01018 |
| 4 | dynamic_selection | 6 | paired | +0.00916 | +0.00892 |
| 4 | equal_weights | 6 | paired | -0.00587 | -0.00650 |
| 4 | exhaustive_selection | 6 | paired | +0.01043 | +0.01018 |
| 4 | forward_selection | 6 | paired | +0.01043 | +0.01018 |
| 4 | learned_weights | 6 | paired | +0.01043 | +0.01018 |
| 4 | stacking | 6 | paired | +0.01714 | +0.01721 |
| 4 | threshold | 6 | paired | -0.00587 | -0.00650 |
| 4 | top_k | 6 | paired | +0.01043 | +0.01018 |
| 5 | – | 8 | paired | -0.00179 | -0.00094 |
| 7 | backward_elimination | 8 | paired | +0.00334 | +0.00286 |
| 7 | best_party | 8 | paired | -0.00179 | -0.00094 |
| 7 | cost_aware | 8 | paired | -0.00179 | -0.00094 |
| 7 | diversity_selection | 8 | paired | +0.00334 | +0.00286 |
| 7 | dynamic_selection | 8 | paired | +0.02278 | +0.02302 |
| 7 | equal_weights | 8 | paired | +0.00334 | +0.00286 |
| 7 | exhaustive_selection | 8 | paired | +0.00334 | +0.00286 |
| 7 | forward_selection | 8 | paired | +0.00334 | +0.00286 |
| 7 | learned_weights | 8 | paired | +0.00599 | +0.00622 |
| 7 | stacking | 8 | paired | +0.01937 | +0.01952 |
| 7 | threshold | 8 | paired | +0.00334 | +0.00286 |
| 7 | top_k | 8 | paired | +0.00334 | +0.00286 |
| 9 | – | 6 | paired | +0.01043 | +0.01018 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00713 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00234 | -0.00217 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00265 | +0.00307 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00770 | +0.00762 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00713 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00159 | +0.00154 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00109 | -0.00157 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00063 | -0.00090 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00063 | -0.00090 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00234 | -0.00217 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00063 | -0.00090 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01019 | +0.01026 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00063 | -0.00090 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6350 | 204.1062 | – | – | – |
| 2 | – | – | 0.3208 | 126.6459 | – | 2887680 | – |
| 3 | – | – | 1.1402 | – | backward_elimination 114.5506, best_party 122.3829, cost_aware 112.8573, diversity_selection 241.6277, dynamic_selection 229.0006, equal_weights 234.4841, exhaustive_selection 131.8961, forward_selection 110.4089, learned_weights 234.2227, stacking 238.7273, threshold 230.3547, top_k 128.4040 | 23072768 | – |
| 4 | – | – | 1.0532 | – | backward_elimination 126.0486, best_party 111.0251, cost_aware 111.7922, diversity_selection 114.1779, dynamic_selection 231.3183, equal_weights 236.3085, exhaustive_selection 115.9119, forward_selection 112.3121, learned_weights 229.5649, stacking 232.9233, threshold 237.4287, top_k 124.5777 | 27508736 | – |
| 5 | – | – | 0.2236 | 117.4100 | – | 3559424 | – |
| 6 | – | – | 0.4807 | 198.0410 | – | – | – |
| 7 | – | – | 1.0079 | – | backward_elimination 241.6109, best_party 111.4827, cost_aware 122.2244, diversity_selection 238.9088, dynamic_selection 237.9647, equal_weights 238.6213, exhaustive_selection 241.8384, forward_selection 238.0817, learned_weights 223.5878, stacking 227.1536, threshold 243.1696, top_k 232.4554 | 23375872 | – |
| 8 | – | – | 0.5768 | 214.9061 | – | – | – |
| 9 | – | – | 0.3321 | 123.9390 | – | 4014080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
