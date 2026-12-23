# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77164 | 0.99917 |
| 1 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81175 | 0.99928 |
| 1 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90466 | 0.99958 |
| 1 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 1 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.91343 | 0.99960 |
| 5 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55032 | 0.99875 |
| 7 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74220 | 0.99910 |
| 7 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89188 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 8 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.90287 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51283 | 0.99870 |
| 9 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63765 | 0.99889 |
| 9 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |
| 9 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.92096 | 0.99963 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.01511 | +0.00005 |
| 1 | best_party | 3 | paired | +0.01511 | +0.00005 |
| 1 | cost_aware | 3 | paired | +0.01511 | +0.00005 |
| 1 | diversity_selection | 3 | paired | +0.01511 | +0.00005 |
| 1 | dynamic_selection | 3 | paired | -0.12669 | -0.00037 |
| 1 | equal_weights | 3 | paired | -0.08658 | -0.00026 |
| 1 | exhaustive_selection | 3 | paired | +0.01511 | +0.00005 |
| 1 | forward_selection | 3 | paired | +0.01511 | +0.00005 |
| 1 | learned_weights | 3 | paired | +0.01511 | +0.00005 |
| 1 | stacking | 3 | paired | +0.00633 | +0.00004 |
| 1 | threshold | 3 | paired | +0.01511 | +0.00005 |
| 1 | top_k | 3 | paired | +0.01511 | +0.00005 |
| 4 | – | 3 | paired | +0.01511 | +0.00005 |
| 5 | – | 2 | paired | +0.02264 | +0.00009 |
| 7 | backward_elimination | 6 | paired | +0.00455 | +0.00000 |
| 7 | best_party | 6 | paired | +0.00455 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00455 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00455 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | -0.34800 | -0.00079 |
| 7 | equal_weights | 6 | paired | -0.15612 | -0.00044 |
| 7 | exhaustive_selection | 6 | paired | +0.00455 | +0.00000 |
| 7 | forward_selection | 6 | paired | +0.00455 | +0.00000 |
| 7 | learned_weights | 6 | paired | +0.00455 | +0.00000 |
| 7 | stacking | 6 | paired | -0.00644 | -0.00002 |
| 7 | threshold | 6 | paired | +0.00455 | +0.00000 |
| 7 | top_k | 6 | paired | +0.00455 | +0.00000 |
| 8 | – | 6 | paired | +0.00455 | +0.00000 |
| 9 | backward_elimination | 2 | paired | +0.02264 | +0.00009 |
| 9 | best_party | 2 | paired | +0.02264 | +0.00009 |
| 9 | cost_aware | 2 | paired | +0.02264 | +0.00009 |
| 9 | diversity_selection | 2 | paired | +0.02264 | +0.00009 |
| 9 | dynamic_selection | 2 | paired | -0.38549 | -0.00084 |
| 9 | equal_weights | 2 | paired | -0.26067 | -0.00065 |
| 9 | exhaustive_selection | 2 | paired | +0.02264 | +0.00009 |
| 9 | forward_selection | 2 | paired | +0.02264 | +0.00009 |
| 9 | learned_weights | 2 | paired | +0.02264 | +0.00009 |
| 9 | stacking | 2 | paired | -0.00328 | +0.00000 |
| 9 | threshold | 2 | paired | +0.02264 | +0.00009 |
| 9 | top_k | 2 | paired | +0.02264 | +0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.28673 | -0.00067 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.16779 | -0.00045 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00113 | +0.00001 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01410 | +0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7370 | – | backward_elimination 33.7154, best_party 32.1536, cost_aware 32.9000, diversity_selection 35.1821, dynamic_selection 180.9933, equal_weights 181.2411, exhaustive_selection 37.0419, forward_selection 38.9983, learned_weights 188.5589, stacking 189.2924, threshold 42.9977, top_k 34.9682 | 9584640 | – |
| 2 | – | – | 0.6991 | 50.8739 | – | – | – |
| 3 | – | – | 0.6490 | 49.9419 | – | – | – |
| 4 | – | – | 0.3025 | 27.2630 | – | 6529024 | – |
| 5 | – | – | 0.3766 | 25.6492 | – | 9277440 | – |
| 6 | – | – | 0.6482 | 42.5247 | – | – | – |
| 7 | – | – | 5.7900 | – | backward_elimination 29.1965, best_party 27.6695, cost_aware 29.0463, diversity_selection 30.8738, dynamic_selection 171.3813, equal_weights 159.0989, exhaustive_selection 32.0726, forward_selection 29.7159, learned_weights 176.4678, stacking 180.1161, threshold 37.1849, top_k 30.9558 | 10137600 | – |
| 8 | – | – | 0.3319 | 20.8003 | – | 6549504 | – |
| 9 | – | – | 6.4506 | – | backward_elimination 37.5169, best_party 34.9503, cost_aware 36.2415, diversity_selection 38.6409, dynamic_selection 232.5868, equal_weights 220.3070, exhaustive_selection 34.2855, forward_selection 34.9384, learned_weights 216.8288, stacking 219.2335, threshold 36.8023, top_k 35.6805 | 9695232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
