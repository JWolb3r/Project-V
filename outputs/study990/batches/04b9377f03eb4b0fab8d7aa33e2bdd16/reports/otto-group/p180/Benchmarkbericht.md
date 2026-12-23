# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 2 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36855 | 0.53765 |
| 2 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46408 | 0.67776 |
| 2 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40762 | 0.65336 |
| 2 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41642 | 0.64633 |
| 2 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56462 | 0.71493 |
| 2 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 2 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46941 | 0.66443 |
| 3 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24095 | 0.56012 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45473 | 0.63898 |
| 6 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27025 | 0.50800 |
| 6 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30090 | 0.59413 |
| 6 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30090 | 0.59413 |
| 6 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31327 | 0.61692 |
| 6 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29386 | 0.59292 |
| 6 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48780 | 0.67801 |
| 6 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27025 | 0.50800 |
| 6 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30723 | 0.61086 |
| 7 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34221 | 0.60835 |
| 8 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45473 | 0.63898 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53413 | 0.70928 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40739 | 0.66298 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46628 | 0.65522 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63369 | 0.74418 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45473 | 0.63898 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51250 | 0.67607 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.42348 | +0.40393 |
| 2 | best_party | 8 | paired | +0.32262 | +0.27715 |
| 2 | cost_aware | 8 | paired | +0.42348 | +0.40393 |
| 2 | diversity_selection | 8 | paired | +0.42348 | +0.40393 |
| 2 | dynamic_selection | 8 | paired | +0.41815 | +0.41726 |
| 2 | equal_weights | 8 | paired | +0.36169 | +0.39286 |
| 2 | exhaustive_selection | 8 | paired | +0.42348 | +0.40393 |
| 2 | forward_selection | 8 | paired | +0.42348 | +0.40393 |
| 2 | learned_weights | 8 | paired | +0.37049 | +0.38583 |
| 2 | stacking | 8 | paired | +0.51869 | +0.45443 |
| 2 | threshold | 8 | paired | +0.42348 | +0.40393 |
| 2 | top_k | 8 | paired | +0.42348 | +0.40393 |
| 3 | – | 1 | paired | -0.22459 | -0.12266 |
| 5 | – | 4 | paired | -0.06390 | -0.06949 |
| 6 | backward_elimination | 1 | paired | -0.15831 | -0.07191 |
| 6 | best_party | 1 | paired | -0.19529 | -0.17477 |
| 6 | cost_aware | 1 | paired | -0.16464 | -0.08864 |
| 6 | diversity_selection | 1 | paired | -0.16464 | -0.08864 |
| 6 | dynamic_selection | 1 | paired | -0.15227 | -0.06585 |
| 6 | equal_weights | 1 | paired | -0.15831 | -0.07191 |
| 6 | exhaustive_selection | 1 | paired | -0.15831 | -0.07191 |
| 6 | forward_selection | 1 | paired | -0.15831 | -0.07191 |
| 6 | learned_weights | 1 | paired | -0.17168 | -0.08985 |
| 6 | stacking | 1 | paired | +0.02226 | -0.00477 |
| 6 | threshold | 1 | paired | -0.19529 | -0.17477 |
| 6 | top_k | 1 | paired | -0.15831 | -0.07191 |
| 7 | – | 8 | paired | +0.29628 | +0.34785 |
| 9 | backward_elimination | 4 | paired | -0.00614 | -0.03240 |
| 9 | best_party | 4 | paired | -0.06390 | -0.06949 |
| 9 | cost_aware | 4 | paired | -0.00614 | -0.03240 |
| 9 | diversity_selection | 4 | paired | -0.00614 | -0.03240 |
| 9 | dynamic_selection | 4 | paired | +0.01549 | +0.00081 |
| 9 | equal_weights | 4 | paired | -0.11125 | -0.04549 |
| 9 | exhaustive_selection | 4 | paired | -0.00614 | -0.03240 |
| 9 | forward_selection | 4 | paired | -0.00614 | -0.03240 |
| 9 | learned_weights | 4 | paired | -0.05236 | -0.05325 |
| 9 | stacking | 4 | paired | +0.11506 | +0.03571 |
| 9 | threshold | 4 | paired | -0.06390 | -0.06949 |
| 9 | top_k | 4 | paired | -0.00614 | -0.03240 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08423 | +0.09430 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09379 | +0.11740 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03071 | +0.09182 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.05476 | +0.05322 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.21867 | +0.16179 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08423 | +0.09430 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00259 | +0.05190 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02114 | +0.01096 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04882 | +0.08091 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 81.9838 | 0.2422 | – | – | – |
| 2 | – | – | 334.2011 | – | backward_elimination 0.0896, best_party 0.0477, cost_aware 0.0921, diversity_selection 0.1917, dynamic_selection 0.2303, equal_weights 0.1622, exhaustive_selection 0.0709, forward_selection 0.1012, learned_weights 0.6047, stacking 0.2226, threshold 0.0703, top_k 0.0696 | 11124736 | – |
| 3 | – | – | 0.0263 | 0.0948 | – | 1306624 | – |
| 4 | – | – | 80.4742 | 0.1381 | – | – | – |
| 5 | – | – | 0.0300 | 0.1024 | – | 1548288 | – |
| 6 | – | – | 345.3124 | – | backward_elimination 0.1906, best_party 0.0640, cost_aware 0.1215, diversity_selection 0.0667, dynamic_selection 0.1691, equal_weights 0.2432, exhaustive_selection 0.3128, forward_selection 0.4887, learned_weights 0.2809, stacking 0.1591, threshold 0.0374, top_k 0.1580 | 12038144 | – |
| 7 | – | – | 0.0337 | 0.0830 | – | 1425408 | – |
| 8 | – | – | 2.0159 | 0.1926 | – | – | – |
| 9 | – | – | 328.1561 | – | backward_elimination 0.0704, best_party 0.0374, cost_aware 0.0695, diversity_selection 0.0643, dynamic_selection 0.2912, equal_weights 0.4618, exhaustive_selection 0.2145, forward_selection 0.2127, learned_weights 0.5229, stacking 0.5286, threshold 0.0321, top_k 0.0616 | 10993664 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
