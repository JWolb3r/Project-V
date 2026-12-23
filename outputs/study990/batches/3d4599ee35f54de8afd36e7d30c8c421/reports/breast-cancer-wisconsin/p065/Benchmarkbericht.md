# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 1 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94399 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 6 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 1 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 1 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 1 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 1 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 1 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 1 | top_k | 6 | paired | +0.00000 | +0.00000 |
| 2 | – | 7 | paired | -0.01960 | -0.01754 |
| 3 | backward_elimination | 5 | paired | -0.00965 | -0.00877 |
| 3 | best_party | 5 | paired | -0.01024 | -0.00877 |
| 3 | cost_aware | 5 | paired | -0.01024 | -0.00877 |
| 3 | diversity_selection | 5 | paired | -0.00965 | -0.00877 |
| 3 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 5 | paired | -0.00965 | -0.00877 |
| 3 | exhaustive_selection | 5 | paired | -0.00965 | -0.00877 |
| 3 | forward_selection | 5 | paired | -0.00965 | -0.00877 |
| 3 | learned_weights | 5 | paired | -0.00965 | -0.00877 |
| 3 | stacking | 5 | paired | -0.00912 | -0.00877 |
| 3 | threshold | 5 | paired | -0.00965 | -0.00877 |
| 3 | top_k | 5 | paired | -0.00965 | -0.00877 |
| 4 | – | 6 | paired | -0.00936 | -0.00877 |
| 8 | – | 5 | paired | -0.01024 | -0.00877 |
| 9 | backward_elimination | 7 | paired | +0.00910 | +0.00877 |
| 9 | best_party | 7 | paired | -0.01960 | -0.01754 |
| 9 | cost_aware | 7 | paired | -0.01960 | -0.01754 |
| 9 | diversity_selection | 7 | paired | +0.00910 | +0.00877 |
| 9 | dynamic_selection | 7 | paired | +0.00910 | +0.00877 |
| 9 | equal_weights | 7 | paired | +0.00910 | +0.00877 |
| 9 | exhaustive_selection | 7 | paired | +0.00910 | +0.00877 |
| 9 | forward_selection | 7 | paired | +0.00910 | +0.00877 |
| 9 | learned_weights | 7 | paired | -0.00974 | -0.00877 |
| 9 | stacking | 7 | paired | -0.01053 | -0.00877 |
| 9 | threshold | 7 | paired | +0.00910 | +0.00877 |
| 9 | top_k | 7 | paired | +0.00910 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00655 | -0.00585 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.01170 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4328 | – | backward_elimination 0.0109, best_party 0.0097, cost_aware 0.0139, diversity_selection 0.0183, dynamic_selection 0.0406, equal_weights 0.0162, exhaustive_selection 0.0130, forward_selection 0.0478, learned_weights 0.0266, stacking 0.0377, threshold 0.0369, top_k 0.0102 | 262144 | – |
| 2 | – | – | 0.0284 | 0.0087 | – | 16384 | – |
| 3 | – | – | 0.3844 | – | backward_elimination 0.0201, best_party 0.0095, cost_aware 0.0090, diversity_selection 0.0376, dynamic_selection 0.0243, equal_weights 0.0189, exhaustive_selection 0.0284, forward_selection 0.0314, learned_weights 0.0193, stacking 0.0214, threshold 0.0181, top_k 0.0180 | 24576 | – |
| 4 | – | – | 0.0553 | 0.0089 | – | 20480 | – |
| 5 | – | – | 0.1612 | 0.0079 | – | – | – |
| 6 | – | – | 0.1696 | 0.0077 | – | – | – |
| 7 | – | – | 0.1521 | 0.0088 | – | – | – |
| 8 | – | – | 0.0526 | 0.0086 | – | 16384 | – |
| 9 | – | – | 0.3674 | – | backward_elimination 0.0290, best_party 0.0105, cost_aware 0.0135, diversity_selection 0.0291, dynamic_selection 0.0214, equal_weights 0.0262, exhaustive_selection 0.0242, forward_selection 0.0268, learned_weights 0.0251, stacking 0.0325, threshold 0.0216, top_k 0.0228 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
