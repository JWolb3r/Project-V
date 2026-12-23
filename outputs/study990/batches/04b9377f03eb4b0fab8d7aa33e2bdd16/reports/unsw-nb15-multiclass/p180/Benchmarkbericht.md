# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21550 | 0.61879 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24349 | 0.69725 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23848 | 0.68156 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24418 | 0.69936 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24418 | 0.69936 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23848 | 0.68156 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20009 | 0.60012 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20800 | 0.60950 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23848 | 0.68156 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23848 | 0.68156 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24422 | 0.69945 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35492 | 0.72737 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24418 | 0.69936 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24418 | 0.69936 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24349 | 0.69725 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24349 | 0.69725 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24349 | 0.69725 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24263 | 0.69607 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20928 | 0.62441 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22691 | 0.66184 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24263 | 0.69607 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24263 | 0.69607 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24400 | 0.69874 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34092 | 0.73126 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23976 | 0.69187 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24349 | 0.69725 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24418 | 0.69936 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20981 | 0.61153 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21550 | 0.61879 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21550 | 0.61879 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20089 | 0.59293 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19625 | 0.58984 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.18497 | 0.57089 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20981 | 0.61153 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20981 | 0.61153 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21038 | 0.60979 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.22823 | 0.65051 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20537 | 0.60612 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21550 | 0.61879 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.12083 | -0.11817 |
| 3 | – | 4 | paired | -0.02242 | -0.01901 |
| 6 | backward_elimination | 5 | paired | -0.00651 | -0.01941 |
| 6 | best_party | 5 | paired | -0.00081 | -0.00161 |
| 6 | cost_aware | 5 | paired | -0.00081 | -0.00161 |
| 6 | diversity_selection | 5 | paired | -0.00651 | -0.01941 |
| 6 | dynamic_selection | 5 | paired | -0.04490 | -0.10086 |
| 6 | equal_weights | 5 | paired | -0.03699 | -0.09148 |
| 6 | exhaustive_selection | 5 | paired | -0.00651 | -0.01941 |
| 6 | forward_selection | 5 | paired | -0.00651 | -0.01941 |
| 6 | learned_weights | 5 | paired | -0.00077 | -0.00152 |
| 6 | stacking | 5 | paired | +0.10993 | +0.02639 |
| 6 | threshold | 5 | paired | -0.00081 | -0.00161 |
| 6 | top_k | 5 | paired | -0.00081 | -0.00161 |
| 7 | backward_elimination | 4 | paired | -0.02242 | -0.01901 |
| 7 | best_party | 4 | paired | -0.02242 | -0.01901 |
| 7 | cost_aware | 4 | paired | -0.02242 | -0.01901 |
| 7 | diversity_selection | 4 | paired | -0.02328 | -0.02019 |
| 7 | dynamic_selection | 4 | paired | -0.05663 | -0.09185 |
| 7 | equal_weights | 4 | paired | -0.03900 | -0.05443 |
| 7 | exhaustive_selection | 4 | paired | -0.02328 | -0.02019 |
| 7 | forward_selection | 4 | paired | -0.02328 | -0.02019 |
| 7 | learned_weights | 4 | paired | -0.02191 | -0.01753 |
| 7 | stacking | 4 | paired | +0.07501 | +0.01499 |
| 7 | threshold | 4 | paired | -0.02615 | -0.02439 |
| 7 | top_k | 4 | paired | -0.02242 | -0.01901 |
| 8 | – | 5 | paired | -0.00081 | -0.00161 |
| 9 | backward_elimination | 1 | paired | -0.12652 | -0.12542 |
| 9 | best_party | 1 | paired | -0.12083 | -0.11817 |
| 9 | cost_aware | 1 | paired | -0.12083 | -0.11817 |
| 9 | diversity_selection | 1 | paired | -0.13544 | -0.14403 |
| 9 | dynamic_selection | 1 | paired | -0.14008 | -0.14711 |
| 9 | equal_weights | 1 | paired | -0.15136 | -0.16607 |
| 9 | exhaustive_selection | 1 | paired | -0.12652 | -0.12542 |
| 9 | forward_selection | 1 | paired | -0.12652 | -0.12542 |
| 9 | learned_weights | 1 | paired | -0.12595 | -0.12717 |
| 9 | stacking | 1 | paired | -0.10811 | -0.08645 |
| 9 | threshold | 1 | paired | -0.13096 | -0.13084 |
| 9 | top_k | 1 | paired | -0.12083 | -0.11817 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05210 | -0.05501 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04802 | -0.04626 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04802 | -0.04626 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04802 | -0.04626 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05264 | -0.05228 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08054 | -0.11327 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05508 | -0.06121 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05182 | -0.05462 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04954 | -0.04874 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.07578 | -0.10399 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02561 | -0.01502 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05210 | -0.05501 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04802 | -0.04626 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 177.2565 | 1.5873 | – | – | – |
| 2 | – | – | 0.0303 | 1.2928 | – | 2220032 | – |
| 3 | – | – | 0.0148 | 0.6572 | – | 3444736 | – |
| 4 | – | – | 119.9403 | 1.1095 | – | – | – |
| 5 | – | – | 131.3508 | 1.9963 | – | – | – |
| 6 | – | – | 434.8986 | – | backward_elimination 0.8125, best_party 0.5967, cost_aware 0.6067, diversity_selection 0.8091, dynamic_selection 1.4923, equal_weights 1.4200, exhaustive_selection 0.7938, forward_selection 0.7922, learned_weights 1.4119, stacking 1.4062, threshold 0.6176, top_k 0.6436 | 23711744 | – |
| 7 | – | – | 290.0546 | – | backward_elimination 0.6424, best_party 0.6230, cost_aware 0.5904, diversity_selection 0.7949, dynamic_selection 1.4663, equal_weights 1.4024, exhaustive_selection 0.8019, forward_selection 0.8079, learned_weights 1.4098, stacking 1.4212, threshold 0.7961, top_k 0.5948 | 22904832 | – |
| 8 | – | – | 0.0414 | 1.3148 | – | 3452928 | – |
| 9 | – | – | 369.1081 | – | backward_elimination 0.8112, best_party 0.6098, cost_aware 0.6325, diversity_selection 0.8353, dynamic_selection 1.5620, equal_weights 1.4052, exhaustive_selection 0.8033, forward_selection 0.7873, learned_weights 1.4005, stacking 1.4157, threshold 1.0046, top_k 0.5878 | 25665536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
