# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 1 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49413 | 0.64235 |
| 1 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 1 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 1 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55136 | 0.74075 |
| 1 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42997 | 0.72400 |
| 1 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 1 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 1 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37305 | 0.70738 |
| 1 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.69899 | 0.77414 |
| 1 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49413 | 0.64235 |
| 1 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53952 | 0.70676 |
| 2 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.37667 | 0.64729 |
| 3 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.45883 | 0.64318 |
| 3 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51895 | 0.74233 |
| 3 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43259 | 0.72624 |
| 3 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.39174 | 0.70650 |
| 3 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67996 | 0.76952 |
| 3 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 3 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 5 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 6 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 7 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43955 | 0.69091 |
| 7 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43955 | 0.69091 |
| 7 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49629 | 0.75287 |
| 7 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42183 | 0.72910 |
| 7 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44712 | 0.72519 |
| 7 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.67363 | 0.77560 |
| 7 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.44829 | 0.74513 |
| 8 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.42339 | 0.66886 |
| 9 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.43121 | 0.62427 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.11310 | -0.07170 |
| 1 | best_party | 6 | paired | -0.15849 | -0.13612 |
| 1 | cost_aware | 6 | paired | -0.11310 | -0.07170 |
| 1 | diversity_selection | 6 | paired | -0.11310 | -0.07170 |
| 1 | dynamic_selection | 6 | paired | -0.10126 | -0.03772 |
| 1 | equal_weights | 6 | paired | -0.22265 | -0.05447 |
| 1 | exhaustive_selection | 6 | paired | -0.11310 | -0.07170 |
| 1 | forward_selection | 6 | paired | -0.11310 | -0.07170 |
| 1 | learned_weights | 6 | paired | -0.27957 | -0.07108 |
| 1 | stacking | 6 | paired | +0.04637 | -0.00433 |
| 1 | threshold | 6 | paired | -0.15849 | -0.13612 |
| 1 | top_k | 6 | paired | -0.11310 | -0.07170 |
| 2 | – | 6 | paired | -0.27595 | -0.13118 |
| 3 | backward_elimination | 4 | paired | -0.15527 | -0.08659 |
| 3 | best_party | 4 | paired | -0.19151 | -0.14197 |
| 3 | cost_aware | 4 | paired | -0.15527 | -0.08659 |
| 3 | diversity_selection | 4 | paired | -0.15527 | -0.08659 |
| 3 | dynamic_selection | 4 | paired | -0.13139 | -0.04281 |
| 3 | equal_weights | 4 | paired | -0.21775 | -0.05891 |
| 3 | exhaustive_selection | 4 | paired | -0.15527 | -0.08659 |
| 3 | forward_selection | 4 | paired | -0.15527 | -0.08659 |
| 3 | learned_weights | 4 | paired | -0.25860 | -0.07864 |
| 3 | stacking | 4 | paired | +0.02962 | -0.01563 |
| 3 | threshold | 4 | paired | -0.15527 | -0.08659 |
| 3 | top_k | 4 | paired | -0.15527 | -0.08659 |
| 7 | backward_elimination | 5 | paired | -0.20219 | -0.03732 |
| 7 | best_party | 5 | paired | -0.21094 | -0.09154 |
| 7 | cost_aware | 5 | paired | -0.21094 | -0.09154 |
| 7 | diversity_selection | 5 | paired | -0.20219 | -0.03732 |
| 7 | dynamic_selection | 5 | paired | -0.15420 | -0.02958 |
| 7 | equal_weights | 5 | paired | -0.22865 | -0.05335 |
| 7 | exhaustive_selection | 5 | paired | -0.20219 | -0.03732 |
| 7 | forward_selection | 5 | paired | -0.20219 | -0.03732 |
| 7 | learned_weights | 5 | paired | -0.20336 | -0.05726 |
| 7 | stacking | 5 | paired | +0.02314 | -0.00685 |
| 7 | threshold | 5 | paired | -0.20219 | -0.03732 |
| 7 | top_k | 5 | paired | -0.20219 | -0.03732 |
| 8 | – | 5 | paired | -0.22709 | -0.11359 |
| 9 | – | 4 | paired | -0.21913 | -0.16087 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | +0.03305 | -0.00894 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.24072 | -0.13521 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15977 | -0.08328 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.24718 | -0.06899 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.22302 | -0.05557 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.12895 | -0.03670 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.17198 | -0.08668 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.18698 | -0.12321 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.15685 | -0.06520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 53.9703 | – | backward_elimination 1.7096, best_party 0.8409, cost_aware 1.6512, diversity_selection 1.7029, dynamic_selection 2.2898, equal_weights 2.2106, exhaustive_selection 1.7299, forward_selection 1.8941, learned_weights 2.2657, stacking 2.4139, threshold 0.8861, top_k 1.7495 | – | – |
| 2 | – | – | 0.1372 | 0.9337 | – | – | – |
| 3 | – | – | 61.5623 | – | backward_elimination 1.9299, best_party 1.0040, cost_aware 1.8161, diversity_selection 1.5856, dynamic_selection 2.2753, equal_weights 2.2863, exhaustive_selection 1.5753, forward_selection 1.6300, learned_weights 2.3728, stacking 2.7732, threshold 1.8197, top_k 1.6325 | – | – |
| 4 | – | – | 31.3968 | 1.4331 | – | – | – |
| 5 | – | – | 31.0188 | 1.2776 | – | – | – |
| 6 | – | – | 31.9725 | 1.1178 | – | – | – |
| 7 | – | – | 58.5017 | – | backward_elimination 1.7155, best_party 0.7813, cost_aware 0.7566, diversity_selection 1.8981, dynamic_selection 2.3312, equal_weights 2.4234, exhaustive_selection 1.6423, forward_selection 1.6335, learned_weights 2.8171, stacking 2.6860, threshold 1.7109, top_k 1.5837 | – | – |
| 8 | – | – | 0.1215 | 1.0000 | – | – | – |
| 9 | – | – | 0.1248 | 0.8762 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
