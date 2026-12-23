# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77864 | 0.99919 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 2 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 4 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 5 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58507 | 0.99881 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90414 | 0.99953 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88240 | 0.99939 |
| 7 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 8 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90129 | 0.99951 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63765 | 0.99889 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64101 | 0.99884 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86469 | 0.99930 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63099 | 0.99872 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86224 | 0.99928 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00574 | -0.00004 |
| 1 | best_party | 7 | paired | -0.00574 | -0.00004 |
| 1 | cost_aware | 7 | paired | -0.00574 | -0.00004 |
| 1 | diversity_selection | 7 | paired | -0.00574 | -0.00004 |
| 1 | dynamic_selection | 7 | paired | -0.12838 | -0.00035 |
| 1 | equal_weights | 7 | paired | -0.12838 | -0.00035 |
| 1 | exhaustive_selection | 7 | paired | -0.00574 | -0.00004 |
| 1 | forward_selection | 7 | paired | -0.00574 | -0.00004 |
| 1 | learned_weights | 7 | paired | -0.00574 | -0.00004 |
| 1 | stacking | 7 | paired | -0.00574 | -0.00004 |
| 1 | threshold | 7 | paired | -0.00574 | -0.00004 |
| 1 | top_k | 7 | paired | -0.00574 | -0.00004 |
| 4 | – | 3 | paired | -0.04242 | -0.00030 |
| 5 | – | 2 | paired | -0.00156 | +0.00000 |
| 6 | backward_elimination | 2 | paired | -0.00156 | +0.00000 |
| 6 | best_party | 2 | paired | -0.00156 | +0.00000 |
| 6 | cost_aware | 2 | paired | -0.00156 | +0.00000 |
| 6 | diversity_selection | 2 | paired | -0.00156 | +0.00000 |
| 6 | dynamic_selection | 2 | paired | -0.29888 | -0.00058 |
| 6 | equal_weights | 2 | paired | -0.29888 | -0.00058 |
| 6 | exhaustive_selection | 2 | paired | -0.00156 | +0.00000 |
| 6 | forward_selection | 2 | paired | -0.00156 | +0.00000 |
| 6 | learned_weights | 2 | paired | -0.00156 | +0.00000 |
| 6 | stacking | 2 | paired | +0.02018 | +0.00014 |
| 6 | threshold | 2 | paired | -0.00156 | +0.00000 |
| 6 | top_k | 2 | paired | -0.00156 | +0.00000 |
| 8 | – | 7 | paired | -0.00574 | -0.00004 |
| 9 | backward_elimination | 3 | paired | -0.04242 | -0.00030 |
| 9 | best_party | 3 | paired | -0.04242 | -0.00030 |
| 9 | cost_aware | 3 | paired | -0.04242 | -0.00030 |
| 9 | diversity_selection | 3 | paired | -0.04242 | -0.00030 |
| 9 | dynamic_selection | 3 | paired | -0.26700 | -0.00068 |
| 9 | equal_weights | 3 | paired | -0.26364 | -0.00074 |
| 9 | exhaustive_selection | 3 | paired | -0.04242 | -0.00030 |
| 9 | forward_selection | 3 | paired | -0.04242 | -0.00030 |
| 9 | learned_weights | 3 | paired | -0.03997 | -0.00028 |
| 9 | stacking | 3 | paired | -0.27366 | -0.00086 |
| 9 | threshold | 3 | paired | -0.04242 | -0.00030 |
| 9 | top_k | 3 | paired | -0.04242 | -0.00030 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01576 | -0.00011 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.23142 | -0.00054 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08641 | -0.00025 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.23030 | -0.00056 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01657 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 492.9208 | – | backward_elimination 0.1297, best_party 0.1340, cost_aware 0.1141, diversity_selection 0.1424, dynamic_selection 0.1903, equal_weights 0.2187, exhaustive_selection 0.1173, forward_selection 0.0886, learned_weights 0.2389, stacking 0.2106, threshold 0.1376, top_k 0.1364 | 9822208 | – |
| 2 | – | – | 11.9020 | 0.2153 | – | – | – |
| 3 | – | – | 15.4275 | 0.2493 | – | – | – |
| 4 | – | – | 0.0463 | 0.3252 | – | 7266304 | – |
| 5 | – | – | 0.0364 | 0.2409 | – | 7979008 | – |
| 6 | – | – | 233.0952 | – | backward_elimination 0.0934, best_party 0.1232, cost_aware 0.1081, diversity_selection 0.0813, dynamic_selection 0.3246, equal_weights 0.3117, exhaustive_selection 0.1413, forward_selection 0.2141, learned_weights 0.2295, stacking 0.2389, threshold 0.1292, top_k 0.1453 | 9039872 | – |
| 7 | – | – | 40.1067 | 0.2721 | – | – | – |
| 8 | – | – | 0.0481 | 0.2997 | – | 6500352 | – |
| 9 | – | – | 430.1273 | – | backward_elimination 0.1111, best_party 0.1299, cost_aware 0.1356, diversity_selection 0.0894, dynamic_selection 0.1978, equal_weights 0.1891, exhaustive_selection 0.1358, forward_selection 0.0784, learned_weights 0.1991, stacking 0.5279, threshold 0.1427, top_k 0.1550 | 9658368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
