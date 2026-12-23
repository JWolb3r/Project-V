# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80484 | 0.81579 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91770 | 0.92105 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96149 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.96230 | 0.96491 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.97158 | 0.97368 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 5 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90747 | 0.91228 |
| 6 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93495 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93549 | 0.93860 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94345 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.92532 | 0.92982 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.94287 | 0.94737 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.95264 | 0.95614 |
| 8 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89941 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.16702 | -0.15789 |
| 2 | backward_elimination | 4 | paired | -0.00957 | -0.00877 |
| 2 | best_party | 4 | paired | -0.06345 | -0.06140 |
| 2 | cost_aware | 4 | paired | -0.00020 | +0.00000 |
| 2 | diversity_selection | 4 | paired | -0.01966 | -0.01754 |
| 2 | dynamic_selection | 4 | paired | -0.01966 | -0.01754 |
| 2 | equal_weights | 4 | paired | -0.01885 | -0.01754 |
| 2 | exhaustive_selection | 4 | paired | -0.00957 | -0.00877 |
| 2 | forward_selection | 4 | paired | -0.00957 | -0.00877 |
| 2 | learned_weights | 4 | paired | -0.01966 | -0.01754 |
| 2 | stacking | 4 | paired | -0.01966 | -0.01754 |
| 2 | threshold | 4 | paired | -0.01885 | -0.01754 |
| 2 | top_k | 4 | paired | -0.00957 | -0.00877 |
| 5 | – | 4 | paired | -0.07368 | -0.07018 |
| 7 | backward_elimination | 6 | paired | -0.03752 | -0.03509 |
| 7 | best_party | 6 | paired | -0.03817 | -0.03509 |
| 7 | cost_aware | 6 | paired | -0.03817 | -0.03509 |
| 7 | diversity_selection | 6 | paired | -0.02841 | -0.02632 |
| 7 | dynamic_selection | 6 | paired | -0.03692 | -0.03509 |
| 7 | equal_weights | 6 | paired | -0.05550 | -0.05263 |
| 7 | exhaustive_selection | 6 | paired | -0.03752 | -0.03509 |
| 7 | forward_selection | 6 | paired | -0.03752 | -0.03509 |
| 7 | learned_weights | 6 | paired | -0.03817 | -0.03509 |
| 7 | stacking | 6 | paired | -0.03637 | -0.03509 |
| 7 | threshold | 6 | paired | -0.02841 | -0.02632 |
| 7 | top_k | 6 | paired | -0.03752 | -0.03509 |
| 8 | backward_elimination | 3 | paired | +0.54725 | +0.30702 |
| 8 | best_party | 3 | paired | +0.53822 | +0.29825 |
| 8 | cost_aware | 3 | paired | +0.53822 | +0.29825 |
| 8 | diversity_selection | 3 | paired | +0.55636 | +0.31579 |
| 8 | dynamic_selection | 3 | paired | +0.55513 | +0.31579 |
| 8 | equal_weights | 3 | paired | +0.56554 | +0.32456 |
| 8 | exhaustive_selection | 3 | paired | +0.54725 | +0.30702 |
| 8 | forward_selection | 3 | paired | +0.53822 | +0.29825 |
| 8 | learned_weights | 3 | paired | +0.54725 | +0.30702 |
| 8 | stacking | 3 | paired | +0.55577 | +0.31579 |
| 8 | threshold | 3 | paired | +0.56554 | +0.32456 |
| 8 | top_k | 3 | paired | +0.54725 | +0.30702 |
| 9 | – | 3 | paired | +0.51232 | +0.27193 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16662 | +0.08772 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.17276 | +0.09357 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16371 | +0.08480 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16618 | +0.08772 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16373 | +0.08480 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14553 | +0.06725 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16314 | +0.08480 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09054 | +0.01462 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16672 | +0.08772 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16658 | +0.08772 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16943 | +0.09064 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0115 | 0.0044 | – | 16384 | – |
| 2 | – | – | 0.9054 | – | backward_elimination 0.0070, best_party 0.0028, cost_aware 0.0045, diversity_selection 0.0143, dynamic_selection 0.0098, equal_weights 0.0143, exhaustive_selection 0.0070, forward_selection 0.0077, learned_weights 0.0169, stacking 0.0198, threshold 0.0196, top_k 0.0092 | 204800 | – |
| 3 | – | – | 0.0093 | 0.0030 | – | – | – |
| 4 | – | – | 0.0227 | 0.0026 | – | – | – |
| 5 | – | – | 0.0113 | 0.0043 | – | 24576 | – |
| 6 | – | – | 0.0245 | 0.0030 | – | – | – |
| 7 | – | – | 0.7962 | – | backward_elimination 0.0062, best_party 0.0057, cost_aware 0.0045, diversity_selection 0.0133, dynamic_selection 0.0112, equal_weights 0.0317, exhaustive_selection 0.0072, forward_selection 0.0063, learned_weights 0.0197, stacking 0.0184, threshold 0.0181, top_k 0.0130 | 20480 | – |
| 8 | – | – | 0.6131 | – | backward_elimination 0.0109, best_party 0.0044, cost_aware 0.0084, diversity_selection 0.0110, dynamic_selection 0.0106, equal_weights 0.0155, exhaustive_selection 0.0105, forward_selection 0.0041, learned_weights 0.0149, stacking 0.0182, threshold 0.0190, top_k 0.0086 | 20480 | – |
| 9 | – | – | 0.0119 | 0.0035 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
