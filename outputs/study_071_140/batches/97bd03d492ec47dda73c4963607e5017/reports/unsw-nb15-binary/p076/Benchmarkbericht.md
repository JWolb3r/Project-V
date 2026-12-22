# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 3 | unsw-nb15-binary | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89863 | 0.90730 |
| 4 | unsw-nb15-binary | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86472 | 0.87543 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90163 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89369 | 0.90205 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89369 | 0.90205 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90163 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89463 | 0.90379 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89191 | 0.90060 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90163 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90163 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89561 | 0.90380 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89974 | 0.90803 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89191 | 0.90060 |
| 5 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89346 | 0.90163 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89532 | 0.90366 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89863 | 0.90730 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89863 | 0.90730 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89532 | 0.90366 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89304 | 0.90148 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89012 | 0.89857 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89532 | 0.90366 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89532 | 0.90366 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89639 | 0.90477 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90071 | 0.90914 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89012 | 0.89857 |
| 6 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89532 | 0.90366 |
| 7 | unsw-nb15-binary | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87873 | 0.88955 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89451 | 0.90370 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89279 | 0.90201 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89737 | 0.90570 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89279 | 0.90201 |
| 8 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89199 | 0.90039 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | +0.00556 | +0.00603 |
| 4 | – | 1 | paired | -0.02747 | -0.02491 |
| 5 | backward_elimination | 1 | paired | +0.00127 | +0.00129 |
| 5 | best_party | 1 | paired | +0.00150 | +0.00171 |
| 5 | cost_aware | 1 | paired | +0.00150 | +0.00171 |
| 5 | diversity_selection | 1 | paired | +0.00127 | +0.00129 |
| 5 | dynamic_selection | 1 | paired | +0.00244 | +0.00346 |
| 5 | equal_weights | 1 | paired | -0.00028 | +0.00026 |
| 5 | exhaustive_selection | 1 | paired | +0.00127 | +0.00129 |
| 5 | forward_selection | 1 | paired | +0.00127 | +0.00129 |
| 5 | learned_weights | 1 | paired | +0.00341 | +0.00347 |
| 5 | stacking | 1 | paired | +0.00755 | +0.00769 |
| 5 | threshold | 1 | paired | -0.00028 | +0.00026 |
| 5 | top_k | 1 | paired | +0.00127 | +0.00129 |
| 6 | backward_elimination | 2 | paired | +0.00224 | +0.00240 |
| 6 | best_party | 2 | paired | +0.00556 | +0.00603 |
| 6 | cost_aware | 2 | paired | +0.00556 | +0.00603 |
| 6 | diversity_selection | 2 | paired | +0.00224 | +0.00240 |
| 6 | dynamic_selection | 2 | paired | -0.00004 | +0.00022 |
| 6 | equal_weights | 2 | paired | -0.00296 | -0.00270 |
| 6 | exhaustive_selection | 2 | paired | +0.00224 | +0.00240 |
| 6 | forward_selection | 2 | paired | +0.00224 | +0.00240 |
| 6 | learned_weights | 2 | paired | +0.00331 | +0.00351 |
| 6 | stacking | 2 | paired | +0.00763 | +0.00787 |
| 6 | threshold | 2 | paired | -0.00296 | -0.00270 |
| 6 | top_k | 2 | paired | +0.00224 | +0.00240 |
| 7 | – | 9 | paired | -0.01423 | -0.01161 |
| 8 | backward_elimination | 9 | paired | -0.00097 | -0.00076 |
| 8 | best_party | 9 | paired | -0.00097 | -0.00076 |
| 8 | cost_aware | 9 | paired | -0.00097 | -0.00076 |
| 8 | diversity_selection | 9 | paired | -0.00097 | -0.00076 |
| 8 | dynamic_selection | 9 | paired | +0.00155 | +0.00255 |
| 8 | equal_weights | 9 | paired | -0.00017 | +0.00086 |
| 8 | exhaustive_selection | 9 | paired | -0.00097 | -0.00076 |
| 8 | forward_selection | 9 | paired | -0.00097 | -0.00076 |
| 8 | learned_weights | 9 | paired | -0.00097 | -0.00076 |
| 8 | stacking | 9 | paired | +0.00442 | +0.00455 |
| 8 | threshold | 9 | paired | -0.00017 | +0.00086 |
| 8 | top_k | 9 | paired | -0.00097 | -0.00076 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00114 | -0.00052 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00085 | +0.00098 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00132 | +0.00207 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00192 | +0.00207 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01205 | -0.01016 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00203 | +0.00233 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00085 | +0.00098 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00114 | -0.00052 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00085 | +0.00098 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00653 | +0.00671 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00085 | +0.00098 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00085 | +0.00098 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00203 | +0.00233 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4800 | 1.1437 | – | – | – |
| 2 | – | – | 3.8513 | 0.8299 | – | – | – |
| 3 | – | – | 0.0192 | 0.7337 | – | – | – |
| 4 | – | – | 0.0229 | 0.6877 | – | – | – |
| 5 | – | – | 12.0946 | – | backward_elimination 1.1628, best_party 0.7722, cost_aware 0.6551, diversity_selection 1.1701, dynamic_selection 1.9143, equal_weights 1.8981, exhaustive_selection 1.1694, forward_selection 1.5310, learned_weights 2.1388, stacking 2.1076, threshold 2.0944, top_k 1.2551 | – | – |
| 6 | – | – | 7.7104 | – | backward_elimination 1.3347, best_party 0.6815, cost_aware 0.7557, diversity_selection 1.2760, dynamic_selection 1.9701, equal_weights 1.8036, exhaustive_selection 1.1949, forward_selection 1.1989, learned_weights 1.8356, stacking 1.8242, threshold 1.8860, top_k 1.2057 | – | – |
| 7 | – | – | 0.0292 | 0.7533 | – | – | – |
| 8 | – | – | 7.7587 | – | backward_elimination 0.6825, best_party 0.6794, cost_aware 0.6594, diversity_selection 0.6670, dynamic_selection 2.0143, equal_weights 1.8982, exhaustive_selection 0.6560, forward_selection 0.6330, learned_weights 1.8862, stacking 1.8938, threshold 1.8877, top_k 0.6861 | – | – |
| 9 | – | – | 3.3260 | 0.8060 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
