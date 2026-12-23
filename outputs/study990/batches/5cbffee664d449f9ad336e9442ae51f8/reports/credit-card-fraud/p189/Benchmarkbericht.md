# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56219 | 0.99877 |
| 3 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56219 | 0.99877 |
| 3 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88082 | 0.99947 |
| 3 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 3 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 4 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90447 | 0.99956 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67557 | 0.99896 |
| 7 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67557 | 0.99896 |
| 7 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.83019 | 0.99933 |
| 7 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 7 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |
| 8 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60685 | 0.99884 |
| 8 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60685 | 0.99884 |
| 8 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 8 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87486 | 0.99944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.02264 | +0.00009 |
| 3 | backward_elimination | 6 | paired | +0.00615 | +0.00002 |
| 3 | best_party | 6 | paired | +0.00615 | +0.00002 |
| 3 | cost_aware | 6 | paired | +0.00615 | +0.00002 |
| 3 | diversity_selection | 6 | paired | +0.00615 | +0.00002 |
| 3 | dynamic_selection | 6 | paired | -0.33613 | -0.00077 |
| 3 | equal_weights | 6 | paired | -0.33613 | -0.00077 |
| 3 | exhaustive_selection | 6 | paired | +0.00615 | +0.00002 |
| 3 | forward_selection | 6 | paired | +0.00615 | +0.00002 |
| 3 | learned_weights | 6 | paired | +0.00615 | +0.00002 |
| 3 | stacking | 6 | paired | -0.01750 | -0.00007 |
| 3 | threshold | 6 | paired | +0.00615 | +0.00002 |
| 3 | top_k | 6 | paired | +0.00615 | +0.00002 |
| 4 | – | 6 | paired | +0.00615 | +0.00002 |
| 7 | backward_elimination | 5 | paired | -0.02346 | -0.00011 |
| 7 | best_party | 5 | paired | -0.02346 | -0.00011 |
| 7 | cost_aware | 5 | paired | -0.02346 | -0.00011 |
| 7 | diversity_selection | 5 | paired | -0.02346 | -0.00011 |
| 7 | dynamic_selection | 5 | paired | -0.22276 | -0.00058 |
| 7 | equal_weights | 5 | paired | -0.22276 | -0.00058 |
| 7 | exhaustive_selection | 5 | paired | -0.02346 | -0.00011 |
| 7 | forward_selection | 5 | paired | -0.02346 | -0.00011 |
| 7 | learned_weights | 5 | paired | -0.02346 | -0.00011 |
| 7 | stacking | 5 | paired | -0.06813 | -0.00021 |
| 7 | threshold | 5 | paired | -0.02346 | -0.00011 |
| 7 | top_k | 5 | paired | -0.02346 | -0.00011 |
| 8 | backward_elimination | 2 | paired | +0.02264 | +0.00009 |
| 8 | best_party | 2 | paired | +0.02264 | +0.00009 |
| 8 | cost_aware | 2 | paired | +0.02264 | +0.00009 |
| 8 | diversity_selection | 2 | paired | +0.02264 | +0.00009 |
| 8 | dynamic_selection | 2 | paired | -0.29147 | -0.00070 |
| 8 | equal_weights | 2 | paired | -0.29147 | -0.00070 |
| 8 | exhaustive_selection | 2 | paired | +0.02264 | +0.00009 |
| 8 | forward_selection | 2 | paired | +0.02264 | +0.00009 |
| 8 | learned_weights | 2 | paired | +0.02264 | +0.00009 |
| 8 | stacking | 2 | paired | -0.02346 | -0.00007 |
| 8 | threshold | 2 | paired | +0.02264 | +0.00009 |
| 8 | top_k | 2 | paired | +0.02264 | +0.00009 |
| 9 | – | 5 | paired | -0.02346 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.28345 | -0.00068 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03636 | -0.00012 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.28345 | -0.00068 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00177 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4414 | 91.7248 | – | 9302016 | – |
| 2 | – | – | 0.6116 | 44.2303 | – | – | – |
| 3 | – | – | 6.3509 | – | backward_elimination 97.5664, best_party 103.5090, cost_aware 121.2269, diversity_selection 133.7394, dynamic_selection 394.0813, equal_weights 378.3423, exhaustive_selection 137.0096, forward_selection 129.7584, learned_weights 384.9597, stacking 382.9366, threshold 132.1575, top_k 125.5545 | 9461760 | – |
| 4 | – | – | 0.4550 | 109.6800 | – | 9535488 | – |
| 5 | – | – | 0.7656 | 56.0434 | – | – | – |
| 6 | – | – | 0.6198 | 47.3674 | – | – | – |
| 7 | – | – | 7.1264 | – | backward_elimination 106.9113, best_party 107.3426, cost_aware 106.8206, diversity_selection 101.3559, dynamic_selection 373.9769, equal_weights 323.5078, exhaustive_selection 85.1545, forward_selection 91.6481, learned_weights 359.3774, stacking 375.7972, threshold 110.8620, top_k 108.6304 | 10080256 | – |
| 8 | – | – | 6.2374 | – | backward_elimination 114.2071, best_party 106.1854, cost_aware 102.0433, diversity_selection 115.2833, dynamic_selection 373.3611, equal_weights 364.6966, exhaustive_selection 99.5873, forward_selection 105.5905, learned_weights 371.1564, stacking 363.5345, threshold 112.4033, top_k 117.4575 | 9887744 | – |
| 9 | – | – | 0.4557 | 89.3305 | – | 8687616 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
