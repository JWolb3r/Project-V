# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29612 | 0.56180 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28552 | 0.55848 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38874 | 0.58593 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40892 | 0.59004 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39000 | 0.58578 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30165 | 0.56300 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30474 | 0.56562 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39422 | 0.58857 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40294 | 0.59212 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39511 | 0.58882 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29433 | 0.56333 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29894 | 0.56505 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38870 | 0.58776 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40653 | 0.59087 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39136 | 0.58762 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00552 | -0.00298 |
| 1 | best_party | 5 | paired | -0.00552 | -0.00298 |
| 1 | cost_aware | 5 | paired | -0.00552 | -0.00298 |
| 1 | diversity_selection | 5 | paired | -0.00552 | -0.00298 |
| 1 | dynamic_selection | 5 | paired | -0.09941 | -0.02696 |
| 1 | equal_weights | 5 | paired | -0.11001 | -0.03029 |
| 1 | exhaustive_selection | 5 | paired | -0.00552 | -0.00298 |
| 1 | forward_selection | 5 | paired | -0.00552 | -0.00298 |
| 1 | learned_weights | 5 | paired | -0.00678 | -0.00284 |
| 1 | stacking | 5 | paired | +0.01340 | +0.00127 |
| 1 | threshold | 5 | paired | -0.00552 | -0.00298 |
| 1 | top_k | 5 | paired | -0.00552 | -0.00298 |
| 2 | – | 6 | paired | -0.00239 | -0.00468 |
| 3 | – | 8 | paired | -0.00090 | -0.00138 |
| 4 | – | 5 | paired | -0.00552 | -0.00298 |
| 7 | backward_elimination | 8 | paired | -0.00090 | -0.00138 |
| 7 | best_party | 8 | paired | -0.00090 | -0.00138 |
| 7 | cost_aware | 8 | paired | -0.00090 | -0.00138 |
| 7 | diversity_selection | 8 | paired | -0.00090 | -0.00138 |
| 7 | dynamic_selection | 8 | paired | -0.09436 | -0.02720 |
| 7 | equal_weights | 8 | paired | -0.09127 | -0.02458 |
| 7 | exhaustive_selection | 8 | paired | -0.00090 | -0.00138 |
| 7 | forward_selection | 8 | paired | -0.00090 | -0.00138 |
| 7 | learned_weights | 8 | paired | -0.00179 | -0.00163 |
| 7 | stacking | 8 | paired | +0.00692 | +0.00192 |
| 7 | threshold | 8 | paired | -0.00090 | -0.00138 |
| 7 | top_k | 8 | paired | -0.00090 | -0.00138 |
| 9 | backward_elimination | 6 | paired | -0.00239 | -0.00468 |
| 9 | best_party | 6 | paired | -0.00239 | -0.00468 |
| 9 | cost_aware | 6 | paired | -0.00239 | -0.00468 |
| 9 | diversity_selection | 6 | paired | -0.00239 | -0.00468 |
| 9 | dynamic_selection | 6 | paired | -0.09942 | -0.02897 |
| 9 | equal_weights | 6 | paired | -0.09482 | -0.02724 |
| 9 | exhaustive_selection | 6 | paired | -0.00239 | -0.00468 |
| 9 | forward_selection | 6 | paired | -0.00239 | -0.00468 |
| 9 | learned_weights | 6 | paired | -0.00505 | -0.00453 |
| 9 | stacking | 6 | paired | +0.01277 | -0.00143 |
| 9 | threshold | 6 | paired | -0.00239 | -0.00468 |
| 9 | top_k | 6 | paired | -0.00239 | -0.00468 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09870 | -0.02737 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00454 | -0.00300 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01103 | +0.00059 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09773 | -0.02771 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00294 | -0.00302 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.8639 | – | backward_elimination 0.1264, best_party 0.1220, cost_aware 0.1120, diversity_selection 0.1161, dynamic_selection 0.3633, equal_weights 0.3529, exhaustive_selection 0.1196, forward_selection 0.1132, learned_weights 0.3568, stacking 0.3544, threshold 0.1153, top_k 0.1119 | – | – |
| 2 | – | – | 0.0111 | 0.1310 | – | – | – |
| 3 | – | – | 0.0107 | 0.1541 | – | – | – |
| 4 | – | – | 0.0106 | 0.1338 | – | – | – |
| 5 | – | – | 11.2764 | 0.1927 | – | – | – |
| 6 | – | – | 8.5999 | 0.1912 | – | – | – |
| 7 | – | – | 8.0550 | – | backward_elimination 0.1103, best_party 0.1097, cost_aware 0.1098, diversity_selection 0.1094, dynamic_selection 0.3437, equal_weights 0.3400, exhaustive_selection 0.1054, forward_selection 0.1073, learned_weights 0.3404, stacking 0.3426, threshold 0.1079, top_k 0.1074 | – | – |
| 8 | – | – | 8.6093 | 0.1872 | – | – | – |
| 9 | – | – | 7.8267 | – | backward_elimination 0.1190, best_party 0.1270, cost_aware 0.1148, diversity_selection 0.1148, dynamic_selection 0.3487, equal_weights 0.3410, exhaustive_selection 0.1065, forward_selection 0.1062, learned_weights 0.3268, stacking 0.3216, threshold 0.1071, top_k 0.1047 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
