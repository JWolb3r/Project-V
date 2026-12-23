# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47895 | 0.91921 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48278 | 0.91934 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50940 | 0.91849 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48673 | 0.91939 |
| 3 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91922 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47957 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50027 | 0.91846 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48017 | 0.91927 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48220 | 0.91937 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50788 | 0.91830 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48690 | 0.91932 |
| 7 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 8 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00824 | +0.00016 |
| 2 | backward_elimination | 9 | paired | -0.01090 | -0.00024 |
| 2 | best_party | 9 | paired | -0.00353 | -0.00011 |
| 2 | cost_aware | 9 | paired | -0.00353 | -0.00011 |
| 2 | diversity_selection | 9 | paired | -0.00353 | -0.00011 |
| 2 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 2 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 2 | exhaustive_selection | 9 | paired | -0.00353 | -0.00011 |
| 2 | forward_selection | 9 | paired | -0.00353 | -0.00011 |
| 2 | learned_weights | 9 | paired | -0.00748 | -0.00016 |
| 2 | stacking | 9 | paired | +0.01914 | -0.00101 |
| 2 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 2 | top_k | 9 | paired | -0.00353 | -0.00011 |
| 3 | – | 5 | paired | -0.01031 | -0.00020 |
| 4 | backward_elimination | 7 | paired | -0.00762 | +0.00021 |
| 4 | best_party | 7 | paired | -0.00702 | +0.00023 |
| 4 | cost_aware | 7 | paired | -0.00702 | +0.00023 |
| 4 | diversity_selection | 7 | paired | -0.00702 | +0.00023 |
| 4 | dynamic_selection | 7 | paired | -0.00822 | +0.00023 |
| 4 | equal_weights | 7 | paired | -0.00822 | +0.00023 |
| 4 | exhaustive_selection | 7 | paired | -0.00702 | +0.00023 |
| 4 | forward_selection | 7 | paired | -0.00702 | +0.00023 |
| 4 | learned_weights | 7 | paired | -0.00822 | +0.00023 |
| 4 | stacking | 7 | paired | +0.01308 | -0.00059 |
| 4 | threshold | 7 | paired | -0.00822 | +0.00023 |
| 4 | top_k | 7 | paired | -0.00702 | +0.00023 |
| 6 | backward_elimination | 5 | paired | -0.00237 | -0.00010 |
| 6 | best_party | 5 | paired | -0.00237 | -0.00010 |
| 6 | cost_aware | 5 | paired | -0.00237 | -0.00010 |
| 6 | diversity_selection | 5 | paired | -0.00237 | -0.00010 |
| 6 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 6 | equal_weights | 5 | paired | -0.01009 | -0.00013 |
| 6 | exhaustive_selection | 5 | paired | -0.00237 | -0.00010 |
| 6 | forward_selection | 5 | paired | -0.00237 | -0.00010 |
| 6 | learned_weights | 5 | paired | -0.00707 | -0.00005 |
| 6 | stacking | 5 | paired | +0.01861 | -0.00112 |
| 6 | threshold | 5 | paired | -0.01009 | -0.00013 |
| 6 | top_k | 5 | paired | -0.00237 | -0.00010 |
| 8 | – | 9 | paired | -0.01090 | -0.00024 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01694 | -0.00091 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00759 | +0.00001 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | -0.00004 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00430 | +0.00001 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00982 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0268 | 0.2346 | – | – | – |
| 2 | – | – | 27.7346 | – | backward_elimination 0.1398, best_party 0.1440, cost_aware 0.1448, diversity_selection 0.1451, dynamic_selection 0.3920, equal_weights 0.4177, exhaustive_selection 0.1574, forward_selection 0.1322, learned_weights 0.3668, stacking 0.3908, threshold 0.4759, top_k 0.1804 | – | – |
| 3 | – | – | 0.0278 | 0.2546 | – | – | – |
| 4 | – | – | 25.5548 | – | backward_elimination 0.1821, best_party 0.1708, cost_aware 0.1771, diversity_selection 0.1696, dynamic_selection 0.5155, equal_weights 0.4898, exhaustive_selection 0.1729, forward_selection 0.1716, learned_weights 0.5271, stacking 0.4776, threshold 0.4963, top_k 0.1702 | – | – |
| 5 | – | – | 66.2494 | 0.3590 | – | – | – |
| 6 | – | – | 34.3807 | – | backward_elimination 0.1790, best_party 0.1637, cost_aware 0.1648, diversity_selection 0.1713, dynamic_selection 0.5334, equal_weights 0.5286, exhaustive_selection 0.1685, forward_selection 0.1719, learned_weights 0.4824, stacking 0.5069, threshold 0.5161, top_k 0.1818 | – | – |
| 7 | – | – | 72.3971 | 0.3254 | – | – | – |
| 8 | – | – | 0.0281 | 0.2684 | – | – | – |
| 9 | – | – | 77.9624 | 0.3609 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
