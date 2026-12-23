# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90747 | 0.91228 |
| 2 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80484 | 0.81579 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.92532 | 0.92982 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94287 | 0.94737 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.95264 | 0.95614 |
| 6 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91770 | 0.92105 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 7 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.97158 | 0.97368 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89941 | 0.90351 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93495 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.91636 | 0.92105 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93369 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93549 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.07368 | -0.07018 |
| 3 | – | 5 | paired | -0.16702 | -0.15789 |
| 6 | backward_elimination | 2 | paired | +0.54725 | +0.30702 |
| 6 | best_party | 2 | paired | +0.53822 | +0.29825 |
| 6 | cost_aware | 2 | paired | +0.53822 | +0.29825 |
| 6 | diversity_selection | 2 | paired | +0.55636 | +0.31579 |
| 6 | dynamic_selection | 2 | paired | +0.55513 | +0.31579 |
| 6 | equal_weights | 2 | paired | +0.56554 | +0.32456 |
| 6 | exhaustive_selection | 2 | paired | +0.54725 | +0.30702 |
| 6 | forward_selection | 2 | paired | +0.53822 | +0.29825 |
| 6 | learned_weights | 2 | paired | +0.54725 | +0.30702 |
| 6 | stacking | 2 | paired | +0.55577 | +0.31579 |
| 6 | threshold | 2 | paired | +0.56554 | +0.32456 |
| 6 | top_k | 2 | paired | +0.54725 | +0.30702 |
| 7 | backward_elimination | 4 | paired | -0.00957 | -0.00877 |
| 7 | best_party | 4 | paired | -0.06345 | -0.06140 |
| 7 | cost_aware | 4 | paired | -0.00020 | +0.00000 |
| 7 | diversity_selection | 4 | paired | -0.01966 | -0.01754 |
| 7 | dynamic_selection | 4 | paired | -0.01966 | -0.01754 |
| 7 | equal_weights | 4 | paired | -0.01885 | -0.01754 |
| 7 | exhaustive_selection | 4 | paired | -0.00957 | -0.00877 |
| 7 | forward_selection | 4 | paired | -0.00957 | -0.00877 |
| 7 | learned_weights | 4 | paired | -0.01966 | -0.01754 |
| 7 | stacking | 4 | paired | -0.01966 | -0.01754 |
| 7 | threshold | 4 | paired | -0.01885 | -0.01754 |
| 7 | top_k | 4 | paired | -0.00957 | -0.00877 |
| 8 | – | 2 | paired | +0.51232 | +0.27193 |
| 9 | backward_elimination | 5 | paired | -0.03752 | -0.03509 |
| 9 | best_party | 5 | paired | -0.03817 | -0.03509 |
| 9 | cost_aware | 5 | paired | -0.03817 | -0.03509 |
| 9 | diversity_selection | 5 | paired | -0.02841 | -0.02632 |
| 9 | dynamic_selection | 5 | paired | -0.03692 | -0.03509 |
| 9 | equal_weights | 5 | paired | -0.05550 | -0.05263 |
| 9 | exhaustive_selection | 5 | paired | -0.03752 | -0.03509 |
| 9 | forward_selection | 5 | paired | -0.03752 | -0.03509 |
| 9 | learned_weights | 5 | paired | -0.03817 | -0.03509 |
| 9 | stacking | 5 | paired | -0.03637 | -0.03509 |
| 9 | threshold | 5 | paired | -0.02841 | -0.02632 |
| 9 | top_k | 5 | paired | -0.03752 | -0.03509 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16373 | +0.08480 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16943 | +0.09064 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16662 | +0.08772 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16658 | +0.08772 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09054 | +0.01462 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16618 | +0.08772 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16314 | +0.08480 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16371 | +0.08480 |
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17276 | +0.09357 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14553 | +0.06725 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0128 | 0.0043 | – | 24576 | – |
| 2 | – | – | 0.0083 | 0.0028 | – | – | – |
| 3 | – | – | 0.0130 | 0.0040 | – | 24576 | – |
| 4 | – | – | 0.0261 | 0.0022 | – | – | – |
| 5 | – | – | 0.0223 | 0.0032 | – | – | – |
| 6 | – | – | 0.6016 | – | backward_elimination 0.0081, best_party 0.0041, cost_aware 0.0047, diversity_selection 0.0118, dynamic_selection 0.0131, equal_weights 0.0150, exhaustive_selection 0.0143, forward_selection 0.0045, learned_weights 0.0117, stacking 0.0177, threshold 0.0148, top_k 0.0111 | 24576 | – |
| 7 | – | – | 0.9054 | – | backward_elimination 0.0098, best_party 0.0040, cost_aware 0.0092, diversity_selection 0.0143, dynamic_selection 0.0197, equal_weights 0.0111, exhaustive_selection 0.0126, forward_selection 0.0104, learned_weights 0.0169, stacking 0.0187, threshold 0.0196, top_k 0.0080 | 311296 | – |
| 8 | – | – | 0.0115 | 0.0028 | – | 16384 | – |
| 9 | – | – | 0.7787 | – | backward_elimination 0.0085, best_party 0.0043, cost_aware 0.0052, diversity_selection 0.0077, dynamic_selection 0.0229, equal_weights 0.0176, exhaustive_selection 0.0100, forward_selection 0.0100, learned_weights 0.0166, stacking 0.0187, threshold 0.0140, top_k 0.0100 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
