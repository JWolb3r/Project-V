# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 2 | home-credit-default-risk | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50296 | 0.91809 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 3 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48097 | 0.91926 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 6 | home-credit-default-risk | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50554 | 0.91823 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48057 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50506 | 0.91833 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 8 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.48139 | 0.91935 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00970 | -0.00024 |
| 2 | – | 4 | paired | -0.00787 | -0.00007 |
| 3 | backward_elimination | 5 | paired | -0.00622 | +0.00021 |
| 3 | best_party | 5 | paired | -0.00622 | +0.00021 |
| 3 | cost_aware | 5 | paired | -0.00622 | +0.00021 |
| 3 | diversity_selection | 5 | paired | -0.00622 | +0.00021 |
| 3 | dynamic_selection | 5 | paired | -0.00822 | +0.00023 |
| 3 | equal_weights | 5 | paired | -0.00781 | +0.00026 |
| 3 | exhaustive_selection | 5 | paired | -0.00622 | +0.00021 |
| 3 | forward_selection | 5 | paired | -0.00622 | +0.00021 |
| 3 | learned_weights | 5 | paired | -0.00781 | +0.00026 |
| 3 | stacking | 5 | paired | +0.01577 | -0.00096 |
| 3 | threshold | 5 | paired | -0.00781 | +0.00026 |
| 3 | top_k | 5 | paired | -0.00622 | +0.00021 |
| 6 | – | 5 | paired | -0.00782 | +0.00023 |
| 7 | backward_elimination | 9 | paired | -0.00970 | -0.00024 |
| 7 | best_party | 9 | paired | -0.00970 | -0.00024 |
| 7 | cost_aware | 9 | paired | -0.00970 | -0.00024 |
| 7 | diversity_selection | 9 | paired | -0.00970 | -0.00024 |
| 7 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 7 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 7 | exhaustive_selection | 9 | paired | -0.00970 | -0.00024 |
| 7 | forward_selection | 9 | paired | -0.00970 | -0.00024 |
| 7 | learned_weights | 9 | paired | -0.01130 | -0.00023 |
| 7 | stacking | 9 | paired | +0.01528 | -0.00127 |
| 7 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 7 | top_k | 9 | paired | -0.00970 | -0.00024 |
| 8 | backward_elimination | 4 | paired | -0.00787 | -0.00007 |
| 8 | best_party | 4 | paired | -0.00787 | -0.00007 |
| 8 | cost_aware | 4 | paired | -0.00787 | -0.00007 |
| 8 | diversity_selection | 4 | paired | -0.00787 | -0.00007 |
| 8 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 8 | equal_weights | 4 | paired | -0.01010 | -0.00015 |
| 8 | exhaustive_selection | 4 | paired | -0.00787 | -0.00007 |
| 8 | forward_selection | 4 | paired | -0.00787 | -0.00007 |
| 8 | learned_weights | 4 | paired | -0.01030 | -0.00015 |
| 8 | stacking | 4 | paired | +0.01580 | -0.00109 |
| 8 | threshold | 4 | paired | -0.01010 | -0.00015 |
| 8 | top_k | 4 | paired | -0.00787 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00973 | -0.00004 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00980 | -0.00004 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01561 | -0.00111 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00973 | -0.00004 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00846 | -0.00003 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | -0.00003 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0200 | 0.2242 | – | – | – |
| 2 | – | – | 0.0287 | 0.2852 | – | – | – |
| 3 | – | – | 39.5841 | – | backward_elimination 0.1878, best_party 0.1795, cost_aware 0.1839, diversity_selection 0.1817, dynamic_selection 0.3583, equal_weights 0.3588, exhaustive_selection 0.1764, forward_selection 0.1817, learned_weights 0.3620, stacking 0.3547, threshold 0.3217, top_k 0.1770 | – | – |
| 4 | – | – | 66.2618 | 0.3452 | – | – | – |
| 5 | – | – | 72.4857 | 0.3344 | – | – | – |
| 6 | – | – | 0.0624 | 0.2534 | – | – | – |
| 7 | – | – | 41.5756 | – | backward_elimination 0.2077, best_party 0.1858, cost_aware 0.2107, diversity_selection 0.1895, dynamic_selection 0.3981, equal_weights 0.3873, exhaustive_selection 0.1904, forward_selection 0.1926, learned_weights 0.4011, stacking 0.3874, threshold 0.3931, top_k 0.1949 | – | – |
| 8 | – | – | 76.4138 | – | backward_elimination 0.2060, best_party 0.2263, cost_aware 0.1975, diversity_selection 0.1971, dynamic_selection 0.3993, equal_weights 0.3789, exhaustive_selection 0.1980, forward_selection 0.1983, learned_weights 0.3828, stacking 0.3937, threshold 0.3915, top_k 0.2062 | – | – |
| 9 | – | – | 74.0741 | 0.3545 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
