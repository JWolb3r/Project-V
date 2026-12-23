# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47965 | 0.91885 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48520 | 0.91781 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 4 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47913 | 0.91914 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47894 | 0.91916 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47929 | 0.91900 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48580 | 0.91682 |
| 6 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49371 | 0.91701 |
| 7 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 8 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47958 | 0.91929 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49271 | 0.91810 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50158 | 0.91334 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01235 | -0.00119 |
| 1 | best_party | 8 | paired | -0.01235 | -0.00119 |
| 1 | cost_aware | 8 | paired | -0.01235 | -0.00119 |
| 1 | diversity_selection | 8 | paired | -0.01235 | -0.00119 |
| 1 | dynamic_selection | 8 | paired | -0.02708 | +0.00107 |
| 1 | equal_weights | 8 | paired | -0.02708 | +0.00107 |
| 1 | exhaustive_selection | 8 | paired | -0.01235 | -0.00119 |
| 1 | forward_selection | 8 | paired | -0.01235 | -0.00119 |
| 1 | learned_weights | 8 | paired | -0.02640 | +0.00065 |
| 1 | stacking | 8 | paired | -0.02086 | -0.00039 |
| 1 | threshold | 8 | paired | -0.02708 | +0.00107 |
| 1 | top_k | 8 | paired | -0.01235 | -0.00119 |
| 3 | – | 7 | paired | -0.02187 | +0.00086 |
| 4 | – | 2 | paired | -0.02892 | +0.00171 |
| 5 | backward_elimination | 7 | paired | -0.02870 | +0.00332 |
| 5 | best_party | 7 | paired | -0.02187 | +0.00086 |
| 5 | cost_aware | 7 | paired | -0.02187 | +0.00086 |
| 5 | diversity_selection | 7 | paired | -0.02187 | +0.00086 |
| 5 | dynamic_selection | 7 | paired | -0.02870 | +0.00332 |
| 5 | equal_weights | 7 | paired | -0.02870 | +0.00332 |
| 5 | exhaustive_selection | 7 | paired | -0.02187 | +0.00086 |
| 5 | forward_selection | 7 | paired | -0.02187 | +0.00086 |
| 5 | learned_weights | 7 | paired | -0.02873 | +0.00320 |
| 5 | stacking | 7 | paired | -0.02838 | +0.00304 |
| 5 | threshold | 7 | paired | -0.02870 | +0.00332 |
| 5 | top_k | 7 | paired | -0.02187 | +0.00086 |
| 6 | – | 8 | paired | -0.01235 | -0.00119 |
| 9 | backward_elimination | 2 | paired | -0.00647 | -0.00410 |
| 9 | best_party | 2 | paired | -0.00647 | -0.00410 |
| 9 | cost_aware | 2 | paired | -0.00647 | -0.00410 |
| 9 | diversity_selection | 2 | paired | -0.00647 | -0.00410 |
| 9 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 2 | paired | -0.02888 | +0.00185 |
| 9 | exhaustive_selection | 2 | paired | -0.00647 | -0.00410 |
| 9 | forward_selection | 2 | paired | -0.00647 | -0.00410 |
| 9 | learned_weights | 2 | paired | -0.02848 | +0.00185 |
| 9 | stacking | 2 | paired | -0.01534 | +0.00067 |
| 9 | threshold | 2 | paired | -0.02888 | +0.00185 |
| 9 | top_k | 2 | paired | -0.00647 | -0.00410 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02152 | +0.00111 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01584 | -0.00066 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02822 | +0.00208 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02105 | +0.00046 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02822 | +0.00208 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02787 | +0.00190 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01356 | -0.00147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 348.7430 | – | backward_elimination 1.0993, best_party 0.4232, cost_aware 0.8255, diversity_selection 0.9684, dynamic_selection 2.6127, equal_weights 1.5524, exhaustive_selection 0.8269, forward_selection 0.4300, learned_weights 2.1040, stacking 1.7110, threshold 2.3650, top_k 0.8992 | 34598912 | – |
| 2 | – | – | 561.8037 | 1.5367 | – | – | – |
| 3 | – | – | 0.1811 | 1.0240 | – | 7372800 | – |
| 4 | – | – | 0.1175 | 0.9820 | – | 8757248 | – |
| 5 | – | – | 312.3491 | – | backward_elimination 0.5888, best_party 0.7055, cost_aware 0.7554, diversity_selection 0.4710, dynamic_selection 3.2487, equal_weights 1.6143, exhaustive_selection 0.5069, forward_selection 0.5683, learned_weights 1.6509, stacking 1.5389, threshold 2.7536, top_k 0.8194 | 35004416 | – |
| 6 | – | – | 0.1521 | 0.6934 | – | 7905280 | – |
| 7 | – | – | 439.1927 | 1.1093 | – | – | – |
| 8 | – | – | 599.7758 | 1.4094 | – | – | – |
| 9 | – | – | 976.3743 | – | backward_elimination 1.0770, best_party 0.8686, cost_aware 1.1055, diversity_selection 0.9454, dynamic_selection 2.4208, equal_weights 1.8101, exhaustive_selection 0.4990, forward_selection 0.7468, learned_weights 2.0194, stacking 2.5949, threshold 1.8315, top_k 0.8939 | 24166400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
