# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.61736 | 0.99886 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85468 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86412 | 0.99933 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73447 | 0.99909 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83019 | 0.99933 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86871 | 0.99944 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86493 | 0.99940 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88919 | 0.99949 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86427 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85552 | 0.99925 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85552 | 0.99925 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77864 | 0.99919 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.84943 | 0.99935 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89989 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70221 | 0.99840 |
| 9 | credit-card-fraud | neural_network | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85552 | 0.99925 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01983 | -0.00005 |
| 2 | backward_elimination | 4 | paired | -0.02927 | -0.00002 |
| 2 | best_party | 4 | paired | -0.01983 | -0.00005 |
| 2 | cost_aware | 4 | paired | -0.01983 | -0.00005 |
| 2 | diversity_selection | 4 | paired | -0.01983 | -0.00005 |
| 2 | dynamic_selection | 4 | paired | -0.26659 | -0.00053 |
| 2 | equal_weights | 4 | paired | -0.09169 | -0.00016 |
| 2 | exhaustive_selection | 4 | paired | -0.02927 | -0.00002 |
| 2 | forward_selection | 4 | paired | -0.01983 | -0.00005 |
| 2 | learned_weights | 4 | paired | -0.01983 | -0.00005 |
| 2 | stacking | 4 | paired | -0.04498 | -0.00004 |
| 2 | threshold | 4 | paired | -0.01983 | -0.00005 |
| 2 | top_k | 4 | paired | -0.01983 | -0.00005 |
| 3 | backward_elimination | 5 | paired | -0.00019 | -0.00002 |
| 3 | best_party | 5 | paired | -0.01547 | -0.00009 |
| 3 | cost_aware | 5 | paired | -0.01547 | -0.00009 |
| 3 | diversity_selection | 5 | paired | -0.01547 | -0.00009 |
| 3 | dynamic_selection | 5 | paired | -0.17019 | -0.00049 |
| 3 | equal_weights | 5 | paired | -0.07447 | -0.00025 |
| 3 | exhaustive_selection | 5 | paired | -0.00019 | -0.00002 |
| 3 | forward_selection | 5 | paired | -0.01547 | -0.00009 |
| 3 | learned_weights | 5 | paired | -0.01547 | -0.00009 |
| 3 | stacking | 5 | paired | -0.03594 | -0.00014 |
| 3 | threshold | 5 | paired | -0.03973 | -0.00018 |
| 3 | top_k | 5 | paired | -0.01547 | -0.00009 |
| 6 | backward_elimination | 7 | paired | -0.04276 | -0.00011 |
| 6 | best_party | 7 | paired | -0.05151 | -0.00030 |
| 6 | cost_aware | 7 | paired | -0.05151 | -0.00030 |
| 6 | diversity_selection | 7 | paired | -0.00714 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | -0.12838 | -0.00035 |
| 6 | equal_weights | 7 | paired | -0.05936 | -0.00016 |
| 6 | exhaustive_selection | 7 | paired | -0.00714 | +0.00000 |
| 6 | forward_selection | 7 | paired | -0.00714 | +0.00000 |
| 6 | learned_weights | 7 | paired | -0.05760 | -0.00019 |
| 6 | stacking | 7 | paired | -0.02191 | -0.00004 |
| 6 | threshold | 7 | paired | -0.00714 | +0.00000 |
| 6 | top_k | 7 | paired | -0.00714 | +0.00000 |
| 8 | – | 5 | paired | -0.20244 | -0.00118 |
| 9 | – | 7 | paired | -0.05151 | -0.00030 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02223 | -0.00008 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01220 | -0.00001 |
| neural_network | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09126 | -0.00051 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07517 | -0.00019 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02894 | -0.00015 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18839 | -0.00046 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |
| neural_network | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02894 | -0.00015 |
| neural_network | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03428 | -0.00007 |
| neural_network | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01415 | -0.00005 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03097 | -0.00011 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02407 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0252 | 0.1690 | – | 8855552 | – |
| 2 | – | – | 625.2310 | – | backward_elimination 0.2378, best_party 0.0869, cost_aware 0.0814, diversity_selection 0.0890, dynamic_selection 0.4656, equal_weights 0.4681, exhaustive_selection 0.2270, forward_selection 0.0960, learned_weights 0.4037, stacking 0.4289, threshold 0.0950, top_k 0.0907 | 9412608 | – |
| 3 | – | – | 518.0960 | – | backward_elimination 0.2241, best_party 0.0722, cost_aware 0.0797, diversity_selection 0.0993, dynamic_selection 0.3942, equal_weights 0.3760, exhaustive_selection 0.2250, forward_selection 0.0916, learned_weights 0.4318, stacking 0.3539, threshold 0.1746, top_k 0.1000 | 10018816 | – |
| 4 | – | – | 9.2649 | 0.1931 | – | – | – |
| 5 | – | – | 16.1834 | 0.2727 | – | – | – |
| 6 | – | – | 860.1736 | – | backward_elimination 0.2173, best_party 0.0717, cost_aware 0.1027, diversity_selection 0.1415, dynamic_selection 0.3791, equal_weights 0.3905, exhaustive_selection 0.1535, forward_selection 0.1839, learned_weights 0.3995, stacking 0.4185, threshold 0.1912, top_k 0.2194 | 9523200 | – |
| 7 | – | – | 41.9075 | 0.3410 | – | – | – |
| 8 | – | – | 0.0426 | 0.3102 | – | 7847936 | – |
| 9 | – | – | 0.0426 | 0.2132 | – | 6615040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
