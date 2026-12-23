# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81077 | 0.82218 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86714 | 0.87561 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87929 | 0.88859 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87790 | 0.88708 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87643 | 0.88576 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88089 | 0.89009 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87790 | 0.88708 |
| 3 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87330 | 0.88278 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87238 | 0.88067 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88417 | 0.89310 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88051 | 0.88951 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88653 | 0.89532 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88051 | 0.88951 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.89079 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87472 | 0.88324 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87636 | 0.88516 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87636 | 0.88516 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87472 | 0.88324 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88440 | 0.89309 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.88960 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87472 | 0.88324 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87472 | 0.88324 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88068 | 0.88937 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88913 | 0.89786 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88082 | 0.88960 |
| 5 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87472 | 0.88324 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82409 | 0.83512 |
| 8 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 9 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87636 | 0.88516 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.05512 | -0.05281 |
| 3 | backward_elimination | 2 | paired | +0.00820 | +0.00857 |
| 3 | best_party | 2 | paired | +0.00820 | +0.00857 |
| 3 | cost_aware | 2 | paired | +0.00820 | +0.00857 |
| 3 | diversity_selection | 2 | paired | +0.00204 | +0.00140 |
| 3 | dynamic_selection | 2 | paired | +0.01419 | +0.01438 |
| 3 | equal_weights | 2 | paired | +0.01280 | +0.01287 |
| 3 | exhaustive_selection | 2 | paired | +0.00820 | +0.00857 |
| 3 | forward_selection | 2 | paired | +0.00820 | +0.00857 |
| 3 | learned_weights | 2 | paired | +0.01133 | +0.01155 |
| 3 | stacking | 2 | paired | +0.01579 | +0.01588 |
| 3 | threshold | 2 | paired | +0.01280 | +0.01287 |
| 3 | top_k | 2 | paired | +0.00820 | +0.00857 |
| 4 | backward_elimination | 8 | paired | +0.01610 | +0.01580 |
| 4 | best_party | 8 | paired | +0.01610 | +0.01580 |
| 4 | cost_aware | 8 | paired | +0.01610 | +0.01580 |
| 4 | diversity_selection | 8 | paired | +0.00649 | +0.00568 |
| 4 | dynamic_selection | 8 | paired | +0.01828 | +0.01811 |
| 4 | equal_weights | 8 | paired | +0.01462 | +0.01453 |
| 4 | exhaustive_selection | 8 | paired | +0.01610 | +0.01580 |
| 4 | forward_selection | 8 | paired | +0.01610 | +0.01580 |
| 4 | learned_weights | 8 | paired | +0.01610 | +0.01580 |
| 4 | stacking | 8 | paired | +0.02064 | +0.02033 |
| 4 | threshold | 8 | paired | +0.01462 | +0.01453 |
| 4 | top_k | 8 | paired | +0.01610 | +0.01580 |
| 5 | backward_elimination | 6 | paired | +0.00906 | +0.00846 |
| 5 | best_party | 6 | paired | +0.01070 | +0.01039 |
| 5 | cost_aware | 6 | paired | +0.01070 | +0.01039 |
| 5 | diversity_selection | 6 | paired | +0.00906 | +0.00846 |
| 5 | dynamic_selection | 6 | paired | +0.01875 | +0.01831 |
| 5 | equal_weights | 6 | paired | +0.01516 | +0.01482 |
| 5 | exhaustive_selection | 6 | paired | +0.00906 | +0.00846 |
| 5 | forward_selection | 6 | paired | +0.00906 | +0.00846 |
| 5 | learned_weights | 6 | paired | +0.01503 | +0.01459 |
| 5 | stacking | 6 | paired | +0.02347 | +0.02309 |
| 5 | threshold | 6 | paired | +0.01516 | +0.01482 |
| 5 | top_k | 6 | paired | +0.00906 | +0.00846 |
| 7 | – | 2 | paired | -0.04101 | -0.03909 |
| 9 | – | 6 | paired | +0.01070 | +0.01039 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01112 | +0.01094 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01997 | +0.01977 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01167 | +0.01159 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01419 | +0.01407 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01707 | +0.01693 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01112 | +0.01094 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01415 | +0.01398 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01112 | +0.01094 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02848 | -0.02717 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01112 | +0.01094 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00586 | +0.00518 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01419 | +0.01407 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01167 | +0.01159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0831 | 49.4119 | – | 2969600 | – |
| 2 | – | – | 0.6421 | 211.4058 | – | – | – |
| 3 | – | – | 1.2045 | – | backward_elimination 153.9346, best_party 168.0248, cost_aware 164.4731, diversity_selection 240.3296, dynamic_selection 275.2322, equal_weights 268.4900, exhaustive_selection 167.9309, forward_selection 170.6051, learned_weights 277.5302, stacking 297.1948, threshold 285.9304, top_k 173.2451 | 24928256 | – |
| 4 | – | – | 1.4174 | – | backward_elimination 164.9838, best_party 185.7339, cost_aware 156.0618, diversity_selection 199.1778, dynamic_selection 255.5201, equal_weights 278.5397, exhaustive_selection 172.5241, forward_selection 178.5307, learned_weights 280.3520, stacking 281.9257, threshold 300.5187, top_k 171.7807 | 25112576 | – |
| 5 | – | – | 1.0161 | – | backward_elimination 219.4552, best_party 163.3977, cost_aware 166.5885, diversity_selection 218.1867, dynamic_selection 287.1953, equal_weights 286.2776, exhaustive_selection 220.6464, forward_selection 216.9932, learned_weights 282.5975, stacking 285.0614, threshold 299.4135, top_k 232.9186 | 25989120 | – |
| 6 | – | – | 0.6135 | 211.9593 | – | – | – |
| 7 | – | – | 0.1454 | 59.0068 | – | 3166208 | – |
| 8 | – | – | 0.6278 | 207.6589 | – | – | – |
| 9 | – | – | 0.3929 | 171.1486 | – | 2981888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
