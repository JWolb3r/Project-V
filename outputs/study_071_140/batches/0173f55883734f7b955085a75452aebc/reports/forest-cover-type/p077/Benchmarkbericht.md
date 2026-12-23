# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42339 | 0.66886 |
| 2 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43121 | 0.62427 |
| 3 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 3 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49413 | 0.64235 |
| 3 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 3 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 3 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55136 | 0.74075 |
| 3 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42997 | 0.72400 |
| 3 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 3 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 3 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37305 | 0.70738 |
| 3 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69899 | 0.77414 |
| 3 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49413 | 0.64235 |
| 3 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53952 | 0.70676 |
| 4 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.45883 | 0.64318 |
| 4 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51895 | 0.74233 |
| 4 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43259 | 0.72624 |
| 4 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.39174 | 0.70650 |
| 4 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67996 | 0.76952 |
| 4 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 4 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49507 | 0.69855 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43955 | 0.69091 |
| 7 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.43955 | 0.69091 |
| 7 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49629 | 0.75287 |
| 7 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42183 | 0.72910 |
| 7 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44712 | 0.72519 |
| 7 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67363 | 0.77560 |
| 7 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 7 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.44829 | 0.74513 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.37667 | 0.64729 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.22709 | -0.11359 |
| 2 | – | 5 | paired | -0.21913 | -0.16087 |
| 3 | backward_elimination | 8 | paired | -0.11310 | -0.07170 |
| 3 | best_party | 8 | paired | -0.15849 | -0.13612 |
| 3 | cost_aware | 8 | paired | -0.11310 | -0.07170 |
| 3 | diversity_selection | 8 | paired | -0.11310 | -0.07170 |
| 3 | dynamic_selection | 8 | paired | -0.10126 | -0.03772 |
| 3 | equal_weights | 8 | paired | -0.22265 | -0.05447 |
| 3 | exhaustive_selection | 8 | paired | -0.11310 | -0.07170 |
| 3 | forward_selection | 8 | paired | -0.11310 | -0.07170 |
| 3 | learned_weights | 8 | paired | -0.27957 | -0.07108 |
| 3 | stacking | 8 | paired | +0.04637 | -0.00433 |
| 3 | threshold | 8 | paired | -0.15849 | -0.13612 |
| 3 | top_k | 8 | paired | -0.11310 | -0.07170 |
| 4 | backward_elimination | 5 | paired | -0.15527 | -0.08659 |
| 4 | best_party | 5 | paired | -0.19151 | -0.14197 |
| 4 | cost_aware | 5 | paired | -0.15527 | -0.08659 |
| 4 | diversity_selection | 5 | paired | -0.15527 | -0.08659 |
| 4 | dynamic_selection | 5 | paired | -0.13139 | -0.04281 |
| 4 | equal_weights | 5 | paired | -0.21775 | -0.05891 |
| 4 | exhaustive_selection | 5 | paired | -0.15527 | -0.08659 |
| 4 | forward_selection | 5 | paired | -0.15527 | -0.08659 |
| 4 | learned_weights | 5 | paired | -0.25860 | -0.07864 |
| 4 | stacking | 5 | paired | +0.02962 | -0.01563 |
| 4 | threshold | 5 | paired | -0.15527 | -0.08659 |
| 4 | top_k | 5 | paired | -0.15527 | -0.08659 |
| 7 | backward_elimination | 6 | paired | -0.20219 | -0.03732 |
| 7 | best_party | 6 | paired | -0.21094 | -0.09154 |
| 7 | cost_aware | 6 | paired | -0.21094 | -0.09154 |
| 7 | diversity_selection | 6 | paired | -0.20219 | -0.03732 |
| 7 | dynamic_selection | 6 | paired | -0.15420 | -0.02958 |
| 7 | equal_weights | 6 | paired | -0.22865 | -0.05335 |
| 7 | exhaustive_selection | 6 | paired | -0.20219 | -0.03732 |
| 7 | forward_selection | 6 | paired | -0.20219 | -0.03732 |
| 7 | learned_weights | 6 | paired | -0.20336 | -0.05726 |
| 7 | stacking | 6 | paired | +0.02314 | -0.00685 |
| 7 | threshold | 6 | paired | -0.20219 | -0.03732 |
| 7 | top_k | 6 | paired | -0.20219 | -0.03732 |
| 9 | – | 8 | paired | -0.27595 | -0.13118 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12895 | -0.03670 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15977 | -0.08328 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.24718 | -0.06899 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.24072 | -0.13521 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.18698 | -0.12321 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15685 | -0.06520 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.17198 | -0.08668 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22302 | -0.05557 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03305 | -0.00894 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.15685 | -0.06520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1226 | 1.0397 | – | – | – |
| 2 | – | – | 0.1621 | 0.9300 | – | – | – |
| 3 | – | – | 54.1698 | – | backward_elimination 1.6552, best_party 0.8308, cost_aware 1.6100, diversity_selection 1.7714, dynamic_selection 2.3357, equal_weights 2.2530, exhaustive_selection 1.7277, forward_selection 1.6670, learned_weights 2.1951, stacking 2.3489, threshold 1.0247, top_k 1.6320 | – | – |
| 4 | – | – | 63.4218 | – | backward_elimination 1.7083, best_party 0.9323, cost_aware 1.6457, diversity_selection 1.7020, dynamic_selection 2.7310, equal_weights 2.6243, exhaustive_selection 1.5608, forward_selection 1.5604, learned_weights 2.2872, stacking 2.2964, threshold 1.6451, top_k 1.6615 | – | – |
| 5 | – | – | 31.4883 | 1.1831 | – | – | – |
| 6 | – | – | 29.9494 | 1.1615 | – | – | – |
| 7 | – | – | 58.9381 | – | backward_elimination 1.9821, best_party 0.8688, cost_aware 0.7166, diversity_selection 1.7433, dynamic_selection 2.5623, equal_weights 2.4918, exhaustive_selection 1.8786, forward_selection 1.5891, learned_weights 2.3630, stacking 2.3999, threshold 1.6232, top_k 1.8139 | – | – |
| 8 | – | – | 31.4187 | 1.2408 | – | – | – |
| 9 | – | – | 0.1239 | 0.9944 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
