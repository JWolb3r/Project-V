# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 3 | breast-cancer-wisconsin | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 4 | breast-cancer-wisconsin | random_forest | 456 | central | identity / 1 | 0.95311 | 0.95614 |
| 5 | breast-cancer-wisconsin | random_forest | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | random_forest | 123 | central | identity / 1 | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.95311 | 0.95614 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00936 | -0.00877 |
| 2 | backward_elimination | 6 | paired | +0.00910 | +0.00877 |
| 2 | best_party | 6 | paired | -0.01960 | -0.01754 |
| 2 | cost_aware | 6 | paired | -0.01960 | -0.01754 |
| 2 | diversity_selection | 6 | paired | +0.00910 | +0.00877 |
| 2 | dynamic_selection | 6 | paired | +0.00910 | +0.00877 |
| 2 | equal_weights | 6 | paired | +0.00910 | +0.00877 |
| 2 | exhaustive_selection | 6 | paired | +0.00910 | +0.00877 |
| 2 | forward_selection | 6 | paired | +0.00910 | +0.00877 |
| 2 | learned_weights | 6 | paired | -0.00974 | -0.00877 |
| 2 | stacking | 6 | paired | -0.01053 | -0.00877 |
| 2 | threshold | 6 | paired | +0.00910 | +0.00877 |
| 2 | top_k | 6 | paired | +0.00910 | +0.00877 |
| 3 | – | 4 | paired | -0.01024 | -0.00877 |
| 7 | backward_elimination | 4 | paired | -0.00965 | -0.00877 |
| 7 | best_party | 4 | paired | -0.01024 | -0.00877 |
| 7 | cost_aware | 4 | paired | -0.01024 | -0.00877 |
| 7 | diversity_selection | 4 | paired | -0.00965 | -0.00877 |
| 7 | dynamic_selection | 4 | paired | +0.00000 | +0.00000 |
| 7 | equal_weights | 4 | paired | -0.00965 | -0.00877 |
| 7 | exhaustive_selection | 4 | paired | -0.00965 | -0.00877 |
| 7 | forward_selection | 4 | paired | -0.00965 | -0.00877 |
| 7 | learned_weights | 4 | paired | -0.00965 | -0.00877 |
| 7 | stacking | 4 | paired | -0.00912 | -0.00877 |
| 7 | threshold | 4 | paired | -0.00965 | -0.00877 |
| 7 | top_k | 4 | paired | -0.00965 | -0.00877 |
| 8 | – | 6 | paired | -0.01960 | -0.01754 |
| 9 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 9 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 9 | top_k | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00647 | -0.00585 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00303 | +0.00292 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00655 | -0.00585 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01307 | -0.01170 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00995 | -0.00877 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00018 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0437 | 0.0116 | – | 20480 | – |
| 2 | – | – | 0.4823 | – | backward_elimination 0.0209, best_party 0.0107, cost_aware 0.0183, diversity_selection 0.0254, dynamic_selection 0.0211, equal_weights 0.0217, exhaustive_selection 0.0251, forward_selection 0.0217, learned_weights 0.0238, stacking 0.0176, threshold 0.0182, top_k 0.0179 | 20480 | – |
| 3 | – | – | 0.0349 | 0.0128 | – | 0 | – |
| 4 | – | – | 0.1689 | 0.0204 | – | – | – |
| 5 | – | – | 0.1561 | 0.0144 | – | – | – |
| 6 | – | – | 0.1264 | 0.0126 | – | – | – |
| 7 | – | – | 0.4515 | – | backward_elimination 0.0257, best_party 0.0159, cost_aware 0.0116, diversity_selection 0.0250, dynamic_selection 0.0266, equal_weights 0.0205, exhaustive_selection 0.0221, forward_selection 0.0194, learned_weights 0.0162, stacking 0.0250, threshold 0.0174, top_k 0.0204 | 24576 | – |
| 8 | – | – | 0.0499 | 0.0126 | – | 16384 | – |
| 9 | – | – | 0.5576 | – | backward_elimination 0.0142, best_party 0.0113, cost_aware 0.0111, diversity_selection 0.0161, dynamic_selection 0.0201, equal_weights 0.0166, exhaustive_selection 0.0084, forward_selection 0.0128, learned_weights 0.0172, stacking 0.0211, threshold 0.0183, top_k 0.0087 | 323584 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
