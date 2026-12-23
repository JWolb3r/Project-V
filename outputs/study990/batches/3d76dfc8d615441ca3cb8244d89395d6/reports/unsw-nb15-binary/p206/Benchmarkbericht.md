# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.85632 | 0.86833 |
| 2 | unsw-nb15-binary | knn | 456 | central | identity / 1 | 0.86510 | 0.87421 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88635 | 0.89517 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86324 | 0.87325 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86324 | 0.87325 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88467 | 0.89352 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89291 | 0.90218 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88855 | 0.89762 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88635 | 0.89517 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88635 | 0.89517 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87806 | 0.88725 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89072 | 0.89976 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88855 | 0.89762 |
| 3 | unsw-nb15-binary | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88635 | 0.89517 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88209 | 0.89106 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86323 | 0.87369 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86323 | 0.87369 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.88110 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88812 | 0.89734 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88407 | 0.89308 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.88110 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87225 | 0.88110 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.86832 | 0.87834 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88323 | 0.89227 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88407 | 0.89308 |
| 4 | unsw-nb15-binary | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88209 | 0.89106 |
| 5 | unsw-nb15-binary | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.84358 | 0.85423 |
| 6 | unsw-nb15-binary | knn | 42 | central | identity / 1 | 0.86566 | 0.87478 |
| 7 | unsw-nb15-binary | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.83920 | 0.85135 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88085 | 0.88970 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87413 | 0.88397 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87413 | 0.88397 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87807 | 0.88706 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88805 | 0.89721 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88085 | 0.88970 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88085 | 0.88970 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87807 | 0.88706 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.87786 | 0.88744 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88807 | 0.89719 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88085 | 0.88970 |
| 8 | unsw-nb15-binary | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88085 | 0.88970 |
| 9 | unsw-nb15-binary | knn | 123 | central | identity / 1 | 0.86589 | 0.87499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00934 | -0.00644 |
| 3 | backward_elimination | 6 | paired | +0.02070 | +0.02039 |
| 3 | best_party | 6 | paired | -0.00242 | -0.00153 |
| 3 | cost_aware | 6 | paired | -0.00242 | -0.00153 |
| 3 | diversity_selection | 6 | paired | +0.01901 | +0.01874 |
| 3 | dynamic_selection | 6 | paired | +0.02726 | +0.02740 |
| 3 | equal_weights | 6 | paired | +0.02289 | +0.02284 |
| 3 | exhaustive_selection | 6 | paired | +0.02070 | +0.02039 |
| 3 | forward_selection | 6 | paired | +0.02070 | +0.02039 |
| 3 | learned_weights | 6 | paired | +0.01241 | +0.01247 |
| 3 | stacking | 6 | paired | +0.02506 | +0.02498 |
| 3 | threshold | 6 | paired | +0.02289 | +0.02284 |
| 3 | top_k | 6 | paired | +0.02070 | +0.02039 |
| 4 | backward_elimination | 9 | paired | +0.01620 | +0.01608 |
| 4 | best_party | 9 | paired | -0.00266 | -0.00130 |
| 4 | cost_aware | 9 | paired | -0.00266 | -0.00130 |
| 4 | diversity_selection | 9 | paired | +0.00636 | +0.00611 |
| 4 | dynamic_selection | 9 | paired | +0.02223 | +0.02236 |
| 4 | equal_weights | 9 | paired | +0.01818 | +0.01809 |
| 4 | exhaustive_selection | 9 | paired | +0.00636 | +0.00611 |
| 4 | forward_selection | 9 | paired | +0.00636 | +0.00611 |
| 4 | learned_weights | 9 | paired | +0.00243 | +0.00335 |
| 4 | stacking | 9 | paired | +0.01734 | +0.01729 |
| 4 | threshold | 9 | paired | +0.01818 | +0.01809 |
| 4 | top_k | 9 | paired | +0.01620 | +0.01608 |
| 5 | – | 9 | paired | -0.02231 | -0.02075 |
| 7 | – | 2 | paired | -0.02590 | -0.02286 |
| 8 | backward_elimination | 2 | paired | +0.01575 | +0.01549 |
| 8 | best_party | 2 | paired | +0.00903 | +0.00976 |
| 8 | cost_aware | 2 | paired | +0.00903 | +0.00976 |
| 8 | diversity_selection | 2 | paired | +0.01297 | +0.01285 |
| 8 | dynamic_selection | 2 | paired | +0.02295 | +0.02300 |
| 8 | equal_weights | 2 | paired | +0.01575 | +0.01549 |
| 8 | exhaustive_selection | 2 | paired | +0.01575 | +0.01549 |
| 8 | forward_selection | 2 | paired | +0.01297 | +0.01285 |
| 8 | learned_weights | 2 | paired | +0.01276 | +0.01323 |
| 8 | stacking | 2 | paired | +0.02297 | +0.02298 |
| 8 | threshold | 2 | paired | +0.01575 | +0.01549 |
| 8 | top_k | 2 | paired | +0.01575 | +0.01549 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01427 | +0.01400 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00920 | +0.00969 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01334 | +0.01312 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01755 | +0.01732 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02414 | +0.02425 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01755 | +0.01732 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01278 | +0.01257 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00131 | +0.00231 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00131 | +0.00231 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01918 | -0.01669 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01894 | +0.01881 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01894 | +0.01881 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02179 | +0.02175 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1290 | 19.6157 | – | 2703360 | – |
| 2 | – | – | 1.0966 | 275.1901 | – | – | – |
| 3 | – | – | 2.6277 | – | backward_elimination 223.9061, best_party 220.5312, cost_aware 220.6378, diversity_selection 230.9692, dynamic_selection 264.4490, equal_weights 321.9094, exhaustive_selection 183.9731, forward_selection 207.4242, learned_weights 315.3503, stacking 301.5034, threshold 311.1461, top_k 220.8851 | 28053504 | – |
| 4 | – | – | 2.2020 | – | backward_elimination 239.2612, best_party 201.5484, cost_aware 192.2065, diversity_selection 203.7710, dynamic_selection 348.3019, equal_weights 330.2074, exhaustive_selection 218.4184, forward_selection 234.9164, learned_weights 336.3871, stacking 338.7569, threshold 350.3842, top_k 231.8829 | 24973312 | – |
| 5 | – | – | 0.1302 | 16.1345 | – | 4325376 | – |
| 6 | – | – | 0.7389 | 263.8285 | – | – | – |
| 7 | – | – | 0.1141 | 19.5177 | – | 4087808 | – |
| 8 | – | – | 2.7508 | – | backward_elimination 332.6129, best_party 194.4365, cost_aware 191.1622, diversity_selection 277.9865, dynamic_selection 289.2880, equal_weights 288.7888, exhaustive_selection 314.3049, forward_selection 257.2485, learned_weights 297.2372, stacking 291.4746, threshold 284.3896, top_k 276.8144 | 24551424 | – |
| 9 | – | – | 0.9066 | 268.3292 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
