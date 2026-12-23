# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 4 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 8 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00956 | -0.00877 |
| 3 | – | 9 | paired | -0.00979 | -0.00877 |
| 5 | backward_elimination | 2 | paired | +0.00065 | +0.00000 |
| 5 | best_party | 2 | paired | -0.01894 | -0.01754 |
| 5 | cost_aware | 2 | paired | -0.01894 | -0.01754 |
| 5 | diversity_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | dynamic_selection | 2 | paired | +0.00976 | +0.00877 |
| 5 | equal_weights | 2 | paired | +0.00065 | +0.00000 |
| 5 | exhaustive_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | forward_selection | 2 | paired | +0.00065 | +0.00000 |
| 5 | learned_weights | 2 | paired | +0.00976 | +0.00877 |
| 5 | stacking | 2 | paired | +0.00976 | +0.00877 |
| 5 | threshold | 2 | paired | +0.00065 | +0.00000 |
| 5 | top_k | 2 | paired | +0.00065 | +0.00000 |
| 6 | backward_elimination | 9 | paired | -0.00979 | -0.00877 |
| 6 | best_party | 9 | paired | -0.00979 | -0.00877 |
| 6 | cost_aware | 9 | paired | -0.00979 | -0.00877 |
| 6 | diversity_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 6 | exhaustive_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | forward_selection | 9 | paired | -0.00979 | -0.00877 |
| 6 | learned_weights | 9 | paired | -0.00979 | -0.00877 |
| 6 | stacking | 9 | paired | -0.00979 | -0.00877 |
| 6 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 6 | top_k | 9 | paired | -0.00979 | -0.00877 |
| 7 | backward_elimination | 4 | paired | -0.00956 | -0.00877 |
| 7 | best_party | 4 | paired | -0.00956 | -0.00877 |
| 7 | cost_aware | 4 | paired | -0.00956 | -0.00877 |
| 7 | diversity_selection | 4 | paired | +0.00929 | +0.00877 |
| 7 | dynamic_selection | 4 | paired | -0.00956 | -0.00877 |
| 7 | equal_weights | 4 | paired | +0.00929 | +0.00877 |
| 7 | exhaustive_selection | 4 | paired | -0.00956 | -0.00877 |
| 7 | forward_selection | 4 | paired | -0.00956 | -0.00877 |
| 7 | learned_weights | 4 | paired | -0.00956 | -0.00877 |
| 7 | stacking | 4 | paired | -0.00956 | -0.00877 |
| 7 | threshold | 4 | paired | +0.00929 | +0.00877 |
| 7 | top_k | 4 | paired | -0.00956 | -0.00877 |
| 8 | – | 2 | paired | -0.01894 | -0.01754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01277 | -0.01170 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00005 | -0.00000 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00320 | -0.00292 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00320 | -0.00292 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00005 | -0.00000 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00320 | -0.00292 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01277 | -0.01170 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00005 | -0.00000 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01277 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0019 | 0.0018 | – | – | – |
| 2 | – | – | 0.0572 | 0.0015 | – | – | – |
| 3 | – | – | 0.0020 | 0.0020 | – | – | – |
| 4 | – | – | 0.0370 | 0.0013 | – | – | – |
| 5 | – | – | 0.0540 | – | backward_elimination 0.0035, best_party 0.0016, cost_aware 0.0024, diversity_selection 0.0029, dynamic_selection 0.0041, equal_weights 0.0033, exhaustive_selection 0.0038, forward_selection 0.0030, learned_weights 0.0039, stacking 0.0032, threshold 0.0030, top_k 0.0031 | – | – |
| 6 | – | – | 0.0508 | – | backward_elimination 0.0016, best_party 0.0018, cost_aware 0.0017, diversity_selection 0.0028, dynamic_selection 0.0030, equal_weights 0.0031, exhaustive_selection 0.0017, forward_selection 0.0016, learned_weights 0.0034, stacking 0.0032, threshold 0.0036, top_k 0.0018 | – | – |
| 7 | – | – | 0.0560 | – | backward_elimination 0.0016, best_party 0.0027, cost_aware 0.0017, diversity_selection 0.0028, dynamic_selection 0.0029, equal_weights 0.0029, exhaustive_selection 0.0022, forward_selection 0.0019, learned_weights 0.0032, stacking 0.0031, threshold 0.0029, top_k 0.0019 | – | – |
| 8 | – | – | 0.0020 | 0.0019 | – | – | – |
| 9 | – | – | 0.0513 | 0.0016 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
