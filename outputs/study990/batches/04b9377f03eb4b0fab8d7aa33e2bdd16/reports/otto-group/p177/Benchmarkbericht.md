# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 1 | otto-group | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40434 | 0.58735 |
| 1 | otto-group | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 1 | otto-group | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 1 | otto-group | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42514 | 0.65853 |
| 1 | otto-group | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41401 | 0.65328 |
| 1 | otto-group | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 1 | otto-group | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 1 | otto-group | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42586 | 0.64156 |
| 1 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56821 | 0.70685 |
| 1 | otto-group | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.40434 | 0.58735 |
| 1 | otto-group | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42369 | 0.63793 |
| 2 | otto-group | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.21007 | 0.49669 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47974 | 0.67938 |
| 5 | otto-group | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44703 | 0.59009 |
| 5 | otto-group | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47252 | 0.66290 |
| 5 | otto-group | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47974 | 0.67938 |
| 5 | otto-group | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48368 | 0.68891 |
| 5 | otto-group | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.45807 | 0.68245 |
| 5 | otto-group | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47974 | 0.67938 |
| 5 | otto-group | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47974 | 0.67938 |
| 5 | otto-group | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48664 | 0.67292 |
| 5 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61214 | 0.73408 |
| 5 | otto-group | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.44703 | 0.59009 |
| 5 | otto-group | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47974 | 0.67938 |
| 6 | otto-group | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.14440 | 0.44562 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43750 | 0.67251 |
| 8 | otto-group | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32098 | 0.59527 |
| 8 | otto-group | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43688 | 0.66314 |
| 8 | otto-group | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43750 | 0.67251 |
| 8 | otto-group | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43770 | 0.67211 |
| 8 | otto-group | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.41677 | 0.65950 |
| 8 | otto-group | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43750 | 0.67251 |
| 8 | otto-group | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43750 | 0.67251 |
| 8 | otto-group | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33959 | 0.62346 |
| 8 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58346 | 0.71170 |
| 8 | otto-group | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.42054 | 0.64221 |
| 8 | otto-group | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.43688 | 0.66314 |
| 9 | otto-group | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25995 | 0.51519 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.04185 | -0.04484 |
| 1 | best_party | 3 | paired | -0.06120 | -0.09543 |
| 1 | cost_aware | 3 | paired | -0.04185 | -0.04484 |
| 1 | diversity_selection | 3 | paired | -0.04185 | -0.04484 |
| 1 | dynamic_selection | 3 | paired | -0.04041 | -0.02424 |
| 1 | equal_weights | 3 | paired | -0.05153 | -0.02949 |
| 1 | exhaustive_selection | 3 | paired | -0.04185 | -0.04484 |
| 1 | forward_selection | 3 | paired | -0.04185 | -0.04484 |
| 1 | learned_weights | 3 | paired | -0.03969 | -0.04121 |
| 1 | stacking | 3 | paired | +0.10267 | +0.02408 |
| 1 | threshold | 3 | paired | -0.06120 | -0.09543 |
| 1 | top_k | 3 | paired | -0.04185 | -0.04484 |
| 2 | – | 7 | paired | +0.16414 | +0.23618 |
| 5 | backward_elimination | 4 | paired | -0.03890 | -0.02909 |
| 5 | best_party | 4 | paired | -0.07160 | -0.11837 |
| 5 | cost_aware | 4 | paired | -0.04612 | -0.04557 |
| 5 | diversity_selection | 4 | paired | -0.03890 | -0.02909 |
| 5 | dynamic_selection | 4 | paired | -0.03495 | -0.01955 |
| 5 | equal_weights | 4 | paired | -0.06057 | -0.02602 |
| 5 | exhaustive_selection | 4 | paired | -0.03890 | -0.02909 |
| 5 | forward_selection | 4 | paired | -0.03890 | -0.02909 |
| 5 | learned_weights | 4 | paired | -0.03200 | -0.03555 |
| 5 | stacking | 4 | paired | +0.09350 | +0.02561 |
| 5 | threshold | 4 | paired | -0.07160 | -0.11837 |
| 5 | top_k | 4 | paired | -0.03890 | -0.02909 |
| 6 | – | 3 | paired | -0.32114 | -0.23715 |
| 8 | backward_elimination | 7 | paired | +0.39157 | +0.41201 |
| 8 | best_party | 7 | paired | +0.27505 | +0.33476 |
| 8 | cost_aware | 7 | paired | +0.39095 | +0.40263 |
| 8 | diversity_selection | 7 | paired | +0.39157 | +0.41201 |
| 8 | dynamic_selection | 7 | paired | +0.39177 | +0.41160 |
| 8 | equal_weights | 7 | paired | +0.37084 | +0.39900 |
| 8 | exhaustive_selection | 7 | paired | +0.39157 | +0.41201 |
| 8 | forward_selection | 7 | paired | +0.39157 | +0.41201 |
| 8 | learned_weights | 7 | paired | +0.29366 | +0.36296 |
| 8 | stacking | 7 | paired | +0.53753 | +0.45120 |
| 8 | threshold | 7 | paired | +0.37462 | +0.38171 |
| 8 | top_k | 7 | paired | +0.39095 | +0.40263 |
| 9 | – | 4 | paired | -0.25868 | -0.19328 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.04741 | +0.04032 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.08060 | +0.05597 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10547 | +0.12260 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.07399 | +0.09540 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10361 | +0.11269 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.13856 | -0.06475 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10340 | +0.10957 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.24457 | +0.16696 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10099 | +0.10407 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.08625 | +0.11450 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.10361 | +0.11269 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 363.5768 | – | backward_elimination 0.1046, best_party 0.0364, cost_aware 0.0667, diversity_selection 0.0657, dynamic_selection 0.2287, equal_weights 0.2159, exhaustive_selection 0.0784, forward_selection 0.1517, learned_weights 0.1964, stacking 0.1763, threshold 0.0797, top_k 0.2056 | 12025856 | – |
| 2 | – | – | 0.0449 | 0.1056 | – | 1589248 | – |
| 3 | – | – | 88.8828 | 0.1714 | – | – | – |
| 4 | – | – | 83.2077 | 0.1588 | – | – | – |
| 5 | – | – | 360.0249 | – | backward_elimination 0.1939, best_party 0.0616, cost_aware 0.1177, diversity_selection 0.2752, dynamic_selection 0.3034, equal_weights 0.3748, exhaustive_selection 0.1749, forward_selection 0.1384, learned_weights 0.2545, stacking 0.2905, threshold 0.0561, top_k 0.1545 | 11100160 | – |
| 6 | – | – | 0.0373 | 0.1384 | – | 1564672 | – |
| 7 | – | – | 2.3008 | 0.1723 | – | – | – |
| 8 | – | – | 364.1198 | – | backward_elimination 0.3328, best_party 0.0934, cost_aware 0.2985, diversity_selection 0.4033, dynamic_selection 0.3538, equal_weights 0.1461, exhaustive_selection 0.1225, forward_selection 0.1274, learned_weights 0.1654, stacking 0.1805, threshold 0.0673, top_k 0.0983 | 11100160 | – |
| 9 | – | – | 0.0537 | 0.1749 | – | 1576960 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
