# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49558 | 0.91865 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50915 | 0.91809 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |
| 3 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47976 | 0.91922 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47915 | 0.91919 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48074 | 0.91916 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50430 | 0.91825 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49559 | 0.91869 |
| 9 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51187 | 0.91800 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01046 | +0.00049 |
| 2 | backward_elimination | 6 | paired | +0.00420 | +0.00205 |
| 2 | best_party | 6 | paired | +0.00420 | +0.00205 |
| 2 | cost_aware | 6 | paired | +0.00420 | +0.00205 |
| 2 | diversity_selection | 6 | paired | +0.00420 | +0.00205 |
| 2 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 2 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 2 | exhaustive_selection | 6 | paired | +0.00420 | +0.00205 |
| 2 | forward_selection | 6 | paired | +0.00420 | +0.00205 |
| 2 | learned_weights | 6 | paired | -0.01209 | +0.00270 |
| 2 | stacking | 6 | paired | +0.00148 | +0.00213 |
| 2 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 2 | top_k | 6 | paired | +0.00420 | +0.00205 |
| 4 | – | 3 | paired | -0.02908 | +0.00184 |
| 5 | backward_elimination | 3 | paired | -0.02908 | +0.00184 |
| 5 | best_party | 3 | paired | -0.02890 | +0.00176 |
| 5 | cost_aware | 3 | paired | -0.02890 | +0.00176 |
| 5 | diversity_selection | 3 | paired | -0.02890 | +0.00176 |
| 5 | dynamic_selection | 3 | paired | -0.02908 | +0.00184 |
| 5 | equal_weights | 3 | paired | -0.02908 | +0.00184 |
| 5 | exhaustive_selection | 3 | paired | -0.02890 | +0.00176 |
| 5 | forward_selection | 3 | paired | -0.02890 | +0.00176 |
| 5 | learned_weights | 3 | paired | -0.02908 | +0.00184 |
| 5 | stacking | 3 | paired | -0.02829 | +0.00179 |
| 5 | threshold | 3 | paired | -0.02908 | +0.00184 |
| 5 | top_k | 3 | paired | -0.02890 | +0.00176 |
| 8 | backward_elimination | 7 | paired | -0.01046 | +0.00049 |
| 8 | best_party | 7 | paired | -0.01046 | +0.00049 |
| 8 | cost_aware | 7 | paired | -0.01046 | +0.00049 |
| 8 | diversity_selection | 7 | paired | -0.01046 | +0.00049 |
| 8 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 8 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 8 | exhaustive_selection | 7 | paired | -0.01046 | +0.00049 |
| 8 | forward_selection | 7 | paired | -0.01046 | +0.00049 |
| 8 | learned_weights | 7 | paired | -0.02531 | +0.00096 |
| 8 | stacking | 7 | paired | -0.00175 | +0.00005 |
| 8 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 8 | top_k | 7 | paired | -0.01046 | +0.00049 |
| 9 | – | 6 | paired | +0.00420 | +0.00205 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00952 | +0.00132 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01178 | +0.00146 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02216 | +0.00183 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01178 | +0.00146 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01172 | +0.00143 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1593 | 0.9400 | – | 8155136 | – |
| 2 | – | – | 957.8319 | – | backward_elimination 0.4422, best_party 0.7484, cost_aware 0.6802, diversity_selection 0.9527, dynamic_selection 1.6289, equal_weights 1.6988, exhaustive_selection 0.3721, forward_selection 0.5060, learned_weights 2.3302, stacking 1.8446, threshold 2.0512, top_k 0.5316 | 36732928 | – |
| 3 | – | – | 553.3891 | 1.6117 | – | – | – |
| 4 | – | – | 0.1630 | 0.7855 | – | 7372800 | – |
| 5 | – | – | 1227.2436 | – | backward_elimination 0.6907, best_party 0.4613, cost_aware 0.2801, diversity_selection 0.1996, dynamic_selection 2.2162, equal_weights 2.7456, exhaustive_selection 0.2266, forward_selection 0.2921, learned_weights 1.5036, stacking 1.4490, threshold 1.9092, top_k 0.3365 | 18452480 | – |
| 6 | – | – | 539.9860 | 1.2573 | – | – | – |
| 7 | – | – | 511.9586 | 1.1624 | – | – | – |
| 8 | – | – | 1019.6646 | – | backward_elimination 0.9046, best_party 0.4893, cost_aware 0.5083, diversity_selection 0.4512, dynamic_selection 1.9013, equal_weights 1.3273, exhaustive_selection 0.6828, forward_selection 0.7921, learned_weights 2.0306, stacking 1.9301, threshold 1.9869, top_k 0.6552 | 36032512 | – |
| 9 | – | – | 0.1114 | 0.8915 | – | 5767168 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
