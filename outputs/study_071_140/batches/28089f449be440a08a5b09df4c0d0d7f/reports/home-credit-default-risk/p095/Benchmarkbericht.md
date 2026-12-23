# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91930 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47959 | 0.91932 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50701 | 0.91831 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48038 | 0.91929 |
| 2 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 3 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 4 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48035 | 0.91919 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50088 | 0.91791 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48158 | 0.91932 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47994 | 0.91917 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47936 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47936 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50541 | 0.91831 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47936 | 0.91922 |
| 8 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48116 | 0.91924 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00889 | -0.00013 |
| 1 | best_party | 3 | paired | -0.00889 | -0.00013 |
| 1 | cost_aware | 3 | paired | -0.00889 | -0.00013 |
| 1 | diversity_selection | 3 | paired | -0.00889 | -0.00013 |
| 1 | dynamic_selection | 3 | paired | -0.00989 | -0.00011 |
| 1 | equal_weights | 3 | paired | -0.00969 | -0.00013 |
| 1 | exhaustive_selection | 3 | paired | -0.00889 | -0.00013 |
| 1 | forward_selection | 3 | paired | -0.00889 | -0.00013 |
| 1 | learned_weights | 3 | paired | -0.00968 | -0.00010 |
| 1 | stacking | 3 | paired | +0.01774 | -0.00111 |
| 1 | threshold | 3 | paired | -0.00969 | -0.00013 |
| 1 | top_k | 3 | paired | -0.00889 | -0.00013 |
| 2 | – | 9 | paired | -0.00910 | -0.00026 |
| 4 | – | 3 | paired | -0.00892 | -0.00023 |
| 5 | backward_elimination | 6 | paired | -0.00560 | +0.00028 |
| 5 | best_party | 6 | paired | -0.00560 | +0.00028 |
| 5 | cost_aware | 6 | paired | -0.00560 | +0.00028 |
| 5 | diversity_selection | 6 | paired | -0.00560 | +0.00028 |
| 5 | dynamic_selection | 6 | paired | -0.00803 | +0.00020 |
| 5 | equal_weights | 6 | paired | -0.00782 | +0.00021 |
| 5 | exhaustive_selection | 6 | paired | -0.00560 | +0.00028 |
| 5 | forward_selection | 6 | paired | -0.00560 | +0.00028 |
| 5 | learned_weights | 6 | paired | -0.00782 | +0.00021 |
| 5 | stacking | 6 | paired | +0.01369 | -0.00114 |
| 5 | threshold | 6 | paired | -0.00782 | +0.00021 |
| 5 | top_k | 6 | paired | -0.00560 | +0.00028 |
| 7 | – | 6 | paired | -0.00724 | +0.00013 |
| 8 | backward_elimination | 9 | paired | -0.00910 | -0.00026 |
| 8 | best_party | 9 | paired | -0.00910 | -0.00026 |
| 8 | cost_aware | 9 | paired | -0.00910 | -0.00026 |
| 8 | diversity_selection | 9 | paired | -0.00910 | -0.00026 |
| 8 | dynamic_selection | 9 | paired | -0.01089 | -0.00021 |
| 8 | equal_weights | 9 | paired | -0.01091 | -0.00028 |
| 8 | exhaustive_selection | 9 | paired | -0.00910 | -0.00026 |
| 8 | forward_selection | 9 | paired | -0.00910 | -0.00026 |
| 8 | learned_weights | 9 | paired | -0.01090 | -0.00026 |
| 8 | stacking | 9 | paired | +0.01514 | -0.00119 |
| 8 | threshold | 9 | paired | -0.01091 | -0.00028 |
| 8 | top_k | 9 | paired | -0.00910 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00947 | -0.00007 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00947 | -0.00005 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00947 | -0.00007 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00960 | -0.00004 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01553 | -0.00114 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00787 | -0.00004 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00842 | -0.00012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 48.9776 | – | backward_elimination 0.1856, best_party 0.1729, cost_aware 0.1661, diversity_selection 0.1649, dynamic_selection 0.3406, equal_weights 0.3327, exhaustive_selection 0.1707, forward_selection 0.1620, learned_weights 0.3172, stacking 0.3231, threshold 0.3184, top_k 0.1639 | – | – |
| 2 | – | – | 0.0296 | 0.2834 | – | – | – |
| 3 | – | – | 67.9640 | 0.4190 | – | – | – |
| 4 | – | – | 0.0173 | 0.2278 | – | – | – |
| 5 | – | – | 39.8526 | – | backward_elimination 0.1663, best_party 0.1637, cost_aware 0.1854, diversity_selection 0.1623, dynamic_selection 0.3349, equal_weights 0.3241, exhaustive_selection 0.1596, forward_selection 0.1621, learned_weights 0.3265, stacking 0.3265, threshold 0.3245, top_k 0.1677 | – | – |
| 6 | – | – | 71.7848 | 0.3342 | – | – | – |
| 7 | – | – | 0.0270 | 0.3170 | – | – | – |
| 8 | – | – | 42.6838 | – | backward_elimination 0.1688, best_party 0.1619, cost_aware 0.1621, diversity_selection 0.1791, dynamic_selection 0.3300, equal_weights 0.3283, exhaustive_selection 0.1661, forward_selection 0.1636, learned_weights 0.3250, stacking 0.3228, threshold 0.3248, top_k 0.1629 | – | – |
| 9 | – | – | 74.4065 | 0.3659 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
