# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48418 | 0.91939 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50786 | 0.91856 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48373 | 0.91922 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49985 | 0.91800 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50044 | 0.91774 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49518 | 0.91901 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48135 | 0.91919 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50021 | 0.91869 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50409 | 0.91787 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00396 | +0.00044 |
| 3 | backward_elimination | 6 | paired | -0.01087 | +0.00081 |
| 3 | best_party | 6 | paired | -0.01087 | +0.00081 |
| 3 | cost_aware | 6 | paired | -0.01087 | +0.00081 |
| 3 | diversity_selection | 6 | paired | -0.01087 | +0.00081 |
| 3 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 3 | equal_weights | 6 | paired | -0.02708 | +0.00107 |
| 3 | exhaustive_selection | 6 | paired | -0.01087 | +0.00081 |
| 3 | forward_selection | 6 | paired | -0.01087 | +0.00081 |
| 3 | learned_weights | 6 | paired | -0.02187 | +0.00119 |
| 3 | stacking | 6 | paired | +0.00181 | +0.00036 |
| 3 | threshold | 6 | paired | -0.02708 | +0.00107 |
| 3 | top_k | 6 | paired | -0.01087 | +0.00081 |
| 4 | backward_elimination | 5 | paired | -0.00723 | +0.00179 |
| 4 | best_party | 5 | paired | -0.00723 | +0.00179 |
| 4 | cost_aware | 5 | paired | -0.00723 | +0.00179 |
| 4 | diversity_selection | 5 | paired | -0.00723 | +0.00179 |
| 4 | dynamic_selection | 5 | paired | -0.02870 | +0.00332 |
| 4 | equal_weights | 5 | paired | -0.02870 | +0.00332 |
| 4 | exhaustive_selection | 5 | paired | -0.00723 | +0.00179 |
| 4 | forward_selection | 5 | paired | -0.00723 | +0.00179 |
| 4 | learned_weights | 5 | paired | -0.02394 | +0.00327 |
| 4 | stacking | 5 | paired | -0.00782 | +0.00205 |
| 4 | threshold | 5 | paired | -0.02870 | +0.00332 |
| 4 | top_k | 5 | paired | -0.00723 | +0.00179 |
| 7 | – | 5 | paired | -0.00723 | +0.00179 |
| 8 | – | 6 | paired | -0.01087 | +0.00081 |
| 9 | backward_elimination | 1 | paired | -0.00396 | +0.00044 |
| 9 | best_party | 1 | paired | -0.00396 | +0.00044 |
| 9 | cost_aware | 1 | paired | -0.00396 | +0.00044 |
| 9 | diversity_selection | 1 | paired | -0.00396 | +0.00044 |
| 9 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 9 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 9 | exhaustive_selection | 1 | paired | -0.00396 | +0.00044 |
| 9 | forward_selection | 1 | paired | -0.00396 | +0.00044 |
| 9 | learned_weights | 1 | paired | -0.02671 | +0.00176 |
| 9 | stacking | 1 | paired | -0.00785 | +0.00125 |
| 9 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 9 | top_k | 1 | paired | -0.00396 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00462 | +0.00122 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02417 | +0.00207 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00736 | +0.00101 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 554.5993 | 1.1342 | – | – | – |
| 2 | – | – | 0.1558 | 0.6973 | – | 8101888 | – |
| 3 | – | – | 1625.5884 | – | backward_elimination 0.6449, best_party 0.3303, cost_aware 0.4621, diversity_selection 0.4910, dynamic_selection 2.8958, equal_weights 3.0041, exhaustive_selection 0.3786, forward_selection 0.8572, learned_weights 2.9153, stacking 2.5375, threshold 2.5704, top_k 0.5620 | 34140160 | – |
| 4 | – | – | 1208.4069 | – | backward_elimination 0.4858, best_party 0.7439, cost_aware 0.8558, diversity_selection 0.5334, dynamic_selection 2.7889, equal_weights 2.3931, exhaustive_selection 0.6301, forward_selection 0.4573, learned_weights 3.7789, stacking 3.3663, threshold 3.0328, top_k 0.8317 | 34160640 | – |
| 5 | – | – | 504.3486 | 1.2668 | – | – | – |
| 6 | – | – | 511.9526 | 1.5331 | – | – | – |
| 7 | – | – | 0.1618 | 0.7125 | – | 7372800 | – |
| 8 | – | – | 0.1535 | 1.2363 | – | 7892992 | – |
| 9 | – | – | 1261.1029 | – | backward_elimination 0.3899, best_party 0.4984, cost_aware 0.4305, diversity_selection 0.4448, dynamic_selection 3.7951, equal_weights 2.8785, exhaustive_selection 0.5590, forward_selection 0.2896, learned_weights 1.7307, stacking 2.3466, threshold 3.0590, top_k 0.6130 | 24641536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
