# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24095 | 0.56012 |
| 2 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 2 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45473 | 0.63898 |
| 2 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 2 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 2 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53413 | 0.70928 |
| 2 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40739 | 0.66298 |
| 2 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 2 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 2 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46628 | 0.65522 |
| 2 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63369 | 0.74418 |
| 2 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45473 | 0.63898 |
| 2 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51250 | 0.67607 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45473 | 0.63898 |
| 6 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27025 | 0.50800 |
| 6 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30090 | 0.59413 |
| 6 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30090 | 0.59413 |
| 6 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31327 | 0.61692 |
| 6 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30723 | 0.61086 |
| 6 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29386 | 0.59292 |
| 6 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48780 | 0.67801 |
| 6 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27025 | 0.50800 |
| 6 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30723 | 0.61086 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36855 | 0.53765 |
| 8 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46408 | 0.67776 |
| 8 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40762 | 0.65336 |
| 8 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41642 | 0.64633 |
| 8 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56462 | 0.71493 |
| 8 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 8 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46941 | 0.66443 |
| 9 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34221 | 0.60835 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.22459 | -0.12266 |
| 2 | backward_elimination | 4 | paired | -0.00614 | -0.03240 |
| 2 | best_party | 4 | paired | -0.06390 | -0.06949 |
| 2 | cost_aware | 4 | paired | -0.00614 | -0.03240 |
| 2 | diversity_selection | 4 | paired | -0.00614 | -0.03240 |
| 2 | dynamic_selection | 4 | paired | +0.01549 | +0.00081 |
| 2 | equal_weights | 4 | paired | -0.11125 | -0.04549 |
| 2 | exhaustive_selection | 4 | paired | -0.00614 | -0.03240 |
| 2 | forward_selection | 4 | paired | -0.00614 | -0.03240 |
| 2 | learned_weights | 4 | paired | -0.05236 | -0.05325 |
| 2 | stacking | 4 | paired | +0.11506 | +0.03571 |
| 2 | threshold | 4 | paired | -0.06390 | -0.06949 |
| 2 | top_k | 4 | paired | -0.00614 | -0.03240 |
| 5 | – | 4 | paired | -0.06390 | -0.06949 |
| 6 | backward_elimination | 3 | paired | -0.15831 | -0.07191 |
| 6 | best_party | 3 | paired | -0.19529 | -0.17477 |
| 6 | cost_aware | 3 | paired | -0.16464 | -0.08864 |
| 6 | diversity_selection | 3 | paired | -0.16464 | -0.08864 |
| 6 | dynamic_selection | 3 | paired | -0.15227 | -0.06585 |
| 6 | equal_weights | 3 | paired | -0.15831 | -0.07191 |
| 6 | exhaustive_selection | 3 | paired | -0.15831 | -0.07191 |
| 6 | forward_selection | 3 | paired | -0.15831 | -0.07191 |
| 6 | learned_weights | 3 | paired | -0.17168 | -0.08985 |
| 6 | stacking | 3 | paired | +0.02226 | -0.00477 |
| 6 | threshold | 3 | paired | -0.19529 | -0.17477 |
| 6 | top_k | 3 | paired | -0.15831 | -0.07191 |
| 8 | backward_elimination | 7 | paired | +0.42348 | +0.40393 |
| 8 | best_party | 7 | paired | +0.32262 | +0.27715 |
| 8 | cost_aware | 7 | paired | +0.42348 | +0.40393 |
| 8 | diversity_selection | 7 | paired | +0.42348 | +0.40393 |
| 8 | dynamic_selection | 7 | paired | +0.41815 | +0.41726 |
| 8 | equal_weights | 7 | paired | +0.36169 | +0.39286 |
| 8 | exhaustive_selection | 7 | paired | +0.42348 | +0.40393 |
| 8 | forward_selection | 7 | paired | +0.42348 | +0.40393 |
| 8 | learned_weights | 7 | paired | +0.37049 | +0.38583 |
| 8 | stacking | 7 | paired | +0.51869 | +0.45443 |
| 8 | threshold | 7 | paired | +0.42348 | +0.40393 |
| 8 | top_k | 7 | paired | +0.42348 | +0.40393 |
| 9 | – | 7 | paired | +0.29628 | +0.34785 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08423 | +0.09430 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08423 | +0.09430 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03071 | +0.09182 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.21867 | +0.16179 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04882 | +0.08091 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08634 | +0.09987 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00259 | +0.05190 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.09379 | +0.11740 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05476 | +0.05322 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02114 | +0.01096 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0611 | 0.0921 | – | 1572864 | – |
| 2 | – | – | 339.3151 | – | backward_elimination 0.1045, best_party 0.0518, cost_aware 0.1597, diversity_selection 0.1504, dynamic_selection 0.2226, equal_weights 0.1883, exhaustive_selection 0.0731, forward_selection 0.0788, learned_weights 0.3828, stacking 0.3314, threshold 0.0874, top_k 0.1516 | 11005952 | – |
| 3 | – | – | 88.1094 | 0.1366 | – | – | – |
| 4 | – | – | 80.2545 | 0.2341 | – | – | – |
| 5 | – | – | 0.0343 | 0.0756 | – | 1511424 | – |
| 6 | – | – | 345.8956 | – | backward_elimination 0.3241, best_party 0.0350, cost_aware 0.0739, diversity_selection 0.0691, dynamic_selection 0.1759, equal_weights 0.1892, exhaustive_selection 0.2432, forward_selection 0.1321, learned_weights 0.5029, stacking 0.5900, threshold 0.0865, top_k 0.5112 | 11964416 | – |
| 7 | – | – | 2.0392 | 0.1666 | – | – | – |
| 8 | – | – | 322.1292 | – | backward_elimination 0.1007, best_party 0.0608, cost_aware 0.1150, diversity_selection 0.2084, dynamic_selection 0.5139, equal_weights 0.3671, exhaustive_selection 0.0695, forward_selection 0.0696, learned_weights 0.1730, stacking 0.1662, threshold 0.2097, top_k 0.1796 | 11055104 | – |
| 9 | – | – | 0.0296 | 0.0920 | – | 1425408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
