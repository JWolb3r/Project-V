# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47895 | 0.91921 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49974 | 0.91815 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48173 | 0.91916 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50038 | 0.91833 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47934 | 0.91917 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50515 | 0.91878 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48198 | 0.91932 |
| 7 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00822 | +0.00023 |
| 1 | best_party | 5 | paired | -0.00545 | +0.00011 |
| 1 | cost_aware | 5 | paired | -0.00545 | +0.00011 |
| 1 | diversity_selection | 5 | paired | -0.00545 | +0.00011 |
| 1 | dynamic_selection | 5 | paired | -0.00822 | +0.00023 |
| 1 | equal_weights | 5 | paired | -0.00822 | +0.00023 |
| 1 | exhaustive_selection | 5 | paired | -0.00545 | +0.00011 |
| 1 | forward_selection | 5 | paired | -0.00545 | +0.00011 |
| 1 | learned_weights | 5 | paired | -0.00824 | +0.00016 |
| 1 | stacking | 5 | paired | +0.01256 | -0.00089 |
| 1 | threshold | 5 | paired | -0.00822 | +0.00023 |
| 1 | top_k | 5 | paired | -0.00545 | +0.00011 |
| 2 | backward_elimination | 3 | paired | -0.00992 | -0.00024 |
| 2 | best_party | 3 | paired | -0.00992 | -0.00024 |
| 2 | cost_aware | 3 | paired | -0.00992 | -0.00024 |
| 2 | diversity_selection | 3 | paired | -0.00992 | -0.00024 |
| 2 | dynamic_selection | 3 | paired | -0.01030 | -0.00015 |
| 2 | equal_weights | 3 | paired | -0.01030 | -0.00015 |
| 2 | exhaustive_selection | 3 | paired | -0.00992 | -0.00024 |
| 2 | forward_selection | 3 | paired | -0.00992 | -0.00024 |
| 2 | learned_weights | 3 | paired | -0.01030 | -0.00015 |
| 2 | stacking | 3 | paired | +0.01111 | -0.00109 |
| 2 | threshold | 3 | paired | -0.01030 | -0.00015 |
| 2 | top_k | 3 | paired | -0.00992 | -0.00024 |
| 4 | – | 9 | paired | -0.01090 | -0.00024 |
| 6 | backward_elimination | 9 | paired | -0.00828 | -0.00018 |
| 6 | best_party | 9 | paired | -0.00828 | -0.00018 |
| 6 | cost_aware | 9 | paired | -0.00828 | -0.00018 |
| 6 | diversity_selection | 9 | paired | -0.00828 | -0.00018 |
| 6 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 6 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 6 | exhaustive_selection | 9 | paired | -0.00828 | -0.00018 |
| 6 | forward_selection | 9 | paired | -0.00828 | -0.00018 |
| 6 | learned_weights | 9 | paired | -0.01088 | -0.00020 |
| 6 | stacking | 9 | paired | +0.01488 | -0.00072 |
| 6 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 6 | top_k | 9 | paired | -0.00828 | -0.00018 |
| 7 | – | 3 | paired | -0.01030 | -0.00015 |
| 8 | – | 5 | paired | -0.00802 | +0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00981 | -0.00006 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01285 | -0.00090 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00881 | -0.00007 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00789 | -0.00010 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.8423 | – | backward_elimination 0.1359, best_party 0.1286, cost_aware 0.1307, diversity_selection 0.1247, dynamic_selection 0.6206, equal_weights 0.7407, exhaustive_selection 0.1402, forward_selection 0.1427, learned_weights 0.6226, stacking 0.5862, threshold 0.6983, top_k 0.1658 | – | – |
| 2 | – | – | 18.2459 | – | backward_elimination 0.1790, best_party 0.1881, cost_aware 0.1353, diversity_selection 0.1337, dynamic_selection 0.6237, equal_weights 0.9358, exhaustive_selection 0.1863, forward_selection 0.1489, learned_weights 0.7454, stacking 0.6223, threshold 0.5682, top_k 0.1258 | – | – |
| 3 | – | – | 94.7327 | 0.4533 | – | – | – |
| 4 | – | – | 0.0264 | 0.3255 | – | – | – |
| 5 | – | – | 87.1925 | 0.4179 | – | – | – |
| 6 | – | – | 24.2887 | – | backward_elimination 0.1160, best_party 0.1073, cost_aware 0.1237, diversity_selection 0.1462, dynamic_selection 0.6089, equal_weights 0.5968, exhaustive_selection 0.1016, forward_selection 0.1048, learned_weights 0.6329, stacking 0.7157, threshold 0.7095, top_k 0.1280 | – | – |
| 7 | – | – | 0.0180 | 0.1803 | – | – | – |
| 8 | – | – | 0.0215 | 0.1797 | – | – | – |
| 9 | – | – | 86.6378 | 0.5088 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
