# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79172 | 0.98562 |
| 1 | scania-aps-failure | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83234 | 0.98750 |
| 1 | scania-aps-failure | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80905 | 0.98606 |
| 1 | scania-aps-failure | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82732 | 0.98725 |
| 1 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86009 | 0.98881 |
| 1 | scania-aps-failure | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83012 | 0.98738 |
| 1 | scania-aps-failure | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83234 | 0.98750 |
| 2 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 3 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 4 | scania-aps-failure | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79984 | 0.98513 |
| 5 | scania-aps-failure | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 5 | scania-aps-failure | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82348 | 0.98650 |
| 5 | scania-aps-failure | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82348 | 0.98650 |
| 5 | scania-aps-failure | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82348 | 0.98650 |
| 5 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81196 | 0.98675 |
| 5 | scania-aps-failure | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 5 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82789 | 0.98738 |
| 5 | scania-aps-failure | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82348 | 0.98650 |
| 5 | scania-aps-failure | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82562 | 0.98719 |
| 5 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86460 | 0.98913 |
| 5 | scania-aps-failure | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83130 | 0.98762 |
| 5 | scania-aps-failure | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82789 | 0.98738 |
| 6 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81711 | 0.98656 |
| 8 | scania-aps-failure | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82212 | 0.98719 |
| 8 | scania-aps-failure | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 8 | scania-aps-failure | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 8 | scania-aps-failure | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 8 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79795 | 0.98625 |
| 8 | scania-aps-failure | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 8 | scania-aps-failure | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 8 | scania-aps-failure | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84145 | 0.98831 |
| 8 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86339 | 0.98944 |
| 8 | scania-aps-failure | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82675 | 0.98756 |
| 8 | scania-aps-failure | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84076 | 0.98769 |
| 9 | scania-aps-failure | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.76535 | 0.98344 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00201 | +0.00038 |
| 1 | best_party | 2 | paired | -0.02307 | -0.00094 |
| 1 | cost_aware | 2 | paired | -0.02307 | -0.00094 |
| 1 | diversity_selection | 2 | paired | -0.02307 | -0.00094 |
| 1 | dynamic_selection | 2 | paired | -0.04041 | -0.00138 |
| 1 | equal_weights | 2 | paired | -0.00201 | +0.00038 |
| 1 | exhaustive_selection | 2 | paired | +0.00021 | +0.00050 |
| 1 | forward_selection | 2 | paired | -0.02307 | -0.00094 |
| 1 | learned_weights | 2 | paired | -0.00481 | +0.00025 |
| 1 | stacking | 2 | paired | +0.02796 | +0.00181 |
| 1 | threshold | 2 | paired | -0.00201 | +0.00038 |
| 1 | top_k | 2 | paired | +0.00021 | +0.00050 |
| 4 | – | 3 | paired | -0.03585 | -0.00262 |
| 5 | backward_elimination | 6 | paired | -0.00153 | +0.00025 |
| 5 | best_party | 6 | paired | -0.00934 | -0.00087 |
| 5 | cost_aware | 6 | paired | -0.00934 | -0.00087 |
| 5 | diversity_selection | 6 | paired | -0.00934 | -0.00087 |
| 5 | dynamic_selection | 6 | paired | -0.02086 | -0.00062 |
| 5 | equal_weights | 6 | paired | -0.00153 | +0.00025 |
| 5 | exhaustive_selection | 6 | paired | -0.00493 | +0.00000 |
| 5 | forward_selection | 6 | paired | -0.00934 | -0.00087 |
| 5 | learned_weights | 6 | paired | -0.00720 | -0.00019 |
| 5 | stacking | 6 | paired | +0.03178 | +0.00175 |
| 5 | threshold | 6 | paired | -0.00153 | +0.00025 |
| 5 | top_k | 6 | paired | -0.00493 | +0.00000 |
| 7 | – | 6 | paired | -0.01571 | -0.00081 |
| 8 | backward_elimination | 3 | paired | -0.01357 | -0.00056 |
| 8 | best_party | 3 | paired | +0.00506 | -0.00006 |
| 8 | cost_aware | 3 | paired | +0.00506 | -0.00006 |
| 8 | diversity_selection | 3 | paired | +0.00506 | -0.00006 |
| 8 | dynamic_selection | 3 | paired | -0.03775 | -0.00150 |
| 8 | equal_weights | 3 | paired | -0.00895 | -0.00019 |
| 8 | exhaustive_selection | 3 | paired | +0.00506 | -0.00006 |
| 8 | forward_selection | 3 | paired | +0.00506 | -0.00006 |
| 8 | learned_weights | 3 | paired | +0.00575 | +0.00056 |
| 8 | stacking | 3 | paired | +0.02770 | +0.00169 |
| 8 | threshold | 3 | paired | -0.00895 | -0.00019 |
| 8 | top_k | 3 | paired | +0.00506 | -0.00006 |
| 9 | – | 2 | paired | -0.06678 | -0.00356 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00117 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00416 | +0.00015 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00416 | +0.00015 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00209 | +0.00021 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02915 | +0.00175 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00570 | +0.00002 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03945 | -0.00233 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00011 | +0.00015 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00912 | -0.00062 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00011 | +0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.9362 | – | backward_elimination 30.3942, best_party 5.7443, cost_aware 6.2148, diversity_selection 5.7413, dynamic_selection 29.9268, equal_weights 29.0290, exhaustive_selection 17.3546, forward_selection 5.4760, learned_weights 33.5127, stacking 30.8701, threshold 29.1755, top_k 18.6484 | 23158784 | – |
| 2 | – | – | 2.6486 | 18.1215 | – | – | – |
| 3 | – | – | 0.8888 | 18.1080 | – | – | – |
| 4 | – | – | 0.2984 | 6.0149 | – | 5320704 | – |
| 5 | – | – | 4.9394 | – | backward_elimination 26.4810, best_party 4.6156, cost_aware 6.9078, diversity_selection 6.0534, dynamic_selection 30.2993, equal_weights 33.7552, exhaustive_selection 16.5122, forward_selection 8.3868, learned_weights 30.1281, stacking 28.9885, threshold 27.8085, top_k 18.9303 | 24436736 | – |
| 6 | – | – | 1.2387 | 17.0053 | – | – | – |
| 7 | – | – | 0.2560 | 7.8767 | – | 4599808 | – |
| 8 | – | – | 4.3265 | – | backward_elimination 16.0143, best_party 6.7375, cost_aware 6.9515, diversity_selection 5.2019, dynamic_selection 30.2852, equal_weights 25.9008, exhaustive_selection 5.5821, forward_selection 5.7642, learned_weights 35.3557, stacking 29.5187, threshold 28.3893, top_k 6.3128 | 22913024 | – |
| 9 | – | – | 0.2823 | 8.1610 | – | 3915776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
