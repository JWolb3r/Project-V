# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35335 | 0.54262 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.33053 | 0.54424 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35335 | 0.54262 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36435 | 0.53934 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32830 | 0.55104 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35335 | 0.54262 |
| 1 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32718 | 0.54811 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35400 | 0.54214 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36677 | 0.53919 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32784 | 0.55234 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 5 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 6 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.37263 | 0.53505 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35701 | 0.54272 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.33241 | 0.54449 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35701 | 0.54272 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36971 | 0.53911 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32477 | 0.55254 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35701 | 0.54272 |
| 7 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |
| 8 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36661 | 0.53518 |
| 9 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36913 | 0.53349 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00123 | -0.00587 |
| 1 | best_party | 2 | paired | -0.00123 | -0.00587 |
| 1 | cost_aware | 2 | paired | -0.00123 | -0.00587 |
| 1 | diversity_selection | 2 | paired | -0.01449 | +0.00157 |
| 1 | dynamic_selection | 2 | paired | -0.03732 | +0.00318 |
| 1 | equal_weights | 2 | paired | -0.01449 | +0.00157 |
| 1 | exhaustive_selection | 2 | paired | -0.00123 | -0.00587 |
| 1 | forward_selection | 2 | paired | -0.00123 | -0.00587 |
| 1 | learned_weights | 2 | paired | -0.00349 | -0.00171 |
| 1 | stacking | 2 | paired | -0.03955 | +0.00998 |
| 1 | threshold | 2 | paired | -0.01449 | +0.00157 |
| 1 | top_k | 2 | paired | -0.00123 | -0.00587 |
| 4 | backward_elimination | 3 | paired | +0.00519 | +0.00015 |
| 4 | best_party | 3 | paired | +0.00519 | +0.00015 |
| 4 | cost_aware | 3 | paired | +0.00519 | +0.00015 |
| 4 | diversity_selection | 3 | paired | +0.00519 | +0.00015 |
| 4 | dynamic_selection | 3 | paired | -0.04027 | +0.01320 |
| 4 | equal_weights | 3 | paired | -0.01345 | +0.00724 |
| 4 | exhaustive_selection | 3 | paired | +0.00519 | +0.00015 |
| 4 | forward_selection | 3 | paired | +0.00519 | +0.00015 |
| 4 | learned_weights | 3 | paired | -0.00068 | +0.00429 |
| 4 | stacking | 3 | paired | -0.03961 | +0.01744 |
| 4 | threshold | 3 | paired | +0.00519 | +0.00015 |
| 4 | top_k | 3 | paired | +0.00519 | +0.00015 |
| 6 | – | 3 | paired | +0.00519 | +0.00015 |
| 7 | backward_elimination | 5 | paired | -0.00199 | -0.00597 |
| 7 | best_party | 5 | paired | -0.00199 | -0.00597 |
| 7 | cost_aware | 5 | paired | -0.00199 | -0.00597 |
| 7 | diversity_selection | 5 | paired | -0.01411 | +0.00326 |
| 7 | dynamic_selection | 5 | paired | -0.03870 | +0.00503 |
| 7 | equal_weights | 5 | paired | -0.01411 | +0.00326 |
| 7 | exhaustive_selection | 5 | paired | -0.00199 | -0.00597 |
| 7 | forward_selection | 5 | paired | -0.00199 | -0.00597 |
| 7 | learned_weights | 5 | paired | -0.00141 | -0.00035 |
| 7 | stacking | 5 | paired | -0.04635 | +0.01308 |
| 7 | threshold | 5 | paired | -0.01411 | +0.00326 |
| 7 | top_k | 5 | paired | -0.00199 | -0.00597 |
| 8 | – | 2 | paired | -0.00123 | -0.00587 |
| 9 | – | 5 | paired | -0.00199 | -0.00597 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03876 | +0.00714 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00781 | +0.00166 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00781 | +0.00166 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00186 | +0.00074 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01402 | +0.00402 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04183 | +0.01350 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00065 | -0.00390 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8607 | – | backward_elimination 59.0554, best_party 49.4397, cost_aware 60.6010, diversity_selection 83.4282, dynamic_selection 84.8237, equal_weights 81.4093, exhaustive_selection 59.4484, forward_selection 47.2270, learned_weights 62.8590, stacking 80.5616, threshold 85.4735, top_k 44.4128 | 102014976 | – |
| 2 | – | – | 3.1919 | 57.7628 | – | – | – |
| 3 | – | – | 3.4969 | 59.6678 | – | – | – |
| 4 | – | – | 1.7638 | – | backward_elimination 47.5998, best_party 50.8870, cost_aware 52.1287, diversity_selection 51.4050, dynamic_selection 84.2560, equal_weights 79.0792, exhaustive_selection 53.2442, forward_selection 50.7521, learned_weights 81.3780, stacking 86.8310, threshold 51.7954, top_k 60.4672 | 98349056 | – |
| 5 | – | – | 3.2726 | 57.7006 | – | – | – |
| 6 | – | – | 0.4765 | 39.1381 | – | 13529088 | – |
| 7 | – | – | 1.7351 | – | backward_elimination 47.2826, best_party 42.9051, cost_aware 41.2130, diversity_selection 68.5715, dynamic_selection 72.6331, equal_weights 81.6302, exhaustive_selection 46.7708, forward_selection 42.1362, learned_weights 76.4864, stacking 66.3831, threshold 60.3790, top_k 48.0731 | 96862208 | – |
| 8 | – | – | 0.4706 | 37.9109 | – | 12955648 | – |
| 9 | – | – | 0.5160 | 36.3814 | – | 12636160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
