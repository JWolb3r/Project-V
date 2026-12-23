# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89683 | 0.90351 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 5 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89347 | 0.90351 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89347 | 0.90351 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90256 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91284 | 0.92105 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89683 | 0.90351 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90372 | 0.91228 |
| 6 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87045 | 0.87719 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.97128 | 0.97368 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96191 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92597 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.04471 | -0.04386 |
| 4 | – | 2 | paired | -0.02626 | -0.02632 |
| 5 | – | 3 | paired | +0.00937 | +0.00877 |
| 6 | backward_elimination | 9 | paired | -0.02870 | -0.02632 |
| 6 | best_party | 9 | paired | -0.04807 | -0.04386 |
| 6 | cost_aware | 9 | paired | -0.04807 | -0.04386 |
| 6 | diversity_selection | 9 | paired | -0.03782 | -0.03509 |
| 6 | dynamic_selection | 9 | paired | -0.03897 | -0.03509 |
| 6 | equal_weights | 9 | paired | -0.03782 | -0.03509 |
| 6 | exhaustive_selection | 9 | paired | -0.02870 | -0.02632 |
| 6 | forward_selection | 9 | paired | -0.02870 | -0.02632 |
| 6 | learned_weights | 9 | paired | -0.04471 | -0.04386 |
| 6 | stacking | 9 | paired | -0.03782 | -0.03509 |
| 6 | threshold | 9 | paired | -0.03782 | -0.03509 |
| 6 | top_k | 9 | paired | -0.02870 | -0.02632 |
| 7 | backward_elimination | 3 | paired | +0.01904 | +0.01754 |
| 7 | best_party | 3 | paired | -0.09146 | -0.08772 |
| 7 | cost_aware | 3 | paired | +0.01904 | +0.01754 |
| 7 | diversity_selection | 3 | paired | +0.01904 | +0.01754 |
| 7 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 7 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 7 | exhaustive_selection | 3 | paired | +0.01904 | +0.01754 |
| 7 | forward_selection | 3 | paired | +0.01904 | +0.01754 |
| 7 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 7 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 7 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 7 | top_k | 3 | paired | +0.01904 | +0.01754 |
| 8 | backward_elimination | 2 | paired | -0.02626 | -0.02632 |
| 8 | best_party | 2 | paired | -0.02626 | -0.02632 |
| 8 | cost_aware | 2 | paired | -0.02626 | -0.02632 |
| 8 | diversity_selection | 2 | paired | -0.02626 | -0.02632 |
| 8 | dynamic_selection | 2 | paired | -0.01723 | -0.01754 |
| 8 | equal_weights | 2 | paired | -0.01860 | -0.01754 |
| 8 | exhaustive_selection | 2 | paired | -0.02626 | -0.02632 |
| 8 | forward_selection | 2 | paired | -0.02626 | -0.02632 |
| 8 | learned_weights | 2 | paired | -0.01723 | -0.01754 |
| 8 | stacking | 2 | paired | -0.02560 | -0.02632 |
| 8 | threshold | 2 | paired | -0.01788 | -0.01754 |
| 8 | top_k | 2 | paired | -0.02626 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01843 | -0.01754 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01895 | -0.01754 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02114 | -0.02047 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05526 | -0.05263 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01752 | -0.01754 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01888 | -0.01754 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02053 | -0.02047 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01501 | -0.01462 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01871 | -0.01754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0114 | 0.0059 | – | 0 | – |
| 2 | – | – | 0.0036 | 0.0037 | – | – | – |
| 3 | – | – | 0.0033 | 0.0058 | – | – | – |
| 4 | – | – | 0.0117 | 0.0054 | – | 16384 | – |
| 5 | – | – | 0.0095 | 0.0038 | – | 24576 | – |
| 6 | – | – | 0.0821 | – | backward_elimination 0.0085, best_party 0.0053, cost_aware 0.0041, diversity_selection 0.0114, dynamic_selection 0.0185, equal_weights 0.0101, exhaustive_selection 0.0085, forward_selection 0.0088, learned_weights 0.0122, stacking 0.0148, threshold 0.0138, top_k 0.0107 | 20480 | – |
| 7 | – | – | 0.0647 | – | backward_elimination 0.0145, best_party 0.0042, cost_aware 0.0141, diversity_selection 0.0073, dynamic_selection 0.0122, equal_weights 0.0171, exhaustive_selection 0.0065, forward_selection 0.0167, learned_weights 0.0178, stacking 0.0165, threshold 0.0155, top_k 0.0140 | 372736 | – |
| 8 | – | – | 0.0746 | – | backward_elimination 0.0063, best_party 0.0068, cost_aware 0.0059, diversity_selection 0.0054, dynamic_selection 0.0155, equal_weights 0.0175, exhaustive_selection 0.0049, forward_selection 0.0040, learned_weights 0.0177, stacking 0.0158, threshold 0.0122, top_k 0.0041 | 20480 | – |
| 9 | – | – | 0.0040 | 0.0043 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
