# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47963 | 0.91875 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47916 | 0.91922 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.49230 | 0.91846 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48710 | 0.91779 |
| 4 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48368 | 0.91789 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48319 | 0.91818 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02843 | +0.00132 |
| 3 | backward_elimination | 1 | paired | -0.02909 | +0.00182 |
| 3 | best_party | 1 | paired | -0.02095 | +0.00036 |
| 3 | cost_aware | 1 | paired | -0.02095 | +0.00036 |
| 3 | diversity_selection | 1 | paired | -0.02095 | +0.00036 |
| 3 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 3 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 3 | exhaustive_selection | 1 | paired | -0.02095 | +0.00036 |
| 3 | forward_selection | 1 | paired | -0.02095 | +0.00036 |
| 3 | learned_weights | 1 | paired | -0.02890 | +0.00179 |
| 3 | stacking | 1 | paired | -0.01575 | +0.00102 |
| 3 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 3 | top_k | 1 | paired | -0.02095 | +0.00036 |
| 4 | – | 7 | paired | -0.02708 | +0.00107 |
| 5 | backward_elimination | 7 | paired | -0.02708 | +0.00107 |
| 5 | best_party | 7 | paired | -0.02708 | +0.00107 |
| 5 | cost_aware | 7 | paired | -0.02708 | +0.00107 |
| 5 | diversity_selection | 7 | paired | -0.02708 | +0.00107 |
| 5 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 5 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 5 | exhaustive_selection | 7 | paired | -0.02708 | +0.00107 |
| 5 | forward_selection | 7 | paired | -0.02708 | +0.00107 |
| 5 | learned_weights | 7 | paired | -0.02708 | +0.00107 |
| 5 | stacking | 7 | paired | -0.02709 | +0.00106 |
| 5 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 5 | top_k | 7 | paired | -0.02708 | +0.00107 |
| 8 | – | 6 | paired | -0.02870 | +0.00332 |
| 9 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 9 | best_party | 6 | paired | -0.02448 | +0.00223 |
| 9 | cost_aware | 6 | paired | -0.02448 | +0.00223 |
| 9 | diversity_selection | 6 | paired | -0.02448 | +0.00223 |
| 9 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 9 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 9 | exhaustive_selection | 6 | paired | -0.02448 | +0.00223 |
| 9 | forward_selection | 6 | paired | -0.02448 | +0.00223 |
| 9 | learned_weights | 6 | paired | -0.02870 | +0.00330 |
| 9 | stacking | 6 | paired | -0.02399 | +0.00193 |
| 9 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 9 | top_k | 6 | paired | -0.02448 | +0.00223 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02823 | +0.00205 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02807 | +0.00190 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00207 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02228 | +0.00134 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02417 | +0.00122 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 423.6866 | 0.9424 | – | – | – |
| 2 | – | – | 0.1151 | 0.7361 | – | 7430144 | – |
| 3 | – | – | 1523.2453 | – | backward_elimination 0.8136, best_party 0.5718, cost_aware 0.2317, diversity_selection 0.5860, dynamic_selection 1.7606, equal_weights 1.6666, exhaustive_selection 0.3420, forward_selection 0.3641, learned_weights 1.5664, stacking 1.7486, threshold 1.3078, top_k 0.3743 | 23973888 | – |
| 4 | – | – | 0.0942 | 0.5970 | – | 7180288 | – |
| 5 | – | – | 543.8369 | – | backward_elimination 0.6518, best_party 0.3694, cost_aware 0.2676, diversity_selection 0.5846, dynamic_selection 1.4590, equal_weights 1.9663, exhaustive_selection 0.5267, forward_selection 0.3236, learned_weights 1.6592, stacking 1.3489, threshold 1.5692, top_k 0.2621 | 35549184 | – |
| 6 | – | – | 531.3408 | 1.4387 | – | – | – |
| 7 | – | – | 574.9889 | 1.5334 | – | – | – |
| 8 | – | – | 0.1108 | 0.5425 | – | 7372800 | – |
| 9 | – | – | 336.0731 | – | backward_elimination 0.2941, best_party 0.3361, cost_aware 0.2621, diversity_selection 0.3890, dynamic_selection 2.1283, equal_weights 2.0374, exhaustive_selection 0.2408, forward_selection 0.6038, learned_weights 2.2426, stacking 1.4341, threshold 1.3707, top_k 0.4634 | 35983360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
