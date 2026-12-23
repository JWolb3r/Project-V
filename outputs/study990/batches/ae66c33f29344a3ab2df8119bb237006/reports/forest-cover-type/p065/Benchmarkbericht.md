# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 3 | forest-cover-type | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55829 | 0.76539 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 5 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55829 | 0.76539 |
| 5 | forest-cover-type | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55829 | 0.76539 |
| 5 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61088 | 0.78015 |
| 5 | forest-cover-type | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55829 | 0.76539 |
| 5 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74085 | 0.79324 |
| 5 | forest-cover-type | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 5 | forest-cover-type | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56458 | 0.77593 |
| 6 | forest-cover-type | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51171 | 0.74020 |
| 7 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53426 | 0.68262 |
| 7 | forest-cover-type | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59746 | 0.77353 |
| 7 | forest-cover-type | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51456 | 0.74231 |
| 7 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73286 | 0.79025 |
| 7 | forest-cover-type | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 7 | forest-cover-type | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.55894 | 0.76643 |
| 8 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66215 | 0.78533 |
| 8 | forest-cover-type | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56816 | 0.77186 |
| 8 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74152 | 0.79440 |
| 8 | forest-cover-type | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 8 | forest-cover-type | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60471 | 0.77281 |
| 9 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.04850 | -0.00582 |
| 3 | – | 1 | paired | -0.09114 | -0.01694 |
| 5 | backward_elimination | 1 | paired | -0.08484 | -0.00640 |
| 5 | best_party | 1 | paired | -0.09114 | -0.01694 |
| 5 | cost_aware | 1 | paired | -0.09114 | -0.01694 |
| 5 | diversity_selection | 1 | paired | -0.08484 | -0.00640 |
| 5 | dynamic_selection | 1 | paired | -0.03855 | -0.00218 |
| 5 | equal_weights | 1 | paired | -0.08484 | -0.00640 |
| 5 | exhaustive_selection | 1 | paired | -0.08484 | -0.00640 |
| 5 | forward_selection | 1 | paired | -0.08484 | -0.00640 |
| 5 | learned_weights | 1 | paired | -0.09114 | -0.01694 |
| 5 | stacking | 1 | paired | +0.09142 | +0.01091 |
| 5 | threshold | 1 | paired | -0.08484 | -0.00640 |
| 5 | top_k | 1 | paired | -0.08484 | -0.00640 |
| 6 | – | 4 | paired | -0.13785 | -0.04465 |
| 7 | backward_elimination | 4 | paired | -0.09062 | -0.01842 |
| 7 | best_party | 4 | paired | -0.11530 | -0.10223 |
| 7 | cost_aware | 4 | paired | -0.09062 | -0.01842 |
| 7 | diversity_selection | 4 | paired | -0.09062 | -0.01842 |
| 7 | dynamic_selection | 4 | paired | -0.05210 | -0.01133 |
| 7 | equal_weights | 4 | paired | -0.09062 | -0.01842 |
| 7 | exhaustive_selection | 4 | paired | -0.09062 | -0.01842 |
| 7 | forward_selection | 4 | paired | -0.09062 | -0.01842 |
| 7 | learned_weights | 4 | paired | -0.13500 | -0.04254 |
| 7 | stacking | 4 | paired | +0.08331 | +0.00540 |
| 7 | threshold | 4 | paired | -0.09062 | -0.01842 |
| 7 | top_k | 4 | paired | -0.09062 | -0.01842 |
| 8 | backward_elimination | 9 | paired | -0.04850 | -0.00582 |
| 8 | best_party | 9 | paired | -0.04850 | -0.00582 |
| 8 | cost_aware | 9 | paired | -0.04850 | -0.00582 |
| 8 | diversity_selection | 9 | paired | -0.04850 | -0.00582 |
| 8 | dynamic_selection | 9 | paired | +0.00894 | +0.00670 |
| 8 | equal_weights | 9 | paired | -0.08505 | -0.00676 |
| 8 | exhaustive_selection | 9 | paired | -0.04850 | -0.00582 |
| 8 | forward_selection | 9 | paired | -0.04850 | -0.00582 |
| 8 | learned_weights | 9 | paired | -0.04850 | -0.00582 |
| 8 | stacking | 9 | paired | +0.08832 | +0.01577 |
| 8 | threshold | 9 | paired | -0.04850 | -0.00582 |
| 8 | top_k | 9 | paired | -0.04850 | -0.00582 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02724 | -0.00227 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08768 | +0.01069 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07675 | -0.01372 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08498 | -0.04166 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09249 | -0.02247 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08684 | -0.01053 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07465 | -0.01021 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09154 | -0.02176 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 57.5390 | 2.1303 | – | – | – |
| 2 | – | – | 0.5131 | 2.1895 | – | 18526208 | – |
| 3 | – | – | 0.4759 | 2.2531 | – | 13684736 | – |
| 4 | – | – | 57.9711 | 2.4974 | – | – | – |
| 5 | – | – | 88.7473 | – | backward_elimination 3.8660, best_party 1.7968, cost_aware 2.0698, diversity_selection 3.4059, dynamic_selection 4.0758, equal_weights 3.3275, exhaustive_selection 3.6996, forward_selection 3.4856, learned_weights 3.3612, stacking 3.6809, threshold 3.4847, top_k 3.6705 | 18509824 | – |
| 6 | – | – | 0.3894 | 2.1614 | – | 15802368 | – |
| 7 | – | – | 85.0619 | – | backward_elimination 3.2377, best_party 1.7316, cost_aware 3.6747, diversity_selection 3.3727, dynamic_selection 3.8309, equal_weights 3.6730, exhaustive_selection 4.2800, forward_selection 4.2016, learned_weights 3.5671, stacking 3.8728, threshold 3.5463, top_k 3.2544 | 26812416 | – |
| 8 | – | – | 98.1125 | – | backward_elimination 1.9902, best_party 1.8125, cost_aware 1.6698, diversity_selection 1.7095, dynamic_selection 3.2673, equal_weights 2.9778, exhaustive_selection 1.6568, forward_selection 1.8139, learned_weights 3.0243, stacking 3.0383, threshold 1.6488, top_k 1.7475 | 25518080 | – |
| 9 | – | – | 66.9311 | 2.4386 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
