# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85443 | 0.99928 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88761 | 0.99942 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70188 | 0.99902 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91596 | 0.99960 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89218 | 0.99951 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90730 | 0.99956 |
| 5 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72990 | 0.99856 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87586 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74220 | 0.99910 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88877 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89988 | 0.99951 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87666 | 0.99940 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57377 | 0.99879 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88268 | 0.99947 |
| 8 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87666 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.05260 | -0.00026 |
| 4 | backward_elimination | 3 | paired | +0.00264 | -0.00002 |
| 4 | best_party | 3 | paired | -0.01705 | -0.00016 |
| 4 | cost_aware | 3 | paired | +0.00264 | -0.00002 |
| 4 | diversity_selection | 3 | paired | +0.00264 | -0.00002 |
| 4 | dynamic_selection | 3 | paired | -0.20277 | -0.00056 |
| 4 | equal_weights | 3 | paired | -0.03504 | -0.00012 |
| 4 | exhaustive_selection | 3 | paired | +0.00264 | -0.00002 |
| 4 | forward_selection | 3 | paired | +0.00264 | -0.00002 |
| 4 | learned_weights | 3 | paired | +0.01130 | +0.00002 |
| 4 | stacking | 3 | paired | -0.01247 | -0.00007 |
| 4 | threshold | 3 | paired | +0.00264 | -0.00002 |
| 4 | top_k | 3 | paired | +0.00264 | -0.00002 |
| 6 | – | 3 | paired | -0.17475 | -0.00102 |
| 7 | backward_elimination | 5 | paired | -0.03116 | -0.00009 |
| 7 | best_party | 5 | paired | -0.00715 | -0.00004 |
| 7 | cost_aware | 5 | paired | -0.00715 | -0.00004 |
| 7 | diversity_selection | 5 | paired | -0.00715 | -0.00004 |
| 7 | dynamic_selection | 5 | paired | -0.16483 | -0.00044 |
| 7 | equal_weights | 5 | paired | -0.05973 | -0.00018 |
| 7 | exhaustive_selection | 5 | paired | -0.00715 | -0.00004 |
| 7 | forward_selection | 5 | paired | -0.00715 | -0.00004 |
| 7 | learned_weights | 5 | paired | -0.00715 | -0.00004 |
| 7 | stacking | 5 | paired | -0.01826 | -0.00004 |
| 7 | threshold | 5 | paired | -0.00715 | -0.00004 |
| 7 | top_k | 5 | paired | -0.00715 | -0.00004 |
| 8 | backward_elimination | 2 | paired | +0.00053 | +0.00009 |
| 8 | best_party | 2 | paired | -0.00729 | +0.00002 |
| 8 | cost_aware | 2 | paired | +0.00053 | +0.00009 |
| 8 | diversity_selection | 2 | paired | +0.00053 | +0.00009 |
| 8 | dynamic_selection | 2 | paired | -0.31018 | -0.00060 |
| 8 | equal_weights | 2 | paired | -0.06270 | -0.00009 |
| 8 | exhaustive_selection | 2 | paired | +0.00053 | +0.00009 |
| 8 | forward_selection | 2 | paired | +0.00053 | +0.00009 |
| 8 | learned_weights | 2 | paired | -0.01005 | +0.00004 |
| 8 | stacking | 2 | paired | +0.00793 | +0.00014 |
| 8 | threshold | 2 | paired | -0.00127 | +0.00009 |
| 8 | top_k | 2 | paired | +0.00053 | +0.00009 |
| 9 | – | 2 | paired | -0.00729 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00193 | +0.00001 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00197 | +0.00001 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01050 | -0.00006 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00760 | +0.00001 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00933 | -0.00001 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05249 | -0.00013 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22593 | -0.00053 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07821 | -0.00042 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0520 | 0.2955 | – | 8667136 | – |
| 2 | – | – | 10.7349 | 0.2241 | – | – | – |
| 3 | – | – | 17.9982 | 0.3286 | – | – | – |
| 4 | – | – | 709.1881 | – | backward_elimination 0.1823, best_party 0.0915, cost_aware 0.1696, diversity_selection 0.1864, dynamic_selection 0.4368, equal_weights 0.3618, exhaustive_selection 0.1636, forward_selection 0.2009, learned_weights 0.3513, stacking 0.4017, threshold 0.1473, top_k 0.1525 | 9539584 | – |
| 5 | – | – | 34.2516 | 0.2130 | – | – | – |
| 6 | – | – | 0.0401 | 0.2422 | – | 7970816 | – |
| 7 | – | – | 628.1919 | – | backward_elimination 0.2267, best_party 0.1011, cost_aware 0.0827, diversity_selection 0.0830, dynamic_selection 0.4455, equal_weights 0.4346, exhaustive_selection 0.0957, forward_selection 0.0860, learned_weights 0.4510, stacking 0.4325, threshold 0.0912, top_k 0.0810 | 9822208 | – |
| 8 | – | – | 475.0220 | – | backward_elimination 0.1445, best_party 0.0877, cost_aware 0.1887, diversity_selection 0.1662, dynamic_selection 0.5098, equal_weights 0.4248, exhaustive_selection 0.2123, forward_selection 0.1846, learned_weights 0.4398, stacking 0.4060, threshold 0.2854, top_k 0.1968 | 9228288 | – |
| 9 | – | – | 0.0267 | 0.1746 | – | 6795264 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
