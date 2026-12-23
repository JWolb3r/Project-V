# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89863 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89777 | 0.90351 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96191 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97128 | 0.97368 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 3 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91475 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91706 | 0.92105 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 7 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80956 | 0.82456 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.03506 | -0.03509 |
| 2 | backward_elimination | 6 | paired | +0.00909 | +0.00877 |
| 2 | best_party | 6 | paired | -0.07409 | -0.07018 |
| 2 | cost_aware | 6 | paired | -0.07409 | -0.07018 |
| 2 | diversity_selection | 6 | paired | -0.01923 | -0.01754 |
| 2 | dynamic_selection | 6 | paired | -0.00956 | -0.00877 |
| 2 | equal_weights | 6 | paired | -0.00956 | -0.00877 |
| 2 | exhaustive_selection | 6 | paired | +0.00909 | +0.00877 |
| 2 | forward_selection | 6 | paired | -0.04654 | -0.04386 |
| 2 | learned_weights | 6 | paired | -0.05550 | -0.05263 |
| 2 | stacking | 6 | paired | -0.01876 | -0.01754 |
| 2 | threshold | 6 | paired | -0.02841 | -0.02632 |
| 2 | top_k | 6 | paired | -0.00956 | -0.00877 |
| 3 | backward_elimination | 9 | paired | -0.01915 | -0.01754 |
| 3 | best_party | 9 | paired | -0.02841 | -0.02632 |
| 3 | cost_aware | 9 | paired | -0.02841 | -0.02632 |
| 3 | diversity_selection | 9 | paired | -0.01915 | -0.01754 |
| 3 | dynamic_selection | 9 | paired | -0.00979 | -0.00877 |
| 3 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 3 | exhaustive_selection | 9 | paired | -0.01915 | -0.01754 |
| 3 | forward_selection | 9 | paired | -0.01915 | -0.01754 |
| 3 | learned_weights | 9 | paired | -0.00937 | -0.00877 |
| 3 | stacking | 9 | paired | +0.00000 | +0.00000 |
| 3 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 3 | top_k | 9 | paired | -0.01915 | -0.01754 |
| 5 | – | 9 | paired | -0.02905 | -0.02632 |
| 7 | backward_elimination | 4 | paired | +0.00065 | +0.00000 |
| 7 | best_party | 4 | paired | -0.01894 | -0.01754 |
| 7 | cost_aware | 4 | paired | -0.01733 | -0.01754 |
| 7 | diversity_selection | 4 | paired | -0.01733 | -0.01754 |
| 7 | dynamic_selection | 4 | paired | +0.00065 | +0.00000 |
| 7 | equal_weights | 4 | paired | -0.00837 | -0.00877 |
| 7 | exhaustive_selection | 4 | paired | -0.01733 | -0.01754 |
| 7 | forward_selection | 4 | paired | -0.01733 | -0.01754 |
| 7 | learned_weights | 4 | paired | -0.01663 | -0.01754 |
| 7 | stacking | 4 | paired | -0.00909 | -0.00877 |
| 7 | threshold | 4 | paired | -0.00837 | -0.00877 |
| 7 | top_k | 4 | paired | -0.01733 | -0.01754 |
| 8 | – | 6 | paired | -0.16231 | -0.14912 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03994 | -0.03801 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00623 | -0.00585 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01857 | -0.01754 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04048 | -0.03801 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00924 | -0.00877 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02767 | -0.02632 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01535 | -0.01462 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07547 | -0.07018 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00928 | -0.00877 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02717 | -0.02632 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00913 | -0.00877 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01553 | -0.01462 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00313 | -0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0133 | 0.0060 | – | 16384 | – |
| 2 | – | – | 0.2879 | – | backward_elimination 0.0153, best_party 0.0044, cost_aware 0.0044, diversity_selection 0.0141, dynamic_selection 0.0428, equal_weights 0.0246, exhaustive_selection 0.0287, forward_selection 0.0083, learned_weights 0.0246, stacking 0.0237, threshold 0.0224, top_k 0.0211 | 20480 | – |
| 3 | – | – | 0.3749 | – | backward_elimination 0.0104, best_party 0.0060, cost_aware 0.0080, diversity_selection 0.0113, dynamic_selection 0.0250, equal_weights 0.0272, exhaustive_selection 0.0139, forward_selection 0.0164, learned_weights 0.0337, stacking 0.0288, threshold 0.0207, top_k 0.0187 | 299008 | – |
| 4 | – | – | 0.0868 | 0.0049 | – | – | – |
| 5 | – | – | 0.0184 | 0.0062 | – | 24576 | – |
| 6 | – | – | 0.0778 | 0.0045 | – | – | – |
| 7 | – | – | 0.3032 | – | backward_elimination 0.0253, best_party 0.0063, cost_aware 0.0097, diversity_selection 0.0251, dynamic_selection 0.0268, equal_weights 0.0328, exhaustive_selection 0.0075, forward_selection 0.0160, learned_weights 0.0455, stacking 0.0500, threshold 0.0285, top_k 0.0119 | 20480 | – |
| 8 | – | – | 0.0168 | 0.0073 | – | 16384 | – |
| 9 | – | – | 1.5179 | 0.0045 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
