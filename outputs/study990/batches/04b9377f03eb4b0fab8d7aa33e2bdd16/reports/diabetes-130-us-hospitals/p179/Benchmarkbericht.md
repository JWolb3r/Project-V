# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23789 | 0.53910 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23622 | 0.53988 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24917 | 0.54277 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28329 | 0.54531 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27947 | 0.54291 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30038 | 0.52682 |
| 2 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23448 | 0.54254 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24489 | 0.54662 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23910 | 0.54395 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37154 | 0.57845 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37347 | 0.57658 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 4 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37984 | 0.57465 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28178 | 0.54234 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23449 | 0.54254 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.23588 | 0.54274 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25314 | 0.54471 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28093 | 0.54569 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25967 | 0.54387 |
| 9 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28469 | 0.53505 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.06677 | -0.01262 |
| 1 | best_party | 5 | paired | +0.06677 | -0.01262 |
| 1 | cost_aware | 5 | paired | +0.06677 | -0.01262 |
| 1 | diversity_selection | 5 | paired | +0.06677 | -0.01262 |
| 1 | dynamic_selection | 5 | paired | +0.00429 | -0.00034 |
| 1 | equal_weights | 5 | paired | +0.00261 | +0.00044 |
| 1 | exhaustive_selection | 5 | paired | +0.06677 | -0.01262 |
| 1 | forward_selection | 5 | paired | +0.06677 | -0.01262 |
| 1 | learned_weights | 5 | paired | +0.01556 | +0.00333 |
| 1 | stacking | 5 | paired | +0.04968 | +0.00587 |
| 1 | threshold | 5 | paired | +0.04587 | +0.00347 |
| 1 | top_k | 5 | paired | +0.06677 | -0.01262 |
| 3 | – | 2 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 8 | paired | -0.00693 | -0.00607 |
| 4 | best_party | 8 | paired | -0.00693 | -0.00607 |
| 4 | cost_aware | 8 | paired | -0.00693 | -0.00607 |
| 4 | diversity_selection | 8 | paired | -0.00693 | -0.00607 |
| 4 | dynamic_selection | 8 | paired | -0.14189 | -0.03410 |
| 4 | equal_weights | 8 | paired | -0.14768 | -0.03677 |
| 4 | exhaustive_selection | 8 | paired | -0.00693 | -0.00607 |
| 4 | forward_selection | 8 | paired | -0.00693 | -0.00607 |
| 4 | learned_weights | 8 | paired | -0.01524 | -0.00227 |
| 4 | stacking | 8 | paired | -0.01330 | -0.00415 |
| 4 | threshold | 8 | paired | -0.00693 | -0.00607 |
| 4 | top_k | 8 | paired | -0.00693 | -0.00607 |
| 6 | – | 8 | paired | -0.00693 | -0.00607 |
| 7 | – | 5 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 2 | paired | +0.05021 | -0.00749 |
| 9 | best_party | 2 | paired | +0.05021 | -0.00749 |
| 9 | cost_aware | 2 | paired | +0.05021 | -0.00749 |
| 9 | diversity_selection | 2 | paired | +0.04731 | -0.00020 |
| 9 | dynamic_selection | 2 | paired | +0.00001 | +0.00000 |
| 9 | equal_weights | 2 | paired | +0.00141 | +0.00020 |
| 9 | exhaustive_selection | 2 | paired | +0.05021 | -0.00749 |
| 9 | forward_selection | 2 | paired | +0.05021 | -0.00749 |
| 9 | learned_weights | 2 | paired | +0.01866 | +0.00217 |
| 9 | stacking | 2 | paired | +0.04645 | +0.00315 |
| 9 | threshold | 2 | paired | +0.02519 | +0.00133 |
| 9 | top_k | 2 | paired | +0.05021 | -0.00749 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03668 | -0.00873 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04789 | -0.01204 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02138 | -0.00042 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00231 | -0.00202 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02761 | +0.00163 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04587 | -0.01148 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03571 | -0.00630 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00632 | +0.00107 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 332.9809 | – | backward_elimination 0.2352, best_party 0.3112, cost_aware 0.2583, diversity_selection 0.3247, dynamic_selection 1.4989, equal_weights 1.6407, exhaustive_selection 0.2633, forward_selection 0.3196, learned_weights 1.5746, stacking 1.4612, threshold 0.5825, top_k 0.2780 | 99528704 | – |
| 2 | – | – | 6.4915 | 0.6247 | – | – | – |
| 3 | – | – | 0.0525 | 0.3842 | – | 27914240 | – |
| 4 | – | – | 194.4863 | – | backward_elimination 0.3077, best_party 0.3041, cost_aware 0.2897, diversity_selection 0.3054, dynamic_selection 1.4530, equal_weights 1.6032, exhaustive_selection 0.2863, forward_selection 0.2815, learned_weights 1.5155, stacking 1.4966, threshold 0.3700, top_k 0.3025 | 92962816 | – |
| 5 | – | – | 5.3548 | 0.5617 | – | – | – |
| 6 | – | – | 0.0378 | 0.3331 | – | 25526272 | – |
| 7 | – | – | 0.0549 | 0.4597 | – | 25747456 | – |
| 8 | – | – | 256.6485 | 0.6695 | – | – | – |
| 9 | – | – | 283.4654 | – | backward_elimination 0.3020, best_party 0.3131, cost_aware 0.2572, diversity_selection 0.6647, dynamic_selection 1.7555, equal_weights 1.4604, exhaustive_selection 0.3585, forward_selection 0.3099, learned_weights 1.5536, stacking 1.6919, threshold 0.8969, top_k 0.2492 | 88256512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
