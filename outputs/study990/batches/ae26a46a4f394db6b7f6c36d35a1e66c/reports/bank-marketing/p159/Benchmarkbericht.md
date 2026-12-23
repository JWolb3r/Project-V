# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62990 | 0.88278 |
| 2 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 3 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 5 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59602 | 0.88953 |
| 7 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62553 | 0.89163 |
| 7 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 7 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62490 | 0.89152 |
| 7 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61936 | 0.89141 |
| 7 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62553 | 0.89163 |
| 7 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64517 | 0.87659 |
| 8 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55592 | 0.88809 |
| 8 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59515 | 0.88875 |
| 8 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 8 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60007 | 0.88875 |
| 8 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60090 | 0.88853 |
| 8 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59515 | 0.88875 |
| 8 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.62545 | 0.88123 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.16097 | -0.00022 |
| 2 | – | 4 | paired | -0.01222 | +0.00310 |
| 3 | backward_elimination | 9 | paired | -0.16492 | +0.00608 |
| 3 | best_party | 9 | paired | -0.16492 | +0.00608 |
| 3 | cost_aware | 9 | paired | -0.16492 | +0.00608 |
| 3 | diversity_selection | 9 | paired | -0.16492 | +0.00608 |
| 3 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 3 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 3 | exhaustive_selection | 9 | paired | -0.16492 | +0.00608 |
| 3 | forward_selection | 9 | paired | -0.16492 | +0.00608 |
| 3 | learned_weights | 9 | paired | -0.16492 | +0.00608 |
| 3 | stacking | 9 | paired | -0.16492 | +0.00608 |
| 3 | threshold | 9 | paired | -0.16492 | +0.00608 |
| 3 | top_k | 9 | paired | -0.16492 | +0.00608 |
| 6 | – | 9 | paired | -0.16492 | +0.00608 |
| 7 | backward_elimination | 5 | paired | +0.17624 | -0.00641 |
| 7 | best_party | 5 | paired | +0.17624 | -0.00641 |
| 7 | cost_aware | 5 | paired | +0.17624 | -0.00641 |
| 7 | diversity_selection | 5 | paired | +0.17624 | -0.00641 |
| 7 | dynamic_selection | 5 | paired | +0.12709 | +0.00652 |
| 7 | equal_weights | 5 | paired | +0.15659 | +0.00863 |
| 7 | exhaustive_selection | 5 | paired | +0.17624 | -0.00641 |
| 7 | forward_selection | 5 | paired | +0.17624 | -0.00641 |
| 7 | learned_weights | 5 | paired | +0.15597 | +0.00851 |
| 7 | stacking | 5 | paired | +0.15043 | +0.00840 |
| 7 | threshold | 5 | paired | +0.15659 | +0.00863 |
| 7 | top_k | 5 | paired | +0.17624 | -0.00641 |
| 8 | backward_elimination | 4 | paired | -0.01222 | +0.00310 |
| 8 | best_party | 4 | paired | -0.01222 | +0.00310 |
| 8 | cost_aware | 4 | paired | -0.01222 | +0.00310 |
| 8 | diversity_selection | 4 | paired | -0.01222 | +0.00310 |
| 8 | dynamic_selection | 4 | paired | -0.08174 | +0.00995 |
| 8 | equal_weights | 4 | paired | -0.04252 | +0.01062 |
| 8 | exhaustive_selection | 4 | paired | -0.01222 | +0.00310 |
| 8 | forward_selection | 4 | paired | -0.01222 | +0.00310 |
| 8 | learned_weights | 4 | paired | -0.03759 | +0.01062 |
| 8 | stacking | 4 | paired | -0.03677 | +0.01039 |
| 8 | threshold | 4 | paired | -0.04252 | +0.01062 |
| 8 | top_k | 4 | paired | -0.01222 | +0.00310 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01551 | +0.00840 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01695 | +0.00844 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03986 | +0.00752 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01695 | +0.00844 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01709 | +0.00829 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00539 | +0.00299 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00030 | +0.00092 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0149 | 0.0451 | – | 40960 | – |
| 2 | – | – | 0.0169 | 0.0447 | – | 49152 | – |
| 3 | – | – | 0.4330 | – | backward_elimination 0.0405, best_party 0.0477, cost_aware 0.0427, diversity_selection 0.0402, dynamic_selection 0.1033, equal_weights 0.1297, exhaustive_selection 0.0646, forward_selection 0.0510, learned_weights 0.1125, stacking 0.0851, threshold 0.1169, top_k 0.0496 | 5025792 | – |
| 4 | – | – | 21.2100 | 0.0578 | – | – | – |
| 5 | – | – | 0.3156 | 0.0505 | – | – | – |
| 6 | – | – | 0.0353 | 0.0456 | – | 81920 | – |
| 7 | – | – | 39.3235 | – | backward_elimination 0.0417, best_party 0.0420, cost_aware 0.0476, diversity_selection 0.0454, dynamic_selection 0.1212, equal_weights 0.1143, exhaustive_selection 0.0416, forward_selection 0.0766, learned_weights 0.1153, stacking 0.1071, threshold 0.1101, top_k 0.0556 | 6107136 | – |
| 8 | – | – | 38.4801 | – | backward_elimination 0.0651, best_party 0.0497, cost_aware 0.0385, diversity_selection 0.0563, dynamic_selection 0.1384, equal_weights 0.1201, exhaustive_selection 0.0341, forward_selection 0.0576, learned_weights 0.1207, stacking 0.1189, threshold 0.1076, top_k 0.0559 | 5386240 | – |
| 9 | – | – | 21.5089 | 0.0502 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
