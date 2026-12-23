# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.29163 | 0.56057 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31612 | 0.56914 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38944 | 0.58279 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.28838 | 0.56009 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32186 | 0.56996 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35227 | 0.57505 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38597 | 0.58265 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35459 | 0.57465 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.28669 | 0.55711 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31553 | 0.56626 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35506 | 0.57497 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39608 | 0.58558 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35613 | 0.57433 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.36019 | 0.57885 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00271 | -0.00256 |
| 1 | best_party | 9 | paired | -0.00271 | -0.00256 |
| 1 | cost_aware | 9 | paired | -0.00271 | -0.00256 |
| 1 | diversity_selection | 9 | paired | -0.00271 | -0.00256 |
| 1 | dynamic_selection | 9 | paired | -0.07127 | -0.02084 |
| 1 | equal_weights | 9 | paired | -0.04678 | -0.01227 |
| 1 | exhaustive_selection | 9 | paired | -0.00271 | -0.00256 |
| 1 | forward_selection | 9 | paired | -0.00271 | -0.00256 |
| 1 | learned_weights | 9 | paired | -0.00271 | -0.00256 |
| 1 | stacking | 9 | paired | +0.02653 | +0.00138 |
| 1 | threshold | 9 | paired | -0.00271 | -0.00256 |
| 1 | top_k | 9 | paired | -0.00271 | -0.00256 |
| 3 | – | 2 | paired | -0.01247 | -0.00291 |
| 4 | – | 8 | paired | -0.01040 | -0.00587 |
| 5 | backward_elimination | 2 | paired | -0.01247 | -0.00291 |
| 5 | best_party | 2 | paired | -0.01247 | -0.00291 |
| 5 | cost_aware | 2 | paired | -0.01247 | -0.00291 |
| 5 | diversity_selection | 2 | paired | -0.01247 | -0.00291 |
| 5 | dynamic_selection | 2 | paired | -0.07868 | -0.01747 |
| 5 | equal_weights | 2 | paired | -0.04520 | -0.00760 |
| 5 | exhaustive_selection | 2 | paired | -0.01247 | -0.00291 |
| 5 | forward_selection | 2 | paired | -0.01247 | -0.00291 |
| 5 | learned_weights | 2 | paired | -0.01479 | -0.00252 |
| 5 | stacking | 2 | paired | +0.01891 | +0.00508 |
| 5 | threshold | 2 | paired | -0.01247 | -0.00291 |
| 5 | top_k | 2 | paired | -0.01247 | -0.00291 |
| 6 | backward_elimination | 8 | paired | -0.01040 | -0.00587 |
| 6 | best_party | 8 | paired | -0.01040 | -0.00587 |
| 6 | cost_aware | 8 | paired | -0.01040 | -0.00587 |
| 6 | diversity_selection | 8 | paired | -0.01040 | -0.00587 |
| 6 | dynamic_selection | 8 | paired | -0.07983 | -0.02310 |
| 6 | equal_weights | 8 | paired | -0.05099 | -0.01395 |
| 6 | exhaustive_selection | 8 | paired | -0.01040 | -0.00587 |
| 6 | forward_selection | 8 | paired | -0.01040 | -0.00587 |
| 6 | learned_weights | 8 | paired | -0.01146 | -0.00524 |
| 6 | stacking | 8 | paired | +0.02956 | +0.00538 |
| 6 | threshold | 8 | paired | -0.01040 | -0.00587 |
| 6 | top_k | 8 | paired | -0.01040 | -0.00587 |
| 7 | – | 9 | paired | -0.00271 | -0.00256 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00965 | -0.00344 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04766 | -0.01127 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.07660 | -0.02047 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02500 | +0.00395 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00853 | -0.00378 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.0594 | – | backward_elimination 0.0996, best_party 0.0889, cost_aware 0.0890, diversity_selection 0.0915, dynamic_selection 0.1746, equal_weights 0.1758, exhaustive_selection 0.1121, forward_selection 0.1027, learned_weights 0.2155, stacking 0.2079, threshold 0.1230, top_k 0.1215 | – | – |
| 2 | – | – | 19.6466 | 0.2077 | – | – | – |
| 3 | – | – | 0.0093 | 0.1058 | – | – | – |
| 4 | – | – | 0.0091 | 0.1114 | – | – | – |
| 5 | – | – | 9.6832 | – | backward_elimination 0.1271, best_party 0.1112, cost_aware 0.1072, diversity_selection 0.1218, dynamic_selection 0.2181, equal_weights 0.2357, exhaustive_selection 0.1231, forward_selection 0.1213, learned_weights 0.1807, stacking 0.2172, threshold 0.1221, top_k 0.1300 | – | – |
| 6 | – | – | 9.5550 | – | backward_elimination 0.1234, best_party 0.1241, cost_aware 0.1183, diversity_selection 0.1088, dynamic_selection 0.1990, equal_weights 0.2084, exhaustive_selection 0.1231, forward_selection 0.1017, learned_weights 0.1798, stacking 0.1768, threshold 0.0967, top_k 0.1054 | – | – |
| 7 | – | – | 0.0105 | 0.1555 | – | – | – |
| 8 | – | – | 15.4740 | 0.1868 | – | – | – |
| 9 | – | – | 20.6193 | 0.2090 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
