# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25185 | 0.54904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23697 | 0.54390 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38861 | 0.58225 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37108 | 0.57806 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25562 | 0.55003 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23584 | 0.54308 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36684 | 0.57924 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39274 | 0.58505 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36681 | 0.57919 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25256 | 0.54663 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23480 | 0.53993 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36390 | 0.57854 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39070 | 0.58588 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36444 | 0.57868 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00402 | +0.00049 |
| 2 | best_party | 1 | paired | +0.00402 | +0.00049 |
| 2 | cost_aware | 1 | paired | +0.00402 | +0.00049 |
| 2 | diversity_selection | 1 | paired | +0.00402 | +0.00049 |
| 2 | dynamic_selection | 1 | paired | -0.11521 | -0.02853 |
| 2 | equal_weights | 1 | paired | -0.13009 | -0.03366 |
| 2 | exhaustive_selection | 1 | paired | +0.00402 | +0.00049 |
| 2 | forward_selection | 1 | paired | +0.00402 | +0.00049 |
| 2 | learned_weights | 1 | paired | +0.00402 | +0.00049 |
| 2 | stacking | 1 | paired | +0.02155 | +0.00469 |
| 2 | threshold | 1 | paired | +0.00402 | +0.00049 |
| 2 | top_k | 1 | paired | +0.00402 | +0.00049 |
| 3 | – | 1 | paired | +0.00402 | +0.00049 |
| 4 | – | 5 | paired | -0.00208 | -0.00152 |
| 6 | – | 8 | paired | +0.00391 | -0.00222 |
| 7 | backward_elimination | 8 | paired | +0.00391 | -0.00222 |
| 7 | best_party | 8 | paired | +0.00391 | -0.00222 |
| 7 | cost_aware | 8 | paired | +0.00391 | -0.00222 |
| 7 | diversity_selection | 8 | paired | +0.00391 | -0.00222 |
| 7 | dynamic_selection | 8 | paired | -0.10728 | -0.03138 |
| 7 | equal_weights | 8 | paired | -0.12707 | -0.03833 |
| 7 | exhaustive_selection | 8 | paired | +0.00391 | -0.00222 |
| 7 | forward_selection | 8 | paired | +0.00391 | -0.00222 |
| 7 | learned_weights | 8 | paired | +0.00393 | -0.00217 |
| 7 | stacking | 8 | paired | +0.02983 | +0.00365 |
| 7 | threshold | 8 | paired | +0.00391 | -0.00222 |
| 7 | top_k | 8 | paired | +0.00391 | -0.00222 |
| 9 | backward_elimination | 5 | paired | -0.00208 | -0.00152 |
| 9 | best_party | 5 | paired | -0.00208 | -0.00152 |
| 9 | cost_aware | 5 | paired | -0.00208 | -0.00152 |
| 9 | diversity_selection | 5 | paired | -0.00208 | -0.00152 |
| 9 | dynamic_selection | 5 | paired | -0.11396 | -0.03357 |
| 9 | equal_weights | 5 | paired | -0.13172 | -0.04027 |
| 9 | exhaustive_selection | 5 | paired | -0.00208 | -0.00152 |
| 9 | forward_selection | 5 | paired | -0.00208 | -0.00152 |
| 9 | learned_weights | 5 | paired | -0.00263 | -0.00166 |
| 9 | stacking | 5 | paired | +0.02418 | +0.00568 |
| 9 | threshold | 5 | paired | -0.00208 | -0.00152 |
| 9 | top_k | 5 | paired | -0.00208 | -0.00152 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00178 | -0.00111 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02519 | +0.00467 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11215 | -0.03116 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12963 | -0.03742 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00195 | -0.00108 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 22.9058 | 0.2790 | – | – | – |
| 2 | – | – | 14.5183 | – | backward_elimination 0.1141, best_party 0.1038, cost_aware 0.1025, diversity_selection 0.1049, dynamic_selection 0.5527, equal_weights 0.5463, exhaustive_selection 0.1042, forward_selection 0.1314, learned_weights 0.5460, stacking 0.5487, threshold 0.1125, top_k 0.1102 | – | – |
| 3 | – | – | 0.0131 | 0.1344 | – | – | – |
| 4 | – | – | 0.0144 | 0.1829 | – | – | – |
| 5 | – | – | 19.6767 | 0.2590 | – | – | – |
| 6 | – | – | 0.0113 | 0.1332 | – | – | – |
| 7 | – | – | 12.7399 | – | backward_elimination 0.1131, best_party 0.1020, cost_aware 0.1058, diversity_selection 0.1024, dynamic_selection 0.5401, equal_weights 0.5321, exhaustive_selection 0.1017, forward_selection 0.1017, learned_weights 0.5505, stacking 0.5810, threshold 0.1039, top_k 0.1023 | – | – |
| 8 | – | – | 22.0446 | 0.3226 | – | – | – |
| 9 | – | – | 13.8822 | – | backward_elimination 0.1111, best_party 0.1073, cost_aware 0.1067, diversity_selection 0.1072, dynamic_selection 0.5340, equal_weights 0.5290, exhaustive_selection 0.1086, forward_selection 0.1077, learned_weights 0.5292, stacking 0.5487, threshold 0.1120, top_k 0.1114 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
