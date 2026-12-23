# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87471 | 0.88430 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87460 | 0.88363 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87471 | 0.88430 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85408 | 0.86254 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87359 | 0.88261 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88070 | 0.88981 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87460 | 0.88363 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87359 | 0.88261 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87359 | 0.88261 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88486 | 0.89373 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88822 | 0.89731 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87359 | 0.88261 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87359 | 0.88261 |
| 5 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84951 | 0.85820 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87720 | 0.88762 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86817 | 0.87843 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87928 | 0.88858 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 6 | unsw-nb15-binary | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |
| 7 | unsw-nb15-binary | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87416 | 0.88309 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88987 | 0.90078 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88131 | 0.89221 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88248 | 0.89161 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87416 | 0.88309 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87228 | 0.88112 |
| 9 | unsw-nb15-binary | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87252 | 0.88172 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.00882 | +0.00931 |
| 4 | backward_elimination | 5 | paired | +0.00871 | +0.00864 |
| 4 | best_party | 5 | paired | +0.00882 | +0.00931 |
| 4 | cost_aware | 5 | paired | -0.01181 | -0.01244 |
| 4 | diversity_selection | 5 | paired | +0.00770 | +0.00763 |
| 4 | dynamic_selection | 5 | paired | +0.01481 | +0.01483 |
| 4 | equal_weights | 5 | paired | +0.00871 | +0.00864 |
| 4 | exhaustive_selection | 5 | paired | +0.00770 | +0.00763 |
| 4 | forward_selection | 5 | paired | +0.00770 | +0.00763 |
| 4 | learned_weights | 5 | paired | +0.01897 | +0.01874 |
| 4 | stacking | 5 | paired | +0.02232 | +0.02232 |
| 4 | threshold | 5 | paired | +0.00770 | +0.00763 |
| 4 | top_k | 5 | paired | +0.00770 | +0.00763 |
| 6 | backward_elimination | 3 | paired | +0.00686 | +0.00694 |
| 6 | best_party | 3 | paired | +0.00686 | +0.00694 |
| 6 | cost_aware | 3 | paired | +0.00686 | +0.00694 |
| 6 | diversity_selection | 3 | paired | -0.01615 | -0.01658 |
| 6 | dynamic_selection | 3 | paired | +0.01154 | +0.01285 |
| 6 | equal_weights | 3 | paired | +0.00251 | +0.00366 |
| 6 | exhaustive_selection | 3 | paired | +0.00686 | +0.00694 |
| 6 | forward_selection | 3 | paired | +0.00686 | +0.00694 |
| 6 | learned_weights | 3 | paired | +0.00686 | +0.00694 |
| 6 | stacking | 3 | paired | +0.01362 | +0.01381 |
| 6 | threshold | 3 | paired | +0.00686 | +0.00694 |
| 6 | top_k | 3 | paired | +0.00686 | +0.00694 |
| 7 | – | 2 | paired | +0.00718 | +0.00691 |
| 8 | backward_elimination | 2 | paired | +0.00718 | +0.00691 |
| 8 | best_party | 2 | paired | +0.00718 | +0.00691 |
| 8 | cost_aware | 2 | paired | +0.00718 | +0.00691 |
| 8 | diversity_selection | 2 | paired | +0.00906 | +0.00888 |
| 8 | dynamic_selection | 2 | paired | +0.02477 | +0.02657 |
| 8 | equal_weights | 2 | paired | +0.01621 | +0.01800 |
| 8 | exhaustive_selection | 2 | paired | +0.00718 | +0.00691 |
| 8 | forward_selection | 2 | paired | +0.00718 | +0.00691 |
| 8 | learned_weights | 2 | paired | +0.00718 | +0.00691 |
| 8 | stacking | 2 | paired | +0.01738 | +0.01740 |
| 8 | threshold | 2 | paired | +0.00906 | +0.00888 |
| 8 | top_k | 2 | paired | +0.00718 | +0.00691 |
| 9 | – | 3 | paired | +0.00686 | +0.00694 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00762 | +0.00772 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01100 | +0.01086 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00914 | +0.01010 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00787 | +0.00782 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01704 | +0.01808 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00762 | +0.00772 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00725 | +0.00716 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00074 | +0.00047 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00725 | +0.00716 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00725 | +0.00716 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00758 | +0.00750 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01777 | +0.01784 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00020 | -0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1394 | 84.5509 | – | 3563520 | – |
| 2 | – | – | 0.6438 | 268.9086 | – | – | – |
| 3 | – | – | 0.9563 | 273.5088 | – | – | – |
| 4 | – | – | 1.9997 | – | backward_elimination 277.6622, best_party 55.5039, cost_aware 118.5171, diversity_selection 171.9501, dynamic_selection 283.1259, equal_weights 279.1443, exhaustive_selection 165.4742, forward_selection 166.5293, learned_weights 467.0216, stacking 828.7831, threshold 504.5499, top_k 497.4679 | 24227840 | – |
| 5 | – | – | 0.6268 | 259.4932 | – | – | – |
| 6 | – | – | 11.7268 | – | backward_elimination 158.8302, best_party 163.5134, cost_aware 96.5219, diversity_selection 176.6756, dynamic_selection 446.0866, equal_weights 238.0098, exhaustive_selection 49.2792, forward_selection 73.6707, learned_weights 661.8438, stacking 446.2846, threshold 73.3456, top_k 115.6744 | 26537984 | – |
| 7 | – | – | 0.2584 | 88.6739 | – | 3375104 | – |
| 8 | – | – | 34.3175 | – | backward_elimination 93.5607, best_party 82.0554, cost_aware 96.3337, diversity_selection 169.2000, dynamic_selection 453.6820, equal_weights 448.0436, exhaustive_selection 96.9250, forward_selection 79.4598, learned_weights 385.8778, stacking 346.9206, threshold 125.9015, top_k 62.4612 | 24047616 | – |
| 9 | – | – | 0.1409 | 100.1624 | – | 4206592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
