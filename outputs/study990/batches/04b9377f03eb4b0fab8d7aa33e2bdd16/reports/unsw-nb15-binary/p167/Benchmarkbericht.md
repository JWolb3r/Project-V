# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.72067 | 0.72294 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88450 | 0.89337 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89436 | 0.90390 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89335 | 0.90256 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88992 | 0.89890 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89239 | 0.90146 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89335 | 0.90256 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88588 | 0.89492 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89196 | 0.90281 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89090 | 0.90167 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89451 | 0.90573 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88896 | 0.89960 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 3 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.88889 | 0.89952 |
| 4 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.84330 | 0.85447 |
| 5 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 6 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.40498 | 0.68062 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.86290 | 0.87176 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87270 | 0.88231 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87709 | 0.88667 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87348 | 0.88295 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87924 | 0.88904 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87270 | 0.88231 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.85996 | 0.86843 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.15627 | -0.16255 |
| 2 | backward_elimination | 9 | paired | +0.01285 | +0.01348 |
| 2 | best_party | 9 | paired | +0.01285 | +0.01348 |
| 2 | cost_aware | 9 | paired | +0.01285 | +0.01348 |
| 2 | diversity_selection | 9 | paired | +0.01147 | +0.01192 |
| 2 | dynamic_selection | 9 | paired | +0.02133 | +0.02245 |
| 2 | equal_weights | 9 | paired | +0.02032 | +0.02111 |
| 2 | exhaustive_selection | 9 | paired | +0.01285 | +0.01348 |
| 2 | forward_selection | 9 | paired | +0.01285 | +0.01348 |
| 2 | learned_weights | 9 | paired | +0.01688 | +0.01745 |
| 2 | stacking | 9 | paired | +0.01936 | +0.02001 |
| 2 | threshold | 9 | paired | +0.02032 | +0.02111 |
| 2 | top_k | 9 | paired | +0.01285 | +0.01348 |
| 3 | backward_elimination | 5 | paired | +0.00948 | +0.01152 |
| 3 | best_party | 5 | paired | +0.00948 | +0.01152 |
| 3 | cost_aware | 5 | paired | +0.00948 | +0.01152 |
| 3 | diversity_selection | 5 | paired | +0.01254 | +0.01481 |
| 3 | dynamic_selection | 5 | paired | +0.01148 | +0.01366 |
| 3 | equal_weights | 5 | paired | +0.01509 | +0.01773 |
| 3 | exhaustive_selection | 5 | paired | +0.00948 | +0.01152 |
| 3 | forward_selection | 5 | paired | +0.00948 | +0.01152 |
| 3 | learned_weights | 5 | paired | +0.00948 | +0.01152 |
| 3 | stacking | 5 | paired | +0.00954 | +0.01160 |
| 3 | threshold | 5 | paired | +0.00948 | +0.01152 |
| 3 | top_k | 5 | paired | +0.00948 | +0.01152 |
| 4 | – | 9 | paired | -0.02974 | -0.02698 |
| 6 | – | 5 | paired | -0.47443 | -0.20738 |
| 8 | backward_elimination | 7 | paired | -0.01698 | -0.01706 |
| 8 | best_party | 7 | paired | -0.01404 | -0.01373 |
| 8 | cost_aware | 7 | paired | -0.00424 | -0.00318 |
| 8 | diversity_selection | 7 | paired | -0.01698 | -0.01706 |
| 8 | dynamic_selection | 7 | paired | +0.00015 | +0.00118 |
| 8 | equal_weights | 7 | paired | -0.01698 | -0.01706 |
| 8 | exhaustive_selection | 7 | paired | -0.01698 | -0.01706 |
| 8 | forward_selection | 7 | paired | -0.01698 | -0.01706 |
| 8 | learned_weights | 7 | paired | -0.00346 | -0.00254 |
| 8 | stacking | 7 | paired | +0.00230 | +0.00355 |
| 8 | threshold | 7 | paired | -0.00424 | -0.00318 |
| 8 | top_k | 7 | paired | -0.01698 | -0.01706 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00614 | +0.00726 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00234 | +0.00322 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00178 | +0.00265 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01040 | +0.01172 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.22015 | -0.13230 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00852 | +0.00982 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00603 | +0.00727 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01099 | +0.01243 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00178 | +0.00265 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00276 | +0.00376 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00763 | +0.00881 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00178 | +0.00265 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00178 | +0.00265 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0458 | 1.6973 | – | 3985408 | – |
| 2 | – | – | 364.7332 | – | backward_elimination 1.9899, best_party 1.5399, cost_aware 2.0954, diversity_selection 3.7741, dynamic_selection 4.3284, equal_weights 4.4469, exhaustive_selection 1.2113, forward_selection 1.5594, learned_weights 4.2536, stacking 4.6277, threshold 4.6080, top_k 1.5914 | 25333760 | – |
| 3 | – | – | 118.9022 | – | backward_elimination 1.4510, best_party 1.7977, cost_aware 1.9991, diversity_selection 2.7108, dynamic_selection 3.9566, equal_weights 4.6912, exhaustive_selection 1.7941, forward_selection 1.5061, learned_weights 3.5736, stacking 4.6143, threshold 1.3513, top_k 1.4478 | 23986176 | – |
| 4 | – | – | 0.0329 | 1.2049 | – | 2822144 | – |
| 5 | – | – | 164.4071 | 2.3624 | – | – | – |
| 6 | – | – | 0.0626 | 2.5454 | – | 4042752 | – |
| 7 | – | – | 175.5021 | 2.8022 | – | – | – |
| 8 | – | – | 371.6243 | – | backward_elimination 4.4647, best_party 1.3372, cost_aware 2.7161, diversity_selection 6.2084, dynamic_selection 5.4448, equal_weights 4.2646, exhaustive_selection 5.6151, forward_selection 4.4762, learned_weights 3.8833, stacking 3.9162, threshold 2.9980, top_k 3.6794 | 23638016 | – |
| 9 | – | – | 154.0913 | 1.6097 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
