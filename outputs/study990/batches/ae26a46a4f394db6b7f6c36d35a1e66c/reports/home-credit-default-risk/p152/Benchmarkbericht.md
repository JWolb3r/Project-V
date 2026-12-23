# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47994 | 0.91846 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48109 | 0.91768 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48231 | 0.91846 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47938 | 0.91929 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50173 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49774 | 0.91817 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49426 | 0.91823 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50173 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.51401 | 0.91439 |
| 5 | home-credit-default-risk | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91921 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.48927 | 0.91799 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49732 | 0.91550 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.02658 | +0.00172 |
| 1 | best_party | 6 | paired | -0.02658 | +0.00172 |
| 1 | cost_aware | 6 | paired | -0.02658 | +0.00172 |
| 1 | diversity_selection | 6 | paired | -0.02658 | +0.00172 |
| 1 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 1 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 1 | exhaustive_selection | 6 | paired | -0.02658 | +0.00172 |
| 1 | forward_selection | 6 | paired | -0.02658 | +0.00172 |
| 1 | learned_weights | 6 | paired | -0.02870 | +0.00332 |
| 1 | stacking | 6 | paired | -0.02773 | +0.00250 |
| 1 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 1 | top_k | 6 | paired | -0.02658 | +0.00172 |
| 3 | – | 8 | paired | -0.02375 | +0.00026 |
| 4 | backward_elimination | 8 | paired | +0.00796 | -0.00380 |
| 4 | best_party | 8 | paired | +0.00796 | -0.00380 |
| 4 | cost_aware | 8 | paired | +0.00796 | -0.00380 |
| 4 | diversity_selection | 8 | paired | +0.00796 | -0.00380 |
| 4 | dynamic_selection | 8 | paired | -0.02668 | +0.00109 |
| 4 | equal_weights | 8 | paired | -0.00432 | -0.00072 |
| 4 | exhaustive_selection | 8 | paired | +0.00796 | -0.00380 |
| 4 | forward_selection | 8 | paired | +0.00796 | -0.00380 |
| 4 | learned_weights | 8 | paired | -0.00831 | -0.00003 |
| 4 | stacking | 8 | paired | -0.01179 | +0.00003 |
| 4 | threshold | 8 | paired | -0.00432 | -0.00072 |
| 4 | top_k | 8 | paired | +0.00796 | -0.00380 |
| 5 | – | 6 | paired | -0.02870 | +0.00332 |
| 7 | – | 2 | paired | -0.02908 | +0.00184 |
| 9 | backward_elimination | 2 | paired | -0.01073 | -0.00193 |
| 9 | best_party | 2 | paired | -0.01073 | -0.00193 |
| 9 | cost_aware | 2 | paired | -0.01073 | -0.00193 |
| 9 | diversity_selection | 2 | paired | -0.01073 | -0.00193 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02910 | +0.00179 |
| 9 | exhaustive_selection | 2 | paired | -0.01073 | -0.00193 |
| 9 | forward_selection | 2 | paired | -0.01073 | -0.00193 |
| 9 | learned_weights | 2 | paired | -0.02910 | +0.00177 |
| 9 | stacking | 2 | paired | -0.01878 | +0.00055 |
| 9 | threshold | 2 | paired | -0.02910 | +0.00179 |
| 9 | top_k | 2 | paired | -0.01073 | -0.00193 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01943 | +0.00103 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02204 | +0.00169 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02071 | +0.00146 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00978 | -0.00134 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02815 | +0.00208 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02071 | +0.00146 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02718 | +0.00180 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 405.1800 | – | backward_elimination 0.9898, best_party 0.8352, cost_aware 0.4953, diversity_selection 0.4798, dynamic_selection 1.0822, equal_weights 0.9480, exhaustive_selection 0.4206, forward_selection 0.3854, learned_weights 1.1815, stacking 1.2463, threshold 1.0237, top_k 1.0291 | 34693120 | – |
| 2 | – | – | 461.3941 | 1.3706 | – | – | – |
| 3 | – | – | 0.1543 | 0.8413 | – | 7372800 | – |
| 4 | – | – | 789.9556 | – | backward_elimination 0.8679, best_party 0.7459, cost_aware 0.6259, diversity_selection 0.6898, dynamic_selection 1.1801, equal_weights 1.1390, exhaustive_selection 0.4908, forward_selection 0.6176, learned_weights 1.3437, stacking 1.6500, threshold 1.1488, top_k 0.6906 | 34492416 | – |
| 5 | – | – | 0.1778 | 1.0504 | – | 7376896 | – |
| 6 | – | – | 455.2196 | 1.3661 | – | – | – |
| 7 | – | – | 0.2931 | 1.0290 | – | 7401472 | – |
| 8 | – | – | 532.5442 | 1.3289 | – | – | – |
| 9 | – | – | 453.2636 | – | backward_elimination 1.0220, best_party 0.6099, cost_aware 0.6807, diversity_selection 0.6965, dynamic_selection 1.2665, equal_weights 1.3111, exhaustive_selection 0.6756, forward_selection 0.7624, learned_weights 0.9669, stacking 1.5130, threshold 2.0575, top_k 0.5452 | 23490560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
