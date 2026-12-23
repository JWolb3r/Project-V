# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30998 | 0.67755 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32853 | 0.69582 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46992 | 0.75790 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42657 | 0.75270 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 2 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |
| 3 | unsw-nb15-multiclass | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 4 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 5 | unsw-nb15-multiclass | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 6 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31805 | 0.68161 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33659 | 0.69652 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47350 | 0.75884 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41410 | 0.75906 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 7 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47771 | 0.75577 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31967 | 0.68080 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34610 | 0.69980 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45174 | 0.74555 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42376 | 0.75685 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 8 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48002 | 0.75270 |
| 9 | unsw-nb15-multiclass | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48616 | 0.75168 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.09949 | +0.03285 |
| 2 | best_party | 4 | paired | +0.09949 | +0.03285 |
| 2 | cost_aware | 4 | paired | +0.09949 | +0.03285 |
| 2 | diversity_selection | 4 | paired | +0.09949 | +0.03285 |
| 2 | dynamic_selection | 4 | paired | -0.07670 | -0.04128 |
| 2 | equal_weights | 4 | paired | -0.05814 | -0.02302 |
| 2 | exhaustive_selection | 4 | paired | +0.09949 | +0.03285 |
| 2 | forward_selection | 4 | paired | +0.09949 | +0.03285 |
| 2 | learned_weights | 4 | paired | +0.08325 | +0.03907 |
| 2 | stacking | 4 | paired | +0.03990 | +0.03387 |
| 2 | threshold | 4 | paired | +0.09949 | +0.03285 |
| 2 | top_k | 4 | paired | +0.09949 | +0.03285 |
| 3 | – | 1 | paired | +0.08873 | +0.03391 |
| 5 | – | 6 | paired | +0.09316 | +0.03750 |
| 7 | backward_elimination | 6 | paired | +0.09316 | +0.03750 |
| 7 | best_party | 6 | paired | +0.09316 | +0.03750 |
| 7 | cost_aware | 6 | paired | +0.09316 | +0.03750 |
| 7 | diversity_selection | 6 | paired | +0.09316 | +0.03750 |
| 7 | dynamic_selection | 6 | paired | -0.06650 | -0.03665 |
| 7 | equal_weights | 6 | paired | -0.04796 | -0.02174 |
| 7 | exhaustive_selection | 6 | paired | +0.09316 | +0.03750 |
| 7 | forward_selection | 6 | paired | +0.09316 | +0.03750 |
| 7 | learned_weights | 6 | paired | +0.08895 | +0.04057 |
| 7 | stacking | 6 | paired | +0.02955 | +0.04079 |
| 7 | threshold | 6 | paired | +0.09316 | +0.03750 |
| 7 | top_k | 6 | paired | +0.09316 | +0.03750 |
| 8 | backward_elimination | 1 | paired | +0.08873 | +0.03391 |
| 8 | best_party | 1 | paired | +0.08873 | +0.03391 |
| 8 | cost_aware | 1 | paired | +0.08873 | +0.03391 |
| 8 | diversity_selection | 1 | paired | +0.08873 | +0.03391 |
| 8 | dynamic_selection | 1 | paired | -0.07162 | -0.03800 |
| 8 | equal_weights | 1 | paired | -0.04520 | -0.01900 |
| 8 | exhaustive_selection | 1 | paired | +0.08873 | +0.03391 |
| 8 | forward_selection | 1 | paired | +0.08873 | +0.03391 |
| 8 | learned_weights | 1 | paired | +0.06045 | +0.02675 |
| 8 | stacking | 1 | paired | +0.03246 | +0.03805 |
| 8 | threshold | 1 | paired | +0.08873 | +0.03391 |
| 8 | top_k | 1 | paired | +0.08873 | +0.03391 |
| 9 | – | 4 | paired | +0.09949 | +0.03285 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.07161 | -0.03864 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05043 | -0.02125 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03397 | +0.03757 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.03475 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07755 | +0.03546 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8271 | 271.4911 | – | – | – |
| 2 | – | – | 3.1811 | – | backward_elimination 223.9190, best_party 220.5222, cost_aware 226.6171, diversity_selection 226.8488, dynamic_selection 275.4104, equal_weights 253.7956, exhaustive_selection 215.5657, forward_selection 228.4756, learned_weights 287.0273, stacking 296.3405, threshold 236.0155, top_k 302.8115 | 26157056 | – |
| 3 | – | – | 0.3024 | 230.1707 | – | 4087808 | – |
| 4 | – | – | 0.8231 | 250.1635 | – | – | – |
| 5 | – | – | 0.3250 | 226.8844 | – | 3440640 | – |
| 6 | – | – | 0.7236 | 312.1749 | – | – | – |
| 7 | – | – | 3.2390 | – | backward_elimination 289.0792, best_party 280.8796, cost_aware 275.4941, diversity_selection 165.8001, dynamic_selection 124.7260, equal_weights 123.4772, exhaustive_selection 114.8229, forward_selection 152.8829, learned_weights 175.3389, stacking 177.0145, threshold 151.1716, top_k 148.5963 | 25124864 | – |
| 8 | – | – | 3.2647 | – | backward_elimination 153.1672, best_party 148.6627, cost_aware 153.0796, diversity_selection 137.2340, dynamic_selection 148.0312, equal_weights 141.2514, exhaustive_selection 115.2463, forward_selection 115.1587, learned_weights 137.8308, stacking 139.0303, threshold 118.9962, top_k 119.4632 | 25317376 | – |
| 9 | – | – | 0.2942 | 218.1642 | – | 2203648 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
