# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24017 | 0.54385 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24346 | 0.54564 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24769 | 0.54722 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38528 | 0.58752 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32958 | 0.57289 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23716 | 0.54052 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23450 | 0.53968 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.39120 | 0.59072 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33588 | 0.57296 |
| 5 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23947 | 0.54318 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23730 | 0.54415 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24168 | 0.54573 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38661 | 0.58921 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34508 | 0.57835 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23488 | 0.53954 |
| 9 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.07227 | -0.02611 |
| 3 | backward_elimination | 1 | paired | +0.03327 | +0.01104 |
| 3 | best_party | 1 | paired | +0.03327 | +0.01104 |
| 3 | cost_aware | 1 | paired | +0.03327 | +0.01104 |
| 3 | diversity_selection | 1 | paired | +0.03327 | +0.01104 |
| 3 | dynamic_selection | 1 | paired | -0.05284 | -0.01621 |
| 3 | equal_weights | 1 | paired | -0.04861 | -0.01463 |
| 3 | exhaustive_selection | 1 | paired | +0.03327 | +0.01104 |
| 3 | forward_selection | 1 | paired | +0.03327 | +0.01104 |
| 3 | learned_weights | 1 | paired | +0.03327 | +0.01104 |
| 3 | stacking | 1 | paired | +0.08898 | +0.02567 |
| 3 | threshold | 1 | paired | +0.03327 | +0.01104 |
| 3 | top_k | 1 | paired | +0.03327 | +0.01104 |
| 4 | backward_elimination | 9 | paired | +0.02948 | +0.00842 |
| 4 | best_party | 9 | paired | +0.02948 | +0.00842 |
| 4 | cost_aware | 9 | paired | +0.02948 | +0.00842 |
| 4 | diversity_selection | 9 | paired | +0.02948 | +0.00842 |
| 4 | dynamic_selection | 9 | paired | -0.06925 | -0.02403 |
| 4 | equal_weights | 9 | paired | -0.07190 | -0.02486 |
| 4 | exhaustive_selection | 9 | paired | +0.02948 | +0.00842 |
| 4 | forward_selection | 9 | paired | +0.02948 | +0.00842 |
| 4 | learned_weights | 9 | paired | +0.02948 | +0.00842 |
| 4 | stacking | 9 | paired | +0.08479 | +0.02618 |
| 4 | threshold | 9 | paired | +0.02948 | +0.00842 |
| 4 | top_k | 9 | paired | +0.02948 | +0.00842 |
| 5 | – | 1 | paired | -0.05684 | -0.01867 |
| 6 | backward_elimination | 7 | paired | +0.03264 | +0.00839 |
| 6 | best_party | 7 | paired | +0.03264 | +0.00839 |
| 6 | cost_aware | 7 | paired | +0.03264 | +0.00839 |
| 6 | diversity_selection | 7 | paired | +0.03264 | +0.00839 |
| 6 | dynamic_selection | 7 | paired | -0.07514 | -0.02581 |
| 6 | equal_weights | 7 | paired | -0.07076 | -0.02423 |
| 6 | exhaustive_selection | 7 | paired | +0.03264 | +0.00839 |
| 6 | forward_selection | 7 | paired | +0.03264 | +0.00839 |
| 6 | learned_weights | 7 | paired | +0.03264 | +0.00839 |
| 6 | stacking | 7 | paired | +0.07417 | +0.01925 |
| 6 | threshold | 7 | paired | +0.03264 | +0.00839 |
| 6 | top_k | 7 | paired | +0.03264 | +0.00839 |
| 8 | – | 9 | paired | -0.07152 | -0.02500 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06688 | -0.02326 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08265 | +0.02370 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06574 | -0.02202 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06376 | -0.02124 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03180 | +0.00928 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.4657 | 0.4383 | – | – | – |
| 2 | – | – | 0.0334 | 0.2286 | – | – | – |
| 3 | – | – | 10.4517 | – | backward_elimination 0.2418, best_party 0.2113, cost_aware 0.2140, diversity_selection 0.2104, dynamic_selection 0.7833, equal_weights 0.7329, exhaustive_selection 0.2289, forward_selection 0.2207, learned_weights 0.7321, stacking 0.7531, threshold 0.2328, top_k 0.2283 | – | – |
| 4 | – | – | 11.1430 | – | backward_elimination 0.2851, best_party 0.2845, cost_aware 0.2771, diversity_selection 0.2746, dynamic_selection 0.7189, equal_weights 0.7240, exhaustive_selection 0.2684, forward_selection 0.2754, learned_weights 0.7434, stacking 0.7496, threshold 0.2853, top_k 0.2636 | – | – |
| 5 | – | – | 0.0396 | 0.2884 | – | – | – |
| 6 | – | – | 10.4251 | – | backward_elimination 0.3002, best_party 0.2961, cost_aware 0.2897, diversity_selection 0.2941, dynamic_selection 0.6822, equal_weights 0.6664, exhaustive_selection 0.2672, forward_selection 0.2657, learned_weights 0.6379, stacking 0.6457, threshold 0.2714, top_k 0.2735 | – | – |
| 7 | – | – | 7.9538 | 0.4148 | – | – | – |
| 8 | – | – | 0.0294 | 0.2140 | – | – | – |
| 9 | – | – | 8.8441 | 0.5210 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
