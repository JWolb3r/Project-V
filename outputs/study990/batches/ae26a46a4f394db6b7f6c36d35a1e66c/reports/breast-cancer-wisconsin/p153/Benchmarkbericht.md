# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 1 | breast-cancer-wisconsin | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 2 | breast-cancer-wisconsin | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 3 | breast-cancer-wisconsin | neural_network | 123 | central | identity / 1 | 0.38710 | 0.63158 |
| 4 | breast-cancer-wisconsin | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88573 | 0.89474 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92597 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.92597 | 0.92982 |
| 5 | breast-cancer-wisconsin | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91636 | 0.92105 |
| 6 | breast-cancer-wisconsin | neural_network | 42 | central | identity / 1 | 0.98115 | 0.98246 |
| 7 | breast-cancer-wisconsin | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38710 | 0.63158 |
| 8 | breast-cancer-wisconsin | neural_network | 456 | central | identity / 1 | 0.97186 | 0.97368 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.95213 | 0.95614 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |
| 9 | breast-cancer-wisconsin | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.94223 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.59405 | -0.35088 |
| 1 | best_party | 6 | paired | -0.59405 | -0.35088 |
| 1 | cost_aware | 6 | paired | -0.59405 | -0.35088 |
| 1 | diversity_selection | 6 | paired | -0.59405 | -0.35088 |
| 1 | dynamic_selection | 6 | paired | -0.59405 | -0.35088 |
| 1 | equal_weights | 6 | paired | -0.59405 | -0.35088 |
| 1 | exhaustive_selection | 6 | paired | -0.59405 | -0.35088 |
| 1 | forward_selection | 6 | paired | -0.59405 | -0.35088 |
| 1 | learned_weights | 6 | paired | -0.59405 | -0.35088 |
| 1 | stacking | 6 | paired | -0.59405 | -0.35088 |
| 1 | threshold | 6 | paired | -0.59405 | -0.35088 |
| 1 | top_k | 6 | paired | -0.59405 | -0.35088 |
| 2 | – | 6 | paired | -0.59405 | -0.35088 |
| 4 | – | 3 | paired | +0.52926 | +0.28947 |
| 5 | backward_elimination | 3 | paired | +0.52926 | +0.28947 |
| 5 | best_party | 3 | paired | +0.52926 | +0.28947 |
| 5 | cost_aware | 3 | paired | +0.52926 | +0.28947 |
| 5 | diversity_selection | 3 | paired | +0.52926 | +0.28947 |
| 5 | dynamic_selection | 3 | paired | +0.49864 | +0.26316 |
| 5 | equal_weights | 3 | paired | +0.53888 | +0.29825 |
| 5 | exhaustive_selection | 3 | paired | +0.52926 | +0.28947 |
| 5 | forward_selection | 3 | paired | +0.52926 | +0.28947 |
| 5 | learned_weights | 3 | paired | +0.52926 | +0.28947 |
| 5 | stacking | 3 | paired | +0.52926 | +0.28947 |
| 5 | threshold | 3 | paired | +0.53888 | +0.29825 |
| 5 | top_k | 3 | paired | +0.52926 | +0.28947 |
| 7 | – | 8 | paired | -0.58477 | -0.34211 |
| 9 | backward_elimination | 8 | paired | -0.02963 | -0.02632 |
| 9 | best_party | 8 | paired | -0.02963 | -0.02632 |
| 9 | cost_aware | 8 | paired | -0.02963 | -0.02632 |
| 9 | diversity_selection | 8 | paired | -0.02963 | -0.02632 |
| 9 | dynamic_selection | 8 | paired | -0.02963 | -0.02632 |
| 9 | equal_weights | 8 | paired | -0.02963 | -0.02632 |
| 9 | exhaustive_selection | 8 | paired | -0.02963 | -0.02632 |
| 9 | forward_selection | 8 | paired | -0.02963 | -0.02632 |
| 9 | learned_weights | 8 | paired | -0.02963 | -0.02632 |
| 9 | stacking | 8 | paired | -0.01973 | -0.01754 |
| 9 | threshold | 8 | paired | -0.02963 | -0.02632 |
| 9 | top_k | 8 | paired | -0.02963 | -0.02632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02827 | -0.02632 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.21652 | -0.13450 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02817 | -0.02632 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02827 | -0.02632 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04168 | -0.03801 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03147 | -0.02924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0660 | – | backward_elimination 0.0037, best_party 0.0027, cost_aware 0.0029, diversity_selection 0.0030, dynamic_selection 0.0143, equal_weights 0.0046, exhaustive_selection 0.0032, forward_selection 0.0048, learned_weights 0.0105, stacking 0.0129, threshold 0.0049, top_k 0.0035 | 204800 | – |
| 2 | – | – | 0.0120 | 0.0038 | – | 24576 | – |
| 3 | – | – | 0.0094 | 0.0034 | – | – | – |
| 4 | – | – | 0.0096 | 0.0044 | – | 16384 | – |
| 5 | – | – | 0.1471 | – | backward_elimination 0.0049, best_party 0.0064, cost_aware 0.0029, diversity_selection 0.0047, dynamic_selection 0.0077, equal_weights 0.0053, exhaustive_selection 0.0028, forward_selection 0.0151, learned_weights 0.0045, stacking 0.0432, threshold 0.0086, top_k 0.0044 | 20480 | – |
| 6 | – | – | 0.0264 | 0.0034 | – | – | – |
| 7 | – | – | 0.0114 | 0.0046 | – | 12288 | – |
| 8 | – | – | 0.0245 | 0.0034 | – | – | – |
| 9 | – | – | 0.1758 | – | backward_elimination 0.0056, best_party 0.0086, cost_aware 0.0042, diversity_selection 0.0130, dynamic_selection 0.0078, equal_weights 0.0095, exhaustive_selection 0.0130, forward_selection 0.0126, learned_weights 0.0052, stacking 0.0052, threshold 0.0032, top_k 0.0090 | 102400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
