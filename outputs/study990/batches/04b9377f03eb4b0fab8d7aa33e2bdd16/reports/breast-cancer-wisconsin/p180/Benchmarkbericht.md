# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91636 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95311 | 0.95614 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92597 | 0.92982 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91636 | 0.92105 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96230 | 0.96491 |
| 9 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97158 | 0.97368 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.52926 | +0.28947 |
| 2 | backward_elimination | 7 | paired | -0.02841 | -0.02632 |
| 2 | best_party | 7 | paired | -0.02841 | -0.02632 |
| 2 | cost_aware | 7 | paired | -0.02841 | -0.02632 |
| 2 | diversity_selection | 7 | paired | -0.02841 | -0.02632 |
| 2 | dynamic_selection | 7 | paired | -0.02900 | -0.02632 |
| 2 | equal_weights | 7 | paired | -0.03752 | -0.03509 |
| 2 | exhaustive_selection | 7 | paired | -0.02841 | -0.02632 |
| 2 | forward_selection | 7 | paired | -0.02841 | -0.02632 |
| 2 | learned_weights | 7 | paired | -0.02841 | -0.02632 |
| 2 | stacking | 7 | paired | -0.01876 | -0.01754 |
| 2 | threshold | 7 | paired | -0.05711 | -0.05263 |
| 2 | top_k | 7 | paired | -0.03752 | -0.03509 |
| 5 | – | 4 | paired | -0.00987 | -0.00877 |
| 6 | – | 7 | paired | -0.04589 | -0.04386 |
| 8 | backward_elimination | 3 | paired | +0.52765 | +0.28947 |
| 8 | best_party | 3 | paired | +0.52926 | +0.28947 |
| 8 | cost_aware | 3 | paired | +0.52926 | +0.28947 |
| 8 | diversity_selection | 3 | paired | +0.54725 | +0.30702 |
| 8 | dynamic_selection | 3 | paired | +0.53673 | +0.29825 |
| 8 | equal_weights | 3 | paired | +0.52765 | +0.28947 |
| 8 | exhaustive_selection | 3 | paired | +0.53673 | +0.29825 |
| 8 | forward_selection | 3 | paired | +0.54725 | +0.30702 |
| 8 | learned_weights | 3 | paired | +0.55636 | +0.31579 |
| 8 | stacking | 3 | paired | +0.54588 | +0.30702 |
| 8 | threshold | 3 | paired | +0.53751 | +0.29825 |
| 8 | top_k | 3 | paired | +0.52765 | +0.28947 |
| 9 | backward_elimination | 4 | paired | -0.00957 | -0.00877 |
| 9 | best_party | 4 | paired | -0.00987 | -0.00877 |
| 9 | cost_aware | 4 | paired | -0.00957 | -0.00877 |
| 9 | diversity_selection | 4 | paired | -0.00957 | -0.00877 |
| 9 | dynamic_selection | 4 | paired | -0.00020 | +0.00000 |
| 9 | equal_weights | 4 | paired | -0.01885 | -0.01754 |
| 9 | exhaustive_selection | 4 | paired | -0.00957 | -0.00877 |
| 9 | forward_selection | 4 | paired | -0.00957 | -0.00877 |
| 9 | learned_weights | 4 | paired | -0.00987 | -0.00877 |
| 9 | stacking | 4 | paired | -0.00957 | -0.00877 |
| 9 | threshold | 4 | paired | -0.01885 | -0.01754 |
| 9 | top_k | 4 | paired | -0.00957 | -0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.17269 | +0.09357 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.15783 | +0.07895 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16366 | +0.08480 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16376 | +0.08480 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16019 | +0.08187 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16976 | +0.09064 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16322 | +0.08480 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16918 | +0.09064 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.15710 | +0.07895 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.17252 | +0.09357 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.15385 | +0.07602 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16625 | +0.08772 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.16976 | +0.09064 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0131 | 0.0038 | – | 16384 | – |
| 2 | – | – | 1.0539 | – | backward_elimination 0.0109, best_party 0.0028, cost_aware 0.0035, diversity_selection 0.0077, dynamic_selection 0.0165, equal_weights 0.0151, exhaustive_selection 0.0087, forward_selection 0.0052, learned_weights 0.0270, stacking 0.0135, threshold 0.0110, top_k 0.0147 | 32768 | – |
| 3 | – | – | 0.0091 | 0.0038 | – | – | – |
| 4 | – | – | 0.0219 | 0.0022 | – | – | – |
| 5 | – | – | 0.0111 | 0.0046 | – | 28672 | – |
| 6 | – | – | 0.0114 | 0.0042 | – | 16384 | – |
| 7 | – | – | 0.0243 | 0.0032 | – | – | – |
| 8 | – | – | 1.0049 | – | backward_elimination 0.0103, best_party 0.0063, cost_aware 0.0044, diversity_selection 0.0122, dynamic_selection 0.0300, equal_weights 0.0267, exhaustive_selection 0.0077, forward_selection 0.0153, learned_weights 0.0202, stacking 0.0157, threshold 0.0191, top_k 0.0128 | 20480 | – |
| 9 | – | – | 0.8632 | – | backward_elimination 0.0185, best_party 0.0030, cost_aware 0.0107, diversity_selection 0.0155, dynamic_selection 0.0199, equal_weights 0.0188, exhaustive_selection 0.0123, forward_selection 0.0114, learned_weights 0.0287, stacking 0.0205, threshold 0.0142, top_k 0.0077 | 200704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
