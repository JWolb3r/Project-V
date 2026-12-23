# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35424 | 0.56934 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30638 | 0.56479 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34762 | 0.57957 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34556 | 0.57824 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39838 | 0.58842 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34762 | 0.57957 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36273 | 0.57169 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30777 | 0.56540 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34835 | 0.58087 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38115 | 0.58885 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.40444 | 0.58949 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30994 | 0.56789 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35053 | 0.58122 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38396 | 0.58576 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.39827 | 0.58847 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38876 | 0.58482 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38654 | 0.58752 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00726 | -0.00538 |
| 2 | – | 3 | paired | -0.04129 | -0.01943 |
| 5 | backward_elimination | 3 | paired | -0.03280 | -0.01708 |
| 5 | best_party | 3 | paired | -0.03280 | -0.01708 |
| 5 | cost_aware | 3 | paired | -0.03280 | -0.01708 |
| 5 | diversity_selection | 3 | paired | -0.03280 | -0.01708 |
| 5 | dynamic_selection | 3 | paired | -0.08914 | -0.02398 |
| 5 | equal_weights | 3 | paired | -0.04791 | -0.00920 |
| 5 | exhaustive_selection | 3 | paired | -0.03280 | -0.01708 |
| 5 | forward_selection | 3 | paired | -0.03280 | -0.01708 |
| 5 | learned_weights | 3 | paired | -0.04997 | -0.01052 |
| 5 | stacking | 3 | paired | +0.00285 | -0.00034 |
| 5 | threshold | 3 | paired | -0.04791 | -0.00920 |
| 5 | top_k | 3 | paired | -0.03280 | -0.01708 |
| 6 | backward_elimination | 4 | paired | -0.00722 | -0.00478 |
| 6 | best_party | 4 | paired | -0.00722 | -0.00478 |
| 6 | cost_aware | 4 | paired | -0.00722 | -0.00478 |
| 6 | diversity_selection | 4 | paired | -0.00722 | -0.00478 |
| 6 | dynamic_selection | 4 | paired | -0.08598 | -0.02690 |
| 6 | equal_weights | 4 | paired | -0.04540 | -0.01143 |
| 6 | exhaustive_selection | 4 | paired | -0.00722 | -0.00478 |
| 6 | forward_selection | 4 | paired | -0.00722 | -0.00478 |
| 6 | learned_weights | 4 | paired | -0.01261 | -0.00345 |
| 6 | stacking | 4 | paired | +0.01068 | -0.00281 |
| 6 | threshold | 4 | paired | -0.00722 | -0.00478 |
| 6 | top_k | 4 | paired | -0.00722 | -0.00478 |
| 8 | backward_elimination | 7 | paired | -0.00726 | -0.00538 |
| 8 | best_party | 7 | paired | -0.00726 | -0.00538 |
| 8 | cost_aware | 7 | paired | -0.00726 | -0.00538 |
| 8 | diversity_selection | 7 | paired | -0.00726 | -0.00538 |
| 8 | dynamic_selection | 7 | paired | -0.08607 | -0.02231 |
| 8 | equal_weights | 7 | paired | -0.04549 | -0.00898 |
| 8 | exhaustive_selection | 7 | paired | -0.00726 | -0.00538 |
| 8 | forward_selection | 7 | paired | -0.00726 | -0.00538 |
| 8 | learned_weights | 7 | paired | -0.01205 | -0.00444 |
| 8 | stacking | 7 | paired | +0.00225 | -0.00173 |
| 8 | threshold | 7 | paired | -0.00726 | -0.00538 |
| 8 | top_k | 7 | paired | -0.00726 | -0.00538 |
| 9 | – | 4 | paired | -0.00722 | -0.00478 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02487 | -0.00614 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02079 | -0.00645 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04627 | -0.00987 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01859 | -0.00986 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00526 | -0.00163 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00908 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08706 | -0.02439 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0558 | 0.2148 | – | – | – |
| 2 | – | – | 0.0166 | 0.2209 | – | – | – |
| 3 | – | – | 11.9957 | 0.2869 | – | – | – |
| 4 | – | – | 12.8280 | 0.2778 | – | – | – |
| 5 | – | – | 11.4406 | – | backward_elimination 0.2427, best_party 0.2113, cost_aware 0.2096, diversity_selection 0.2090, dynamic_selection 0.4547, equal_weights 0.4038, exhaustive_selection 0.2002, forward_selection 0.2051, learned_weights 0.4252, stacking 0.4010, threshold 0.4171, top_k 0.2081 | – | – |
| 6 | – | – | 11.5260 | – | backward_elimination 0.2061, best_party 0.2022, cost_aware 0.1978, diversity_selection 0.1979, dynamic_selection 0.4011, equal_weights 0.3939, exhaustive_selection 0.1995, forward_selection 0.1993, learned_weights 0.4037, stacking 0.4039, threshold 0.2201, top_k 0.2231 | – | – |
| 7 | – | – | 12.9973 | 0.3249 | – | – | – |
| 8 | – | – | 11.1210 | – | backward_elimination 0.1997, best_party 0.2079, cost_aware 0.2111, diversity_selection 0.1989, dynamic_selection 0.4367, equal_weights 0.4166, exhaustive_selection 0.2051, forward_selection 0.1991, learned_weights 0.4184, stacking 0.3886, threshold 0.1954, top_k 0.2029 | – | – |
| 9 | – | – | 0.0154 | 0.2464 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
