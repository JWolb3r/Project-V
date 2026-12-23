# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 2 | otto-group | neural_network | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52746 | 0.70483 |
| 2 | otto-group | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50348 | 0.66282 |
| 2 | otto-group | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50348 | 0.66282 |
| 2 | otto-group | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52746 | 0.70483 |
| 2 | otto-group | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50933 | 0.70742 |
| 2 | otto-group | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51587 | 0.71420 |
| 2 | otto-group | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52746 | 0.70483 |
| 2 | otto-group | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52746 | 0.70483 |
| 2 | otto-group | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52927 | 0.70661 |
| 2 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61455 | 0.73497 |
| 2 | otto-group | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50348 | 0.66282 |
| 2 | otto-group | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52147 | 0.70394 |
| 3 | otto-group | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42744 | 0.62944 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23800 | 0.54080 |
| 6 | otto-group | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.22800 | 0.55010 |
| 7 | otto-group | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51102 | 0.68883 |
| 7 | otto-group | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49981 | 0.64124 |
| 7 | otto-group | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49981 | 0.64124 |
| 7 | otto-group | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51102 | 0.68883 |
| 7 | otto-group | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49912 | 0.68180 |
| 7 | otto-group | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50121 | 0.69271 |
| 7 | otto-group | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51102 | 0.68883 |
| 7 | otto-group | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51102 | 0.68883 |
| 7 | otto-group | neural_network | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51139 | 0.67914 |
| 7 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55707 | 0.72237 |
| 7 | otto-group | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49981 | 0.64124 |
| 7 | otto-group | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50274 | 0.67542 |
| 8 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38324 | 0.60932 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48956 | 0.68091 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48551 | 0.68544 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49719 | 0.68382 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56140 | 0.72018 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38324 | 0.60932 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49460 | 0.68253 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.48153 | +0.44433 |
| 2 | best_party | 8 | paired | +0.45755 | +0.40231 |
| 2 | cost_aware | 8 | paired | +0.45755 | +0.40231 |
| 2 | diversity_selection | 8 | paired | +0.48153 | +0.44433 |
| 2 | dynamic_selection | 8 | paired | +0.46340 | +0.44691 |
| 2 | equal_weights | 8 | paired | +0.46994 | +0.45370 |
| 2 | exhaustive_selection | 8 | paired | +0.48153 | +0.44433 |
| 2 | forward_selection | 8 | paired | +0.48153 | +0.44433 |
| 2 | learned_weights | 8 | paired | +0.48334 | +0.44611 |
| 2 | stacking | 8 | paired | +0.56862 | +0.47447 |
| 2 | threshold | 8 | paired | +0.45755 | +0.40231 |
| 2 | top_k | 8 | paired | +0.47554 | +0.44344 |
| 3 | – | 8 | paired | +0.38151 | +0.36894 |
| 5 | – | 1 | paired | -0.22754 | -0.14197 |
| 6 | – | 4 | paired | -0.29063 | -0.15837 |
| 7 | backward_elimination | 1 | paired | +0.04548 | +0.00606 |
| 7 | best_party | 1 | paired | +0.03427 | -0.04153 |
| 7 | cost_aware | 1 | paired | +0.03427 | -0.04153 |
| 7 | diversity_selection | 1 | paired | +0.04548 | +0.00606 |
| 7 | dynamic_selection | 1 | paired | +0.03358 | -0.00097 |
| 7 | equal_weights | 1 | paired | +0.03567 | +0.00994 |
| 7 | exhaustive_selection | 1 | paired | +0.04548 | +0.00606 |
| 7 | forward_selection | 1 | paired | +0.04548 | +0.00606 |
| 7 | learned_weights | 1 | paired | +0.04585 | -0.00364 |
| 7 | stacking | 1 | paired | +0.09153 | +0.03959 |
| 7 | threshold | 1 | paired | +0.03427 | -0.04153 |
| 7 | top_k | 1 | paired | +0.03720 | -0.00735 |
| 9 | backward_elimination | 4 | paired | -0.02404 | -0.02594 |
| 9 | best_party | 4 | paired | -0.13540 | -0.09914 |
| 9 | cost_aware | 4 | paired | -0.02404 | -0.02594 |
| 9 | diversity_selection | 4 | paired | -0.02404 | -0.02594 |
| 9 | dynamic_selection | 4 | paired | -0.02908 | -0.02755 |
| 9 | equal_weights | 4 | paired | -0.03313 | -0.02303 |
| 9 | exhaustive_selection | 4 | paired | -0.02404 | -0.02594 |
| 9 | forward_selection | 4 | paired | -0.02404 | -0.02594 |
| 9 | learned_weights | 4 | paired | -0.02145 | -0.02464 |
| 9 | stacking | 4 | paired | +0.04276 | +0.01172 |
| 9 | threshold | 4 | paired | -0.13540 | -0.09914 |
| 9 | top_k | 4 | paired | -0.02404 | -0.02594 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16766 | +0.14148 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15593 | +0.11161 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.11881 | +0.08721 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16290 | +0.13672 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04556 | +0.02287 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16766 | +0.14148 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16766 | +0.14148 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16766 | +0.14148 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15597 | +0.13946 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16925 | +0.13927 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15749 | +0.14687 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.11881 | +0.08721 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.23430 | +0.17526 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 77.7371 | 0.1950 | – | – | – |
| 2 | – | – | 220.5474 | – | backward_elimination 0.0947, best_party 0.0444, cost_aware 0.0436, diversity_selection 0.0753, dynamic_selection 0.1127, equal_weights 0.2261, exhaustive_selection 0.2265, forward_selection 0.2457, learned_weights 0.1395, stacking 0.2156, threshold 0.1374, top_k 0.2326 | 10670080 | – |
| 3 | – | – | 0.0330 | 0.1274 | – | 1368064 | – |
| 4 | – | – | 83.3575 | 0.1547 | – | – | – |
| 5 | – | – | 0.0275 | 0.0968 | – | 1515520 | – |
| 6 | – | – | 0.0356 | 0.0796 | – | 1519616 | – |
| 7 | – | – | 195.2468 | – | backward_elimination 0.1232, best_party 0.0468, cost_aware 0.0605, diversity_selection 0.2263, dynamic_selection 0.2273, equal_weights 0.2154, exhaustive_selection 0.1681, forward_selection 0.1242, learned_weights 0.2187, stacking 0.1270, threshold 0.0472, top_k 0.0835 | 12292096 | – |
| 8 | – | – | 1.4978 | 0.1770 | – | – | – |
| 9 | – | – | 212.8409 | – | backward_elimination 0.0950, best_party 0.0612, cost_aware 0.1158, diversity_selection 0.3225, dynamic_selection 0.3353, equal_weights 0.2265, exhaustive_selection 0.1404, forward_selection 0.1448, learned_weights 0.2205, stacking 0.2049, threshold 0.0619, top_k 0.1144 | 10932224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
