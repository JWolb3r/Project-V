# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23639 | 0.54395 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23749 | 0.54415 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27159 | 0.55269 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38148 | 0.58531 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 1 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32687 | 0.56202 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 3 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27010 | 0.54366 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27766 | 0.54781 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23566 | 0.54288 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23738 | 0.54333 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28671 | 0.55894 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38603 | 0.58441 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34646 | 0.57224 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28756 | 0.55362 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23518 | 0.53998 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23645 | 0.54032 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28079 | 0.55329 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39045 | 0.58505 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33172 | 0.56474 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.01443 | -0.00795 |
| 1 | best_party | 6 | paired | +0.01443 | -0.00795 |
| 1 | cost_aware | 6 | paired | +0.01443 | -0.00795 |
| 1 | diversity_selection | 6 | paired | +0.01443 | -0.00795 |
| 1 | dynamic_selection | 6 | paired | -0.07605 | -0.02601 |
| 1 | equal_weights | 6 | paired | -0.07495 | -0.02581 |
| 1 | exhaustive_selection | 6 | paired | +0.01443 | -0.00795 |
| 1 | forward_selection | 6 | paired | +0.01443 | -0.00795 |
| 1 | learned_weights | 6 | paired | -0.04085 | -0.01727 |
| 1 | stacking | 6 | paired | +0.06904 | +0.01535 |
| 1 | threshold | 6 | paired | +0.01443 | -0.00795 |
| 1 | top_k | 6 | paired | +0.01443 | -0.00795 |
| 3 | – | 6 | paired | -0.04234 | -0.02631 |
| 4 | – | 9 | paired | -0.02874 | -0.01674 |
| 5 | backward_elimination | 2 | paired | +0.05016 | +0.01039 |
| 5 | best_party | 2 | paired | +0.05016 | +0.01039 |
| 5 | cost_aware | 2 | paired | +0.05016 | +0.01039 |
| 5 | diversity_selection | 2 | paired | +0.05016 | +0.01039 |
| 5 | dynamic_selection | 2 | paired | -0.06064 | -0.01897 |
| 5 | equal_weights | 2 | paired | -0.05892 | -0.01852 |
| 5 | exhaustive_selection | 2 | paired | +0.05016 | +0.01039 |
| 5 | forward_selection | 2 | paired | +0.05016 | +0.01039 |
| 5 | learned_weights | 2 | paired | -0.00960 | -0.00291 |
| 5 | stacking | 2 | paired | +0.08972 | +0.02256 |
| 5 | threshold | 2 | paired | +0.05016 | +0.01039 |
| 5 | top_k | 2 | paired | +0.05016 | +0.01039 |
| 7 | – | 2 | paired | -0.00875 | -0.00823 |
| 8 | backward_elimination | 9 | paired | +0.02532 | +0.00020 |
| 8 | best_party | 9 | paired | +0.02532 | +0.00020 |
| 8 | cost_aware | 9 | paired | +0.02532 | +0.00020 |
| 8 | diversity_selection | 9 | paired | +0.02532 | +0.00020 |
| 8 | dynamic_selection | 9 | paired | -0.07122 | -0.02456 |
| 8 | equal_weights | 9 | paired | -0.06995 | -0.02422 |
| 8 | exhaustive_selection | 9 | paired | +0.02532 | +0.00020 |
| 8 | forward_selection | 9 | paired | +0.02532 | +0.00020 |
| 8 | learned_weights | 9 | paired | -0.02561 | -0.01125 |
| 8 | stacking | 9 | paired | +0.08405 | +0.02050 |
| 8 | threshold | 9 | paired | +0.02532 | +0.00020 |
| 8 | top_k | 9 | paired | +0.02532 | +0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02535 | -0.01048 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06794 | -0.02285 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02661 | -0.01709 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08094 | +0.01947 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06930 | -0.02318 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02997 | +0.00088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.8391 | – | backward_elimination 0.1611, best_party 0.1479, cost_aware 0.1503, diversity_selection 0.1520, dynamic_selection 0.7778, equal_weights 0.7215, exhaustive_selection 0.1437, forward_selection 0.1424, learned_weights 0.6731, stacking 0.6622, threshold 0.1396, top_k 0.1395 | – | – |
| 2 | – | – | 7.3891 | 0.3791 | – | – | – |
| 3 | – | – | 0.0473 | 0.2614 | – | – | – |
| 4 | – | – | 0.0419 | 0.2167 | – | – | – |
| 5 | – | – | 14.1083 | – | backward_elimination 0.1616, best_party 0.1566, cost_aware 0.1584, diversity_selection 0.1578, dynamic_selection 0.6935, equal_weights 0.7256, exhaustive_selection 0.1720, forward_selection 0.1673, learned_weights 0.7170, stacking 0.7420, threshold 0.1652, top_k 0.1648 | – | – |
| 6 | – | – | 7.4116 | 0.4080 | – | – | – |
| 7 | – | – | 0.0291 | 0.1562 | – | – | – |
| 8 | – | – | 12.6967 | – | backward_elimination 0.1391, best_party 0.1379, cost_aware 0.1359, diversity_selection 0.1393, dynamic_selection 0.7537, equal_weights 0.7399, exhaustive_selection 0.1398, forward_selection 0.1390, learned_weights 0.7694, stacking 0.7723, threshold 0.1515, top_k 0.1460 | – | – |
| 9 | – | – | 7.4277 | 0.3888 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
