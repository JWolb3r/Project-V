# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47913 | 0.91914 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49687 | 0.91826 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48805 | 0.91826 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49780 | 0.91865 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48163 | 0.91882 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47913 | 0.91914 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49374 | 0.91874 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48620 | 0.91740 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.02870 | +0.00332 |
| 3 | – | 2 | paired | -0.02908 | +0.00184 |
| 5 | backward_elimination | 6 | paired | -0.02692 | +0.00094 |
| 5 | best_party | 6 | paired | -0.01801 | +0.00007 |
| 5 | cost_aware | 6 | paired | -0.01801 | +0.00007 |
| 5 | diversity_selection | 6 | paired | -0.01801 | +0.00007 |
| 5 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 5 | equal_weights | 6 | paired | -0.02708 | +0.00107 |
| 5 | exhaustive_selection | 6 | paired | -0.01801 | +0.00007 |
| 5 | forward_selection | 6 | paired | -0.01801 | +0.00007 |
| 5 | learned_weights | 6 | paired | -0.02689 | +0.00104 |
| 5 | stacking | 6 | paired | -0.00918 | +0.00007 |
| 5 | threshold | 6 | paired | -0.02708 | +0.00107 |
| 5 | top_k | 6 | paired | -0.01801 | +0.00007 |
| 7 | backward_elimination | 4 | paired | -0.02870 | +0.00332 |
| 7 | best_party | 4 | paired | -0.02604 | +0.00286 |
| 7 | cost_aware | 4 | paired | -0.02604 | +0.00286 |
| 7 | diversity_selection | 4 | paired | -0.02604 | +0.00286 |
| 7 | dynamic_selection | 4 | paired | -0.02870 | +0.00332 |
| 7 | equal_weights | 4 | paired | -0.02870 | +0.00332 |
| 7 | exhaustive_selection | 4 | paired | -0.02604 | +0.00286 |
| 7 | forward_selection | 4 | paired | -0.02604 | +0.00286 |
| 7 | learned_weights | 4 | paired | -0.02870 | +0.00332 |
| 7 | stacking | 4 | paired | -0.00987 | +0.00270 |
| 7 | threshold | 4 | paired | -0.02870 | +0.00332 |
| 7 | top_k | 4 | paired | -0.02604 | +0.00286 |
| 8 | – | 6 | paired | -0.02692 | +0.00094 |
| 9 | backward_elimination | 2 | paired | -0.02185 | -0.00003 |
| 9 | best_party | 2 | paired | -0.02185 | -0.00003 |
| 9 | cost_aware | 2 | paired | -0.02185 | -0.00003 |
| 9 | diversity_selection | 2 | paired | -0.02185 | -0.00003 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 2 | paired | -0.02185 | -0.00003 |
| 9 | forward_selection | 2 | paired | -0.02185 | -0.00003 |
| 9 | learned_weights | 2 | paired | -0.02908 | +0.00184 |
| 9 | stacking | 2 | paired | -0.01431 | +0.00130 |
| 9 | threshold | 2 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 2 | paired | -0.02185 | -0.00003 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01112 | +0.00135 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02582 | +0.00141 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02823 | +0.00203 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02822 | +0.00206 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02197 | +0.00096 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1022 | 0.6487 | – | 8048640 | – |
| 2 | – | – | 561.2472 | 1.4143 | – | – | – |
| 3 | – | – | 0.1374 | 0.9481 | – | 8409088 | – |
| 4 | – | – | 546.7971 | 1.4729 | – | – | – |
| 5 | – | – | 1413.0296 | – | backward_elimination 0.5168, best_party 0.3514, cost_aware 0.3039, diversity_selection 0.3085, dynamic_selection 2.0689, equal_weights 2.2994, exhaustive_selection 0.4446, forward_selection 0.4356, learned_weights 2.0449, stacking 2.0165, threshold 1.8117, top_k 0.3441 | 35692544 | – |
| 6 | – | – | 598.7216 | 2.0872 | – | – | – |
| 7 | – | – | 1233.9872 | – | backward_elimination 0.4125, best_party 0.3144, cost_aware 0.4537, diversity_selection 0.4712, dynamic_selection 1.9438, equal_weights 1.7257, exhaustive_selection 0.4690, forward_selection 0.3492, learned_weights 2.0469, stacking 2.0225, threshold 1.7459, top_k 0.4472 | 30269440 | – |
| 8 | – | – | 0.1580 | 0.8870 | – | 7688192 | – |
| 9 | – | – | 1158.4244 | – | backward_elimination 0.4048, best_party 0.3458, cost_aware 0.4758, diversity_selection 0.3708, dynamic_selection 1.6694, equal_weights 2.0503, exhaustive_selection 0.4242, forward_selection 0.3629, learned_weights 1.8719, stacking 1.5765, threshold 1.6243, top_k 0.4483 | 24776704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
