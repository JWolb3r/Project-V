# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23498 | 0.68566 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13563 | 0.48334 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25886 | 0.69861 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24861 | 0.71007 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24878 | 0.71058 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26698 | 0.71882 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33542 | 0.73538 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 4 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26719 | 0.71891 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04841 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25204 | 0.69434 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.28792 | -0.41758 |
| 3 | backward_elimination | 8 | paired | +0.00705 | -0.00664 |
| 3 | best_party | 8 | paired | +0.00705 | -0.00664 |
| 3 | cost_aware | 8 | paired | +0.00705 | -0.00664 |
| 3 | diversity_selection | 8 | paired | +0.00705 | -0.00664 |
| 3 | dynamic_selection | 8 | paired | -0.01001 | -0.01532 |
| 3 | equal_weights | 8 | paired | -0.10936 | -0.21764 |
| 3 | exhaustive_selection | 8 | paired | +0.00705 | -0.00664 |
| 3 | forward_selection | 8 | paired | +0.00705 | -0.00664 |
| 3 | learned_weights | 8 | paired | +0.00705 | -0.00664 |
| 3 | stacking | 8 | paired | +0.01387 | -0.00237 |
| 3 | threshold | 8 | paired | +0.00705 | -0.00664 |
| 3 | top_k | 8 | paired | +0.00705 | -0.00664 |
| 4 | backward_elimination | 1 | paired | -0.06914 | -0.01804 |
| 4 | best_party | 1 | paired | -0.06914 | -0.01804 |
| 4 | cost_aware | 1 | paired | -0.06914 | -0.01804 |
| 4 | diversity_selection | 1 | paired | -0.06914 | -0.01804 |
| 4 | dynamic_selection | 1 | paired | -0.08772 | -0.02688 |
| 4 | equal_weights | 1 | paired | -0.08755 | -0.02638 |
| 4 | exhaustive_selection | 1 | paired | -0.06914 | -0.01804 |
| 4 | forward_selection | 1 | paired | -0.06914 | -0.01804 |
| 4 | learned_weights | 1 | paired | -0.06935 | -0.01814 |
| 4 | stacking | 1 | paired | -0.00091 | -0.00158 |
| 4 | threshold | 1 | paired | -0.06914 | -0.01804 |
| 4 | top_k | 1 | paired | -0.06914 | -0.01804 |
| 5 | backward_elimination | 6 | paired | -0.21749 | -0.39688 |
| 5 | best_party | 6 | paired | -0.21749 | -0.39688 |
| 5 | cost_aware | 6 | paired | -0.21749 | -0.39688 |
| 5 | diversity_selection | 6 | paired | -0.21749 | -0.39688 |
| 5 | dynamic_selection | 6 | paired | -0.21749 | -0.39688 |
| 5 | equal_weights | 6 | paired | -0.21749 | -0.39688 |
| 5 | exhaustive_selection | 6 | paired | -0.21749 | -0.39688 |
| 5 | forward_selection | 6 | paired | -0.21749 | -0.39688 |
| 5 | learned_weights | 6 | paired | -0.21749 | -0.39688 |
| 5 | stacking | 6 | paired | -0.21749 | -0.39688 |
| 5 | threshold | 6 | paired | -0.21749 | -0.39688 |
| 5 | top_k | 6 | paired | -0.21749 | -0.39688 |
| 7 | – | 6 | paired | -0.21749 | -0.39688 |
| 9 | – | 8 | paired | +0.00705 | -0.00664 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10507 | -0.14636 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09327 | -0.14055 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06818 | -0.13361 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16612 | -0.27370 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13813 | -0.21364 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09319 | -0.14052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 186.0625 | 1.8812 | – | – | – |
| 2 | – | – | 0.1649 | 1.6135 | – | 3457024 | – |
| 3 | – | – | 149.3462 | – | backward_elimination 1.4098, best_party 1.3746, cost_aware 1.3738, diversity_selection 1.3155, dynamic_selection 2.5917, equal_weights 2.7497, exhaustive_selection 1.3615, forward_selection 1.4388, learned_weights 2.6155, stacking 2.6235, threshold 1.5035, top_k 1.4969 | 24571904 | – |
| 4 | – | – | 155.7990 | – | backward_elimination 1.3815, best_party 1.3778, cost_aware 1.4499, diversity_selection 1.4367, dynamic_selection 2.5486, equal_weights 2.5261, exhaustive_selection 1.4488, forward_selection 1.3421, learned_weights 2.4141, stacking 2.4870, threshold 1.4090, top_k 1.4711 | 25960448 | – |
| 5 | – | – | 9.5861 | – | backward_elimination 1.2026, best_party 1.1224, cost_aware 1.1825, diversity_selection 1.2526, dynamic_selection 2.4524, equal_weights 2.6291, exhaustive_selection 1.2529, forward_selection 1.2275, learned_weights 2.5522, stacking 2.7533, threshold 2.5302, top_k 1.2614 | 24256512 | – |
| 6 | – | – | 151.3279 | 1.6054 | – | – | – |
| 7 | – | – | 0.0409 | 1.3507 | – | 4014080 | – |
| 8 | – | – | 180.9508 | 2.6457 | – | – | – |
| 9 | – | – | 0.1161 | 2.1612 | – | 3600384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
