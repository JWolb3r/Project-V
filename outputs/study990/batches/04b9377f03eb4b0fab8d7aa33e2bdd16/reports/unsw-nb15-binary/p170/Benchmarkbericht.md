# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79879 | 0.80912 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88543 | 0.89469 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88383 | 0.89276 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88543 | 0.89469 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88499 | 0.89361 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88856 | 0.89729 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 2 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88432 | 0.89307 |
| 3 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86609 | 0.87547 |
| 4 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 5 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86767 | 0.87696 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.86609 | 0.87547 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87648 | 0.88550 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87660 | 0.88572 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87005 | 0.87900 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87969 | 0.88880 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87648 | 0.88550 |
| 6 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88092 | 0.89028 |
| 7 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85473 | 0.86430 |
| 8 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80556 | 0.81927 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89747 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.89551 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88798 | 0.89747 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88357 | 0.89258 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88787 | 0.89687 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |
| 9 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88645 | 0.89548 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00491 | +0.00506 |
| 2 | best_party | 1 | paired | -0.08063 | -0.07888 |
| 2 | cost_aware | 1 | paired | +0.00491 | +0.00506 |
| 2 | diversity_selection | 1 | paired | +0.00601 | +0.00668 |
| 2 | dynamic_selection | 1 | paired | +0.00442 | +0.00476 |
| 2 | equal_weights | 1 | paired | +0.00601 | +0.00668 |
| 2 | exhaustive_selection | 1 | paired | +0.00491 | +0.00506 |
| 2 | forward_selection | 1 | paired | +0.00491 | +0.00506 |
| 2 | learned_weights | 1 | paired | +0.00557 | +0.00561 |
| 2 | stacking | 1 | paired | +0.00914 | +0.00928 |
| 2 | threshold | 1 | paired | +0.00491 | +0.00506 |
| 2 | top_k | 1 | paired | +0.00491 | +0.00506 |
| 3 | – | 8 | paired | -0.00694 | -0.00598 |
| 5 | – | 1 | paired | -0.01175 | -0.01104 |
| 6 | backward_elimination | 8 | paired | +0.00789 | +0.00883 |
| 6 | best_party | 8 | paired | -0.00694 | -0.00598 |
| 6 | cost_aware | 8 | paired | +0.00344 | +0.00405 |
| 6 | diversity_selection | 8 | paired | +0.00789 | +0.00883 |
| 6 | dynamic_selection | 8 | paired | +0.00357 | +0.00427 |
| 6 | equal_weights | 8 | paired | +0.00789 | +0.00883 |
| 6 | exhaustive_selection | 8 | paired | +0.00789 | +0.00883 |
| 6 | forward_selection | 8 | paired | +0.00789 | +0.00883 |
| 6 | learned_weights | 8 | paired | -0.00298 | -0.00245 |
| 6 | stacking | 8 | paired | +0.00665 | +0.00735 |
| 6 | threshold | 8 | paired | +0.00344 | +0.00405 |
| 6 | top_k | 8 | paired | +0.00789 | +0.00883 |
| 7 | – | 4 | paired | -0.02221 | -0.02119 |
| 9 | backward_elimination | 4 | paired | +0.00951 | +0.00999 |
| 9 | best_party | 4 | paired | -0.07138 | -0.06622 |
| 9 | cost_aware | 4 | paired | +0.00951 | +0.00999 |
| 9 | diversity_selection | 4 | paired | +0.01104 | +0.01198 |
| 9 | dynamic_selection | 4 | paired | +0.00939 | +0.01001 |
| 9 | equal_weights | 4 | paired | +0.01104 | +0.01198 |
| 9 | exhaustive_selection | 4 | paired | +0.00951 | +0.00999 |
| 9 | forward_selection | 4 | paired | +0.00951 | +0.00999 |
| 9 | learned_weights | 4 | paired | +0.00663 | +0.00708 |
| 9 | stacking | 4 | paired | +0.01093 | +0.01138 |
| 9 | threshold | 4 | paired | +0.00951 | +0.00999 |
| 9 | top_k | 4 | paired | +0.00951 | +0.00999 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00595 | +0.00637 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00891 | +0.00934 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00307 | +0.00341 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05298 | -0.05036 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00831 | +0.00916 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00743 | +0.00796 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00579 | +0.00635 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00831 | +0.00916 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00743 | +0.00796 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00595 | +0.00637 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01363 | -0.01274 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00743 | +0.00796 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00743 | +0.00796 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 163.0283 | 2.3371 | – | – | – |
| 2 | – | – | 259.6256 | – | backward_elimination 3.5828, best_party 1.1400, cost_aware 2.2562, diversity_selection 3.7543, dynamic_selection 2.7280, equal_weights 2.9631, exhaustive_selection 2.8384, forward_selection 2.4046, learned_weights 3.2294, stacking 3.5398, threshold 1.9794, top_k 1.8980 | 25161728 | – |
| 3 | – | – | 0.0717 | 1.7594 | – | 3465216 | – |
| 4 | – | – | 164.8154 | 2.6347 | – | – | – |
| 5 | – | – | 0.0491 | 1.9457 | – | 2830336 | – |
| 6 | – | – | 278.4680 | – | backward_elimination 2.2292, best_party 1.3375, cost_aware 2.5634, diversity_selection 2.6724, dynamic_selection 2.8406, equal_weights 3.4705, exhaustive_selection 2.9379, forward_selection 2.8138, learned_weights 2.8609, stacking 2.7292, threshold 2.4202, top_k 3.2433 | 27320320 | – |
| 7 | – | – | 0.0814 | 1.9525 | – | 2850816 | – |
| 8 | – | – | 163.4900 | 1.8259 | – | – | – |
| 9 | – | – | 282.6982 | – | backward_elimination 2.0601, best_party 0.6368, cost_aware 2.0061, diversity_selection 4.2604, dynamic_selection 1.9670, equal_weights 3.8068, exhaustive_selection 1.8761, forward_selection 1.5843, learned_weights 2.4986, stacking 3.1637, threshold 1.5048, top_k 1.3120 | 23842816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
