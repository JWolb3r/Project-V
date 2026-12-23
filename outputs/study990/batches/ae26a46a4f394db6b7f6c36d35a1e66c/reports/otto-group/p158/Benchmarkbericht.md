# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.04593 | 0.26050 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.27195 | 0.58549 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55251 | 0.70095 |
| 5 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.55317 | 0.72568 |
| 5 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58325 | 0.74152 |
| 5 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65907 | 0.75517 |
| 5 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 5 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58525 | 0.74273 |
| 6 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30933 | 0.61094 |
| 6 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.29717 | 0.61708 |
| 6 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.30268 | 0.62039 |
| 6 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.45297 | 0.67954 |
| 6 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 6 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.33663 | 0.58516 |
| 7 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53427 | 0.68811 |
| 8 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35704 | 0.60698 |
| 8 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.35704 | 0.60698 |
| 8 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36750 | 0.61603 |
| 8 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.38118 | 0.62702 |
| 8 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 8 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.36834 | 0.61660 |
| 9 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00000 | +0.00000 |
| 3 | – | 4 | paired | -0.24669 | -0.12298 |
| 5 | backward_elimination | 2 | paired | +0.11971 | +0.05995 |
| 5 | best_party | 2 | paired | +0.08697 | +0.01818 |
| 5 | cost_aware | 2 | paired | +0.11971 | +0.05995 |
| 5 | diversity_selection | 2 | paired | +0.11971 | +0.05995 |
| 5 | dynamic_selection | 2 | paired | +0.08763 | +0.04291 |
| 5 | equal_weights | 2 | paired | +0.11971 | +0.05995 |
| 5 | exhaustive_selection | 2 | paired | +0.11971 | +0.05995 |
| 5 | forward_selection | 2 | paired | +0.11971 | +0.05995 |
| 5 | learned_weights | 2 | paired | +0.11771 | +0.05874 |
| 5 | stacking | 2 | paired | +0.19352 | +0.07240 |
| 5 | threshold | 2 | paired | +0.11971 | +0.05995 |
| 5 | top_k | 2 | paired | +0.11971 | +0.05995 |
| 6 | backward_elimination | 4 | paired | -0.18200 | -0.12330 |
| 6 | best_party | 4 | paired | -0.18200 | -0.12330 |
| 6 | cost_aware | 4 | paired | -0.18200 | -0.12330 |
| 6 | diversity_selection | 4 | paired | -0.18200 | -0.12330 |
| 6 | dynamic_selection | 4 | paired | -0.20930 | -0.09753 |
| 6 | equal_weights | 4 | paired | -0.22146 | -0.09139 |
| 6 | exhaustive_selection | 4 | paired | -0.18200 | -0.12330 |
| 6 | forward_selection | 4 | paired | -0.18200 | -0.12330 |
| 6 | learned_weights | 4 | paired | -0.21596 | -0.08807 |
| 6 | stacking | 4 | paired | -0.06566 | -0.02893 |
| 6 | threshold | 4 | paired | -0.18200 | -0.12330 |
| 6 | top_k | 4 | paired | -0.18200 | -0.12330 |
| 7 | – | 2 | paired | +0.06873 | +0.00533 |
| 8 | backward_elimination | 9 | paired | +0.32241 | +0.35609 |
| 8 | best_party | 9 | paired | +0.32241 | +0.35609 |
| 8 | cost_aware | 9 | paired | +0.32241 | +0.35609 |
| 8 | diversity_selection | 9 | paired | +0.31111 | +0.34648 |
| 8 | dynamic_selection | 9 | paired | +0.32241 | +0.35609 |
| 8 | equal_weights | 9 | paired | +0.31111 | +0.34648 |
| 8 | exhaustive_selection | 9 | paired | +0.32241 | +0.35609 |
| 8 | forward_selection | 9 | paired | +0.32241 | +0.35609 |
| 8 | learned_weights | 9 | paired | +0.32158 | +0.35553 |
| 8 | stacking | 9 | paired | +0.33525 | +0.36652 |
| 8 | threshold | 9 | paired | +0.32241 | +0.35609 |
| 8 | top_k | 9 | paired | +0.32241 | +0.35609 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08294 | +0.09438 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.06979 | +0.10502 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.07444 | +0.10873 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.15437 | +0.13666 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05932 | -0.03922 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.07579 | +0.08366 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08671 | +0.09758 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.06691 | +0.10049 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0267 | 0.0959 | – | 1658880 | – |
| 2 | – | – | 80.3783 | 0.1762 | – | – | – |
| 3 | – | – | 0.0411 | 0.0919 | – | 1482752 | – |
| 4 | – | – | 95.3834 | 0.1202 | – | – | – |
| 5 | – | – | 144.4018 | – | backward_elimination 0.3074, best_party 0.1413, cost_aware 0.2985, diversity_selection 0.5064, dynamic_selection 0.3601, equal_weights 0.3057, exhaustive_selection 0.2904, forward_selection 0.1492, learned_weights 0.1669, stacking 0.2306, threshold 0.1816, top_k 0.2767 | 12333056 | – |
| 6 | – | – | 151.3548 | – | backward_elimination 0.0916, best_party 0.1205, cost_aware 0.1369, diversity_selection 0.0830, dynamic_selection 0.1524, equal_weights 0.1091, exhaustive_selection 0.0565, forward_selection 0.0680, learned_weights 0.1403, stacking 0.1094, threshold 0.0551, top_k 0.0559 | 11014144 | – |
| 7 | – | – | 0.0398 | 0.0865 | – | 1241088 | – |
| 8 | – | – | 75.5715 | – | backward_elimination 0.0637, best_party 0.0523, cost_aware 0.0558, diversity_selection 0.1023, dynamic_selection 0.1083, equal_weights 0.2520, exhaustive_selection 0.1264, forward_selection 0.0533, learned_weights 0.1108, stacking 0.1105, threshold 0.0565, top_k 0.0501 | 10797056 | – |
| 9 | – | – | 1.9394 | 0.2006 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
