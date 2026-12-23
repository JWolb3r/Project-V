# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 2 | breast-cancer-wisconsin | knn | 456 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | knn | 42 | central | identity / 1 | 0.96191 | 0.96491 |
| 4 | breast-cancer-wisconsin | knn | 123 | central | identity / 1 | 0.94154 | 0.94737 |
| 5 | breast-cancer-wisconsin | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89683 | 0.90351 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87045 | 0.87719 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96191 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89347 | 0.90351 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89347 | 0.90351 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90256 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91284 | 0.92105 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.89683 | 0.90351 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.91284 | 0.92105 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92597 | 0.92982 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 8 | breast-cancer-wisconsin | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 9 | breast-cancer-wisconsin | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00937 | +0.00877 |
| 5 | – | 4 | paired | -0.04471 | -0.04386 |
| 6 | backward_elimination | 3 | paired | +0.01904 | +0.01754 |
| 6 | best_party | 3 | paired | -0.09146 | -0.08772 |
| 6 | cost_aware | 3 | paired | +0.01904 | +0.01754 |
| 6 | diversity_selection | 3 | paired | +0.01904 | +0.01754 |
| 6 | dynamic_selection | 3 | paired | -0.00042 | +0.00000 |
| 6 | equal_weights | 3 | paired | -0.00042 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.01904 | +0.01754 |
| 6 | forward_selection | 3 | paired | +0.01904 | +0.01754 |
| 6 | learned_weights | 3 | paired | +0.00937 | +0.00877 |
| 6 | stacking | 3 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 3 | paired | -0.00042 | +0.00000 |
| 6 | top_k | 3 | paired | +0.01904 | +0.01754 |
| 7 | backward_elimination | 4 | paired | -0.02870 | -0.02632 |
| 7 | best_party | 4 | paired | -0.04807 | -0.04386 |
| 7 | cost_aware | 4 | paired | -0.04807 | -0.04386 |
| 7 | diversity_selection | 4 | paired | -0.03782 | -0.03509 |
| 7 | dynamic_selection | 4 | paired | -0.03897 | -0.03509 |
| 7 | equal_weights | 4 | paired | -0.03782 | -0.03509 |
| 7 | exhaustive_selection | 4 | paired | -0.02870 | -0.02632 |
| 7 | forward_selection | 4 | paired | -0.02870 | -0.02632 |
| 7 | learned_weights | 4 | paired | -0.04471 | -0.04386 |
| 7 | stacking | 4 | paired | -0.03782 | -0.03509 |
| 7 | threshold | 4 | paired | -0.03782 | -0.03509 |
| 7 | top_k | 4 | paired | -0.02870 | -0.02632 |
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
| 9 | – | 2 | paired | -0.02626 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01752 | -0.01754 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01843 | -0.01754 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01895 | -0.01754 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02053 | -0.02047 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01888 | -0.01754 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02114 | -0.02047 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05526 | -0.05263 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01871 | -0.01754 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01501 | -0.01462 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01197 | -0.01170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0087 | 0.0037 | – | 28672 | – |
| 2 | – | – | 0.0036 | 0.0035 | – | – | – |
| 3 | – | – | 0.0040 | 0.0058 | – | – | – |
| 4 | – | – | 0.0044 | 0.0041 | – | – | – |
| 5 | – | – | 0.0120 | 0.0055 | – | 16384 | – |
| 6 | – | – | 0.0644 | – | backward_elimination 0.0103, best_party 0.0044, cost_aware 0.0153, diversity_selection 0.0144, dynamic_selection 0.0164, equal_weights 0.0134, exhaustive_selection 0.0145, forward_selection 0.0127, learned_weights 0.0105, stacking 0.0176, threshold 0.0146, top_k 0.0165 | 475136 | – |
| 7 | – | – | 0.0810 | – | backward_elimination 0.0175, best_party 0.0070, cost_aware 0.0077, diversity_selection 0.0136, dynamic_selection 0.0294, equal_weights 0.0212, exhaustive_selection 0.0076, forward_selection 0.0085, learned_weights 0.0216, stacking 0.0212, threshold 0.0201, top_k 0.0103 | 20480 | – |
| 8 | – | – | 0.0752 | – | backward_elimination 0.0061, best_party 0.0085, cost_aware 0.0066, diversity_selection 0.0040, dynamic_selection 0.0115, equal_weights 0.0100, exhaustive_selection 0.0039, forward_selection 0.0096, learned_weights 0.0310, stacking 0.0152, threshold 0.0127, top_k 0.0038 | 20480 | – |
| 9 | – | – | 0.0102 | 0.0039 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
