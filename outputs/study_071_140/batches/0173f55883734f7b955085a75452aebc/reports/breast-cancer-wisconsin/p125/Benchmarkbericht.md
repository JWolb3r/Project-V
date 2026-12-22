# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.02841 | -0.02632 |
| 3 | backward_elimination | 9 | paired | -0.00979 | -0.00877 |
| 3 | best_party | 9 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 9 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 3 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 3 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 3 | exhaustive_selection | 9 | paired | -0.00979 | -0.00877 |
| 3 | forward_selection | 9 | paired | -0.00979 | -0.00877 |
| 3 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 3 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 3 | top_k | 9 | paired | -0.00979 | -0.00877 |
| 5 | backward_elimination | 2 | paired | +0.00065 | +0.00000 |
| 5 | best_party | 2 | paired | +0.00976 | +0.00877 |
| 5 | cost_aware | 2 | paired | +0.00976 | +0.00877 |
| 5 | diversity_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | equal_weights | 2 | paired | +0.00065 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.00976 | +0.00877 |
| 5 | stacking | 2 | paired | +0.00976 | +0.00877 |
| 5 | threshold | 2 | paired | +0.00065 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00065 | +0.00000 |
| 6 | backward_elimination | 4 | paired | -0.00995 | -0.00877 |
| 6 | best_party | 4 | paired | -0.00995 | -0.00877 |
| 6 | cost_aware | 4 | paired | -0.00995 | -0.00877 |
| 6 | diversity_selection | 4 | paired | -0.00028 | +0.00000 |
| 6 | dynamic_selection | 4 | paired | -0.00028 | +0.00000 |
| 6 | equal_weights | 4 | paired | -0.00028 | +0.00000 |
| 6 | exhaustive_selection | 4 | paired | -0.00995 | -0.00877 |
| 6 | forward_selection | 4 | paired | -0.00995 | -0.00877 |
| 6 | learned_weights | 4 | paired | -0.00028 | +0.00000 |
| 6 | stacking | 4 | paired | -0.00028 | +0.00000 |
| 6 | threshold | 4 | paired | -0.00028 | +0.00000 |
| 6 | top_k | 4 | paired | -0.00995 | -0.00877 |
| 7 | – | 2 | paired | +0.00976 | +0.00877 |
| 8 | – | 4 | paired | -0.00995 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00010 | -0.00000 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00953 | -0.00877 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00006 | -0.00000 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00636 | -0.00585 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00314 | -0.00292 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00006 | -0.00000 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00316 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0019 | 0.0015 | – | – | – |
| 2 | – | – | 0.0378 | 0.0015 | – | – | – |
| 3 | – | – | 0.0494 | – | backward_elimination 0.0034, best_party 0.0016, cost_aware 0.0015, diversity_selection 0.0027, dynamic_selection 0.0029, equal_weights 0.0031, exhaustive_selection 0.0028, forward_selection 0.0028, learned_weights 0.0028, stacking 0.0026, threshold 0.0026, top_k 0.0026 | – | – |
| 4 | – | – | 0.0360 | 0.0020 | – | – | – |
| 5 | – | – | 0.0556 | – | backward_elimination 0.0027, best_party 0.0014, cost_aware 0.0014, diversity_selection 0.0027, dynamic_selection 0.0030, equal_weights 0.0029, exhaustive_selection 0.0027, forward_selection 0.0030, learned_weights 0.0030, stacking 0.0032, threshold 0.0032, top_k 0.0031 | – | – |
| 6 | – | – | 0.0489 | – | backward_elimination 0.0017, best_party 0.0018, cost_aware 0.0016, diversity_selection 0.0034, dynamic_selection 0.0032, equal_weights 0.0038, exhaustive_selection 0.0017, forward_selection 0.0015, learned_weights 0.0031, stacking 0.0028, threshold 0.0029, top_k 0.0018 | – | – |
| 7 | – | – | 0.0019 | 0.0017 | – | – | – |
| 8 | – | – | 0.0018 | 0.0017 | – | – | – |
| 9 | – | – | 0.0472 | 0.0014 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
