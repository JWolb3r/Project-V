# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51171 | 0.74020 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53426 | 0.68262 |
| 4 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59746 | 0.77353 |
| 4 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51456 | 0.74231 |
| 4 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73286 | 0.79025 |
| 4 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 4 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55894 | 0.76643 |
| 5 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 6 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55829 | 0.76539 |
| 6 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55829 | 0.76539 |
| 6 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61088 | 0.78015 |
| 6 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55829 | 0.76539 |
| 6 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74085 | 0.79324 |
| 6 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56458 | 0.77593 |
| 7 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66215 | 0.78533 |
| 7 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.56816 | 0.77186 |
| 7 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74152 | 0.79440 |
| 7 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 7 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |
| 9 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55829 | 0.76539 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.13785 | -0.04465 |
| 4 | backward_elimination | 3 | paired | -0.09062 | -0.01842 |
| 4 | best_party | 3 | paired | -0.11530 | -0.10223 |
| 4 | cost_aware | 3 | paired | -0.09062 | -0.01842 |
| 4 | diversity_selection | 3 | paired | -0.09062 | -0.01842 |
| 4 | dynamic_selection | 3 | paired | -0.05210 | -0.01133 |
| 4 | equal_weights | 3 | paired | -0.09062 | -0.01842 |
| 4 | exhaustive_selection | 3 | paired | -0.09062 | -0.01842 |
| 4 | forward_selection | 3 | paired | -0.09062 | -0.01842 |
| 4 | learned_weights | 3 | paired | -0.13500 | -0.04254 |
| 4 | stacking | 3 | paired | +0.08331 | +0.00540 |
| 4 | threshold | 3 | paired | -0.09062 | -0.01842 |
| 4 | top_k | 3 | paired | -0.09062 | -0.01842 |
| 5 | – | 8 | paired | -0.04850 | -0.00582 |
| 6 | backward_elimination | 1 | paired | -0.08484 | -0.00640 |
| 6 | best_party | 1 | paired | -0.09114 | -0.01694 |
| 6 | cost_aware | 1 | paired | -0.09114 | -0.01694 |
| 6 | diversity_selection | 1 | paired | -0.08484 | -0.00640 |
| 6 | dynamic_selection | 1 | paired | -0.03855 | -0.00218 |
| 6 | equal_weights | 1 | paired | -0.08484 | -0.00640 |
| 6 | exhaustive_selection | 1 | paired | -0.08484 | -0.00640 |
| 6 | forward_selection | 1 | paired | -0.08484 | -0.00640 |
| 6 | learned_weights | 1 | paired | -0.09114 | -0.01694 |
| 6 | stacking | 1 | paired | +0.09142 | +0.01091 |
| 6 | threshold | 1 | paired | -0.08484 | -0.00640 |
| 6 | top_k | 1 | paired | -0.08484 | -0.00640 |
| 7 | backward_elimination | 8 | paired | -0.04850 | -0.00582 |
| 7 | best_party | 8 | paired | -0.04850 | -0.00582 |
| 7 | cost_aware | 8 | paired | -0.04850 | -0.00582 |
| 7 | diversity_selection | 8 | paired | -0.04850 | -0.00582 |
| 7 | dynamic_selection | 8 | paired | +0.00894 | +0.00670 |
| 7 | equal_weights | 8 | paired | -0.08505 | -0.00676 |
| 7 | exhaustive_selection | 8 | paired | -0.04850 | -0.00582 |
| 7 | forward_selection | 8 | paired | -0.04850 | -0.00582 |
| 7 | learned_weights | 8 | paired | -0.04850 | -0.00582 |
| 7 | stacking | 8 | paired | +0.08832 | +0.01577 |
| 7 | threshold | 8 | paired | -0.04850 | -0.00582 |
| 7 | top_k | 8 | paired | -0.04850 | -0.00582 |
| 9 | – | 1 | paired | -0.09114 | -0.01694 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02724 | -0.00227 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09154 | -0.02176 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08768 | +0.01069 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07675 | -0.01372 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08498 | -0.04166 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08684 | -0.01053 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09249 | -0.02247 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 55.8398 | 2.4618 | – | – | – |
| 2 | – | – | 0.3899 | 2.3346 | – | 12238848 | – |
| 3 | – | – | 58.5732 | 2.5481 | – | – | – |
| 4 | – | – | 83.2989 | – | backward_elimination 3.3656, best_party 1.7126, cost_aware 3.7239, diversity_selection 3.1580, dynamic_selection 3.9245, equal_weights 3.7549, exhaustive_selection 3.3540, forward_selection 3.6400, learned_weights 3.8238, stacking 3.5956, threshold 4.2610, top_k 3.5453 | 19529728 | – |
| 5 | – | – | 0.4106 | 2.4193 | – | 18501632 | – |
| 6 | – | – | 87.6098 | – | backward_elimination 3.9245, best_party 2.2428, cost_aware 2.0971, diversity_selection 3.7426, dynamic_selection 4.0444, equal_weights 3.6932, exhaustive_selection 3.8326, forward_selection 3.6988, learned_weights 3.4530, stacking 3.3010, threshold 3.3707, top_k 3.3517 | 21364736 | – |
| 7 | – | – | 98.3633 | – | backward_elimination 1.7363, best_party 1.6110, cost_aware 1.9202, diversity_selection 1.6836, dynamic_selection 3.1991, equal_weights 3.4051, exhaustive_selection 1.6931, forward_selection 1.7646, learned_weights 2.9671, stacking 3.0278, threshold 1.5401, top_k 1.5131 | 24977408 | – |
| 8 | – | – | 66.2637 | 2.8118 | – | – | – |
| 9 | – | – | 0.4572 | 2.1989 | – | 11210752 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
