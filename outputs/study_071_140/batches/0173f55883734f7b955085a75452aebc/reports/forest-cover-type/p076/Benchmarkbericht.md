# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 1 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.74393 |
| 1 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.74393 |
| 1 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 1 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51406 | 0.76924 |
| 1 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.44988 | 0.74916 |
| 1 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 1 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 1 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48581 | 0.74393 |
| 1 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71230 | 0.78681 |
| 1 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 1 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50110 | 0.76088 |
| 2 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53518 | 0.76780 |
| 2 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55986 | 0.77106 |
| 2 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46164 | 0.74469 |
| 2 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72540 | 0.78895 |
| 2 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 2 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53429 | 0.75798 |
| 3 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32774 | 0.58608 |
| 4 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37754 | 0.59958 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 8 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.44886 | 0.60423 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54649 | 0.76425 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46666 | 0.74104 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70842 | 0.78089 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49812 | 0.74840 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51133 | 0.74049 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.14938 | -0.02157 |
| 1 | best_party | 6 | paired | -0.16467 | -0.03852 |
| 1 | cost_aware | 6 | paired | -0.16467 | -0.03852 |
| 1 | diversity_selection | 6 | paired | -0.14938 | -0.02157 |
| 1 | dynamic_selection | 6 | paired | -0.13642 | -0.01321 |
| 1 | equal_weights | 6 | paired | -0.20061 | -0.03329 |
| 1 | exhaustive_selection | 6 | paired | -0.14938 | -0.02157 |
| 1 | forward_selection | 6 | paired | -0.14938 | -0.02157 |
| 1 | learned_weights | 6 | paired | -0.16467 | -0.03852 |
| 1 | stacking | 6 | paired | +0.06182 | +0.00436 |
| 1 | threshold | 6 | paired | -0.14938 | -0.02157 |
| 1 | top_k | 6 | paired | -0.14938 | -0.02157 |
| 2 | backward_elimination | 7 | paired | -0.11833 | -0.02049 |
| 2 | best_party | 7 | paired | -0.11833 | -0.02049 |
| 2 | cost_aware | 7 | paired | -0.11833 | -0.02049 |
| 2 | diversity_selection | 7 | paired | -0.11744 | -0.01066 |
| 2 | dynamic_selection | 7 | paired | -0.09276 | -0.00741 |
| 2 | equal_weights | 7 | paired | -0.19098 | -0.03378 |
| 2 | exhaustive_selection | 7 | paired | -0.11833 | -0.02049 |
| 2 | forward_selection | 7 | paired | -0.11833 | -0.02049 |
| 2 | learned_weights | 7 | paired | -0.11833 | -0.02049 |
| 2 | stacking | 7 | paired | +0.07278 | +0.01048 |
| 2 | threshold | 7 | paired | -0.11833 | -0.02049 |
| 2 | top_k | 7 | paired | -0.11833 | -0.02049 |
| 3 | – | 6 | paired | -0.32275 | -0.19637 |
| 4 | – | 5 | paired | -0.27280 | -0.18556 |
| 8 | – | 7 | paired | -0.20376 | -0.17424 |
| 9 | backward_elimination | 5 | paired | -0.13901 | -0.04465 |
| 9 | best_party | 5 | paired | -0.13901 | -0.04465 |
| 9 | cost_aware | 5 | paired | -0.13901 | -0.04465 |
| 9 | diversity_selection | 5 | paired | -0.13901 | -0.04465 |
| 9 | dynamic_selection | 5 | paired | -0.10385 | -0.02089 |
| 9 | equal_weights | 5 | paired | -0.18368 | -0.04410 |
| 9 | exhaustive_selection | 5 | paired | -0.13901 | -0.04465 |
| 9 | forward_selection | 5 | paired | -0.13901 | -0.04465 |
| 9 | learned_weights | 5 | paired | -0.13901 | -0.04465 |
| 9 | stacking | 5 | paired | +0.05808 | -0.00425 |
| 9 | threshold | 5 | paired | -0.15222 | -0.03675 |
| 9 | top_k | 5 | paired | -0.13901 | -0.04465 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19175 | -0.03706 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26643 | -0.18539 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11101 | -0.01384 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13557 | -0.02890 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13557 | -0.02890 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13557 | -0.02890 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14067 | -0.03455 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14067 | -0.03455 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13528 | -0.02563 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06423 | +0.00353 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13557 | -0.02890 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13998 | -0.02627 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14067 | -0.03455 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 61.2479 | – | backward_elimination 2.0132, best_party 1.0578, cost_aware 1.0156, diversity_selection 1.8474, dynamic_selection 2.5974, equal_weights 3.3058, exhaustive_selection 1.7244, forward_selection 1.7531, learned_weights 2.4997, stacking 2.5061, threshold 1.7261, top_k 1.7157 | – | – |
| 2 | – | – | 54.8646 | – | backward_elimination 0.9297, best_party 1.0683, cost_aware 1.0034, diversity_selection 1.7828, dynamic_selection 2.6180, equal_weights 2.5068, exhaustive_selection 0.9763, forward_selection 0.9907, learned_weights 2.6692, stacking 2.5420, threshold 1.0760, top_k 0.9892 | – | – |
| 3 | – | – | 0.1404 | 0.8680 | – | – | – |
| 4 | – | – | 0.1628 | 1.0324 | – | – | – |
| 5 | – | – | 29.2572 | 1.0356 | – | – | – |
| 6 | – | – | 33.8294 | 1.1646 | – | – | – |
| 7 | – | – | 28.4438 | 1.0087 | – | – | – |
| 8 | – | – | 0.1334 | 0.8673 | – | – | – |
| 9 | – | – | 59.1054 | – | backward_elimination 1.0093, best_party 0.9899, cost_aware 0.9890, diversity_selection 0.9697, dynamic_selection 2.4360, equal_weights 2.4348, exhaustive_selection 0.9676, forward_selection 0.9625, learned_weights 2.5282, stacking 2.4811, threshold 1.7725, top_k 1.0017 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
