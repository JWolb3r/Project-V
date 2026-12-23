# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48412 | 0.91919 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49824 | 0.91770 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50593 | 0.91680 |
| 3 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48122 | 0.91813 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48178 | 0.91804 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 5 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48351 | 0.91737 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48035 | 0.91851 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48046 | 0.91888 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49757 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49041 | 0.91846 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00174 | +0.00085 |
| 2 | best_party | 6 | paired | -0.00174 | +0.00085 |
| 2 | cost_aware | 6 | paired | -0.00174 | +0.00085 |
| 2 | diversity_selection | 6 | paired | -0.00174 | +0.00085 |
| 2 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 2 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 2 | exhaustive_selection | 6 | paired | -0.00174 | +0.00085 |
| 2 | forward_selection | 6 | paired | -0.00174 | +0.00085 |
| 2 | learned_weights | 6 | paired | -0.02355 | +0.00324 |
| 2 | stacking | 6 | paired | -0.00943 | +0.00174 |
| 2 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 2 | top_k | 6 | paired | -0.00174 | +0.00085 |
| 3 | – | 1 | paired | -0.01764 | +0.00102 |
| 4 | backward_elimination | 8 | paired | -0.02255 | -0.00083 |
| 4 | best_party | 8 | paired | -0.02255 | -0.00083 |
| 4 | cost_aware | 8 | paired | -0.02255 | -0.00083 |
| 4 | diversity_selection | 8 | paired | -0.02255 | -0.00083 |
| 4 | dynamic_selection | 8 | paired | -0.02708 | +0.00107 |
| 4 | equal_weights | 8 | paired | -0.02708 | +0.00107 |
| 4 | exhaustive_selection | 8 | paired | -0.02255 | -0.00083 |
| 4 | forward_selection | 8 | paired | -0.02255 | -0.00083 |
| 4 | learned_weights | 8 | paired | -0.02483 | -0.00007 |
| 4 | stacking | 8 | paired | -0.02427 | -0.00016 |
| 4 | threshold | 8 | paired | -0.02708 | +0.00107 |
| 4 | top_k | 8 | paired | -0.02255 | -0.00083 |
| 5 | – | 6 | paired | -0.02870 | +0.00332 |
| 7 | – | 8 | paired | -0.02255 | -0.00083 |
| 9 | backward_elimination | 1 | paired | -0.02770 | +0.00107 |
| 9 | best_party | 1 | paired | -0.01764 | +0.00102 |
| 9 | cost_aware | 1 | paired | -0.01764 | +0.00102 |
| 9 | diversity_selection | 1 | paired | -0.01764 | +0.00102 |
| 9 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 1 | paired | -0.01764 | +0.00102 |
| 9 | forward_selection | 1 | paired | -0.01764 | +0.00102 |
| 9 | learned_weights | 1 | paired | -0.02759 | +0.00145 |
| 9 | stacking | 1 | paired | -0.01048 | +0.00076 |
| 9 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 1 | paired | -0.01764 | +0.00102 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02533 | +0.00154 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02296 | +0.00117 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01733 | +0.00036 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01473 | +0.00078 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | +0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 550.2377 | 1.2419 | – | – | – |
| 2 | – | – | 631.6248 | – | backward_elimination 0.6650, best_party 0.7994, cost_aware 0.9759, diversity_selection 0.9069, dynamic_selection 1.5452, equal_weights 1.1994, exhaustive_selection 0.5722, forward_selection 0.8972, learned_weights 1.2937, stacking 1.7242, threshold 1.9816, top_k 0.5944 | 35168256 | – |
| 3 | – | – | 0.1799 | 0.7972 | – | 7278592 | – |
| 4 | – | – | 326.3659 | – | backward_elimination 0.3263, best_party 0.3842, cost_aware 0.4288, diversity_selection 0.4751, dynamic_selection 1.7646, equal_weights 1.1501, exhaustive_selection 0.3671, forward_selection 0.3810, learned_weights 1.1035, stacking 1.7931, threshold 1.9694, top_k 0.2497 | 34570240 | – |
| 5 | – | – | 0.1228 | 0.7927 | – | 7761920 | – |
| 6 | – | – | 478.6025 | 1.2334 | – | – | – |
| 7 | – | – | 0.1350 | 0.6611 | – | 7372800 | – |
| 8 | – | – | 610.5267 | 1.7486 | – | – | – |
| 9 | – | – | 640.8090 | – | backward_elimination 0.5491, best_party 0.3926, cost_aware 0.5281, diversity_selection 0.2798, dynamic_selection 1.1552, equal_weights 1.2261, exhaustive_selection 0.2811, forward_selection 0.4065, learned_weights 1.5288, stacking 1.4911, threshold 1.1669, top_k 0.4599 | 23851008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
