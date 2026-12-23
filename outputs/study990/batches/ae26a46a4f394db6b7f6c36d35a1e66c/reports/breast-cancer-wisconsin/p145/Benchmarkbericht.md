# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95353 | 0.95614 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 1 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92382 | 0.92982 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.03752 | -0.03509 |
| 1 | best_party | 6 | paired | -0.03692 | -0.03509 |
| 1 | cost_aware | 6 | paired | -0.03692 | -0.03509 |
| 1 | diversity_selection | 6 | paired | -0.00995 | -0.00877 |
| 1 | dynamic_selection | 6 | paired | -0.01876 | -0.01754 |
| 1 | equal_weights | 6 | paired | -0.00956 | -0.00877 |
| 1 | exhaustive_selection | 6 | paired | -0.01876 | -0.01754 |
| 1 | forward_selection | 6 | paired | -0.02841 | -0.02632 |
| 1 | learned_weights | 6 | paired | -0.04726 | -0.04386 |
| 1 | stacking | 6 | paired | -0.01833 | -0.01754 |
| 1 | threshold | 6 | paired | -0.00956 | -0.00877 |
| 1 | top_k | 6 | paired | -0.00956 | -0.00877 |
| 2 | – | 6 | paired | -0.04804 | -0.04386 |
| 4 | – | 9 | paired | -0.02783 | -0.02632 |
| 5 | backward_elimination | 3 | paired | +0.00125 | +0.00000 |
| 5 | best_party | 3 | paired | +0.00125 | +0.00000 |
| 5 | cost_aware | 3 | paired | +0.00125 | +0.00000 |
| 5 | diversity_selection | 3 | paired | -0.00909 | -0.00877 |
| 5 | dynamic_selection | 3 | paired | +0.00065 | +0.00000 |
| 5 | equal_weights | 3 | paired | +0.00065 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | +0.00125 | +0.00000 |
| 5 | forward_selection | 3 | paired | +0.00125 | +0.00000 |
| 5 | learned_weights | 3 | paired | +0.00125 | +0.00000 |
| 5 | stacking | 3 | paired | +0.00065 | +0.00000 |
| 5 | threshold | 3 | paired | +0.00065 | +0.00000 |
| 5 | top_k | 3 | paired | +0.00125 | +0.00000 |
| 7 | backward_elimination | 9 | paired | -0.01864 | -0.01754 |
| 7 | best_party | 9 | paired | -0.01864 | -0.01754 |
| 7 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 7 | diversity_selection | 9 | paired | +0.00000 | +0.00000 |
| 7 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 7 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 7 | exhaustive_selection | 9 | paired | -0.01864 | -0.01754 |
| 7 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 7 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 7 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 7 | threshold | 9 | paired | -0.01915 | -0.01754 |
| 7 | top_k | 9 | paired | -0.01864 | -0.01754 |
| 8 | – | 3 | paired | +0.00125 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00635 | -0.00585 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01810 | -0.01754 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01205 | -0.01170 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00916 | -0.00877 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00935 | -0.00877 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00898 | -0.00877 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01846 | -0.01754 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00930 | -0.00877 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01810 | -0.01754 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01830 | -0.01754 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01527 | -0.01462 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02487 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2837 | – | backward_elimination 0.0174, best_party 0.0059, cost_aware 0.0042, diversity_selection 0.0087, dynamic_selection 0.0207, equal_weights 0.0348, exhaustive_selection 0.0365, forward_selection 0.0073, learned_weights 0.0261, stacking 0.0185, threshold 0.0230, top_k 0.0184 | 20480 | – |
| 2 | – | – | 0.0145 | 0.0060 | – | 16384 | – |
| 3 | – | – | 0.0827 | 0.0047 | – | – | – |
| 4 | – | – | 0.0155 | 0.0067 | – | 24576 | – |
| 5 | – | – | 0.3001 | – | backward_elimination 0.0047, best_party 0.0047, cost_aware 0.0047, diversity_selection 0.0078, dynamic_selection 0.0232, equal_weights 0.0472, exhaustive_selection 0.0059, forward_selection 0.0110, learned_weights 0.0262, stacking 0.0287, threshold 0.0279, top_k 0.0061 | 20480 | – |
| 6 | – | – | 0.0667 | 0.0044 | – | – | – |
| 7 | – | – | 0.2392 | – | backward_elimination 0.0060, best_party 0.0043, cost_aware 0.0044, diversity_selection 0.0154, dynamic_selection 0.0166, equal_weights 0.0213, exhaustive_selection 0.0044, forward_selection 0.0050, learned_weights 0.0192, stacking 0.0354, threshold 0.0214, top_k 0.0062 | 356352 | – |
| 8 | – | – | 0.0130 | 0.0039 | – | 16384 | – |
| 9 | – | – | 0.1885 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
