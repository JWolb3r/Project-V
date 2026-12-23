# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88306 | 0.89318 |
| 2 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88718 | 0.89707 |
| 3 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88718 | 0.89707 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88718 | 0.89707 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89499 | 0.90421 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88874 | 0.89776 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89499 | 0.90421 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 4 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87713 | 0.88556 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85206 | 0.86107 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85206 | 0.86107 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90156 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88410 | 0.89327 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89221 | 0.90156 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 5 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86899 | 0.87749 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85206 | 0.86107 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85281 | 0.86181 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85281 | 0.86181 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89240 | 0.90172 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87762 | 0.88642 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89240 | 0.90172 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |
| 9 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87066 | 0.87916 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.01797 | +0.01897 |
| 2 | – | 6 | paired | +0.02152 | +0.02230 |
| 4 | backward_elimination | 6 | paired | +0.01147 | +0.01078 |
| 4 | best_party | 6 | paired | +0.02152 | +0.02230 |
| 4 | cost_aware | 6 | paired | +0.02152 | +0.02230 |
| 4 | diversity_selection | 6 | paired | +0.01147 | +0.01078 |
| 4 | dynamic_selection | 6 | paired | +0.02933 | +0.02943 |
| 4 | equal_weights | 6 | paired | +0.01147 | +0.01078 |
| 4 | exhaustive_selection | 6 | paired | +0.01147 | +0.01078 |
| 4 | forward_selection | 6 | paired | +0.01147 | +0.01078 |
| 4 | learned_weights | 6 | paired | +0.02308 | +0.02299 |
| 4 | stacking | 6 | paired | +0.02933 | +0.02943 |
| 4 | threshold | 6 | paired | +0.01147 | +0.01078 |
| 4 | top_k | 6 | paired | +0.01147 | +0.01078 |
| 5 | backward_elimination | 8 | paired | +0.00310 | +0.00250 |
| 5 | best_party | 8 | paired | -0.01383 | -0.01392 |
| 5 | cost_aware | 8 | paired | -0.01383 | -0.01392 |
| 5 | diversity_selection | 8 | paired | +0.00310 | +0.00250 |
| 5 | dynamic_selection | 8 | paired | +0.02632 | +0.02657 |
| 5 | equal_weights | 8 | paired | +0.00310 | +0.00250 |
| 5 | exhaustive_selection | 8 | paired | +0.00310 | +0.00250 |
| 5 | forward_selection | 8 | paired | +0.00310 | +0.00250 |
| 5 | learned_weights | 8 | paired | +0.01820 | +0.01828 |
| 5 | stacking | 8 | paired | +0.02632 | +0.02657 |
| 5 | threshold | 8 | paired | +0.00310 | +0.00250 |
| 5 | top_k | 8 | paired | +0.00310 | +0.00250 |
| 7 | – | 8 | paired | -0.01383 | -0.01392 |
| 9 | backward_elimination | 3 | paired | +0.00556 | +0.00495 |
| 9 | best_party | 3 | paired | -0.01229 | -0.01240 |
| 9 | cost_aware | 3 | paired | -0.01229 | -0.01240 |
| 9 | diversity_selection | 3 | paired | +0.00556 | +0.00495 |
| 9 | dynamic_selection | 3 | paired | +0.02730 | +0.02751 |
| 9 | equal_weights | 3 | paired | +0.00556 | +0.00495 |
| 9 | exhaustive_selection | 3 | paired | +0.00556 | +0.00495 |
| 9 | forward_selection | 3 | paired | +0.00556 | +0.00495 |
| 9 | learned_weights | 3 | paired | +0.01252 | +0.01221 |
| 9 | stacking | 3 | paired | +0.02730 | +0.02751 |
| 9 | threshold | 3 | paired | +0.00556 | +0.00495 |
| 9 | top_k | 3 | paired | +0.00556 | +0.00495 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00855 | +0.00912 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00153 | -0.00134 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01794 | +0.01783 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02765 | +0.02784 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02765 | +0.02784 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00153 | -0.00134 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00671 | +0.00608 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0710 | 48.9460 | – | 3747840 | – |
| 2 | – | – | 0.0906 | 46.1511 | – | 3563520 | – |
| 3 | – | – | 0.5943 | 209.7563 | – | – | – |
| 4 | – | – | 1.0162 | – | backward_elimination 250.5869, best_party 57.3992, cost_aware 50.5787, diversity_selection 241.6639, dynamic_selection 244.9769, equal_weights 230.5190, exhaustive_selection 232.6885, forward_selection 245.0745, learned_weights 246.8914, stacking 241.6514, threshold 252.0044, top_k 243.2037 | 26071040 | – |
| 5 | – | – | 1.0171 | – | backward_elimination 241.3590, best_party 177.0499, cost_aware 167.8144, diversity_selection 232.6115, dynamic_selection 235.7536, equal_weights 226.6512, exhaustive_selection 230.0367, forward_selection 249.6737, learned_weights 243.8548, stacking 242.3658, threshold 236.0794, top_k 241.1474 | 25018368 | – |
| 6 | – | – | 0.5398 | 206.8552 | – | – | – |
| 7 | – | – | 0.2989 | 189.0858 | – | 3133440 | – |
| 8 | – | – | 0.4944 | 204.4769 | – | – | – |
| 9 | – | – | 0.9888 | – | backward_elimination 242.0800, best_party 182.9854, cost_aware 175.7731, diversity_selection 241.7929, dynamic_selection 239.5338, equal_weights 233.3042, exhaustive_selection 229.5492, forward_selection 244.8662, learned_weights 231.7526, stacking 240.2476, threshold 232.5045, top_k 228.3726 | 24764416 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
