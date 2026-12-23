# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93137 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93369 | 0.93860 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94154 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95264 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94223 | 0.94737 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | xgboost | 123 | central | identity / 1 | 0.93369 | 0.93860 |
| 4 | breast-cancer-wisconsin | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89683 | 0.90351 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94345 | 0.94737 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 5 | breast-cancer-wisconsin | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88020 | 0.88596 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91559 | 0.92105 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.91706 | 0.92105 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.94287 | 0.94737 |
| 7 | breast-cancer-wisconsin | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | xgboost | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | xgboost | 42 | central | identity / 1 | 0.97128 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03991 | -0.03509 |
| 2 | backward_elimination | 9 | paired | -0.01970 | -0.01754 |
| 2 | best_party | 9 | paired | -0.03758 | -0.03509 |
| 2 | cost_aware | 9 | paired | -0.01864 | -0.01754 |
| 2 | diversity_selection | 9 | paired | -0.02974 | -0.02632 |
| 2 | dynamic_selection | 9 | paired | -0.01970 | -0.01754 |
| 2 | equal_weights | 9 | paired | -0.00979 | -0.00877 |
| 2 | exhaustive_selection | 9 | paired | -0.01970 | -0.01754 |
| 2 | forward_selection | 9 | paired | -0.01864 | -0.01754 |
| 2 | learned_weights | 9 | paired | -0.02905 | -0.02632 |
| 2 | stacking | 9 | paired | -0.01970 | -0.01754 |
| 2 | threshold | 9 | paired | -0.00979 | -0.00877 |
| 2 | top_k | 9 | paired | -0.01970 | -0.01754 |
| 4 | – | 3 | paired | -0.03686 | -0.03509 |
| 5 | backward_elimination | 3 | paired | -0.00837 | -0.00877 |
| 5 | best_party | 3 | paired | -0.00837 | -0.00877 |
| 5 | cost_aware | 3 | paired | -0.00837 | -0.00877 |
| 5 | diversity_selection | 3 | paired | +0.00976 | +0.00877 |
| 5 | dynamic_selection | 3 | paired | +0.00976 | +0.00877 |
| 5 | equal_weights | 3 | paired | +0.00065 | +0.00000 |
| 5 | exhaustive_selection | 3 | paired | -0.00837 | -0.00877 |
| 5 | forward_selection | 3 | paired | -0.00837 | -0.00877 |
| 5 | learned_weights | 3 | paired | -0.00837 | -0.00877 |
| 5 | stacking | 3 | paired | +0.00065 | +0.00000 |
| 5 | threshold | 3 | paired | +0.00065 | +0.00000 |
| 5 | top_k | 3 | paired | -0.00837 | -0.00877 |
| 6 | backward_elimination | 8 | paired | -0.05627 | -0.05263 |
| 6 | best_party | 8 | paired | -0.09166 | -0.08772 |
| 6 | cost_aware | 8 | paired | -0.03752 | -0.03509 |
| 6 | diversity_selection | 8 | paired | -0.03752 | -0.03509 |
| 6 | dynamic_selection | 8 | paired | -0.04654 | -0.04386 |
| 6 | equal_weights | 8 | paired | -0.03752 | -0.03509 |
| 6 | exhaustive_selection | 8 | paired | -0.05627 | -0.05263 |
| 6 | forward_selection | 8 | paired | -0.03752 | -0.03509 |
| 6 | learned_weights | 8 | paired | -0.03752 | -0.03509 |
| 6 | stacking | 8 | paired | -0.05480 | -0.05263 |
| 6 | threshold | 8 | paired | -0.03752 | -0.03509 |
| 6 | top_k | 8 | paired | -0.02900 | -0.02632 |
| 7 | – | 8 | paired | -0.03752 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02151 | -0.02047 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02812 | -0.02632 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01555 | -0.01462 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01883 | -0.01754 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02812 | -0.02632 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04587 | -0.04386 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02151 | -0.02047 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01555 | -0.01462 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02462 | -0.02339 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02498 | -0.02339 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01902 | -0.01754 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01917 | -0.01754 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03810 | -0.03509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0144 | 0.0057 | – | 24576 | – |
| 2 | – | – | 0.2531 | – | backward_elimination 0.0142, best_party 0.0044, cost_aware 0.0120, diversity_selection 0.0080, dynamic_selection 0.0168, equal_weights 0.0317, exhaustive_selection 0.0142, forward_selection 0.0392, learned_weights 0.0373, stacking 0.0165, threshold 0.0325, top_k 0.0144 | 380928 | – |
| 3 | – | – | 0.0733 | 0.0046 | – | – | – |
| 4 | – | – | 0.0116 | 0.0057 | – | 20480 | – |
| 5 | – | – | 0.2781 | – | backward_elimination 0.0121, best_party 0.0046, cost_aware 0.0047, diversity_selection 0.0156, dynamic_selection 0.0185, equal_weights 0.0196, exhaustive_selection 0.0110, forward_selection 0.0056, learned_weights 0.0360, stacking 0.0407, threshold 0.0602, top_k 0.0045 | 20480 | – |
| 6 | – | – | 0.2903 | – | backward_elimination 0.0139, best_party 0.0043, cost_aware 0.0109, diversity_selection 0.0074, dynamic_selection 0.0312, equal_weights 0.0238, exhaustive_selection 0.0147, forward_selection 0.0144, learned_weights 0.0353, stacking 0.0179, threshold 0.0282, top_k 0.0185 | 20480 | – |
| 7 | – | – | 0.0138 | 0.0057 | – | 20480 | – |
| 8 | – | – | 0.0706 | 0.0044 | – | – | – |
| 9 | – | – | 0.1912 | 0.0035 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
