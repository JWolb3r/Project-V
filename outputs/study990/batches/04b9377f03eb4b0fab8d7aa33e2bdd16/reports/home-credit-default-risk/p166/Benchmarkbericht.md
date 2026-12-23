# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 4 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48517 | 0.91774 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47997 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48659 | 0.91848 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50377 | 0.91485 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47937 | 0.91926 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49081 | 0.91805 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49570 | 0.91622 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47896 | 0.91922 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48410 | 0.91856 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.48184 | 0.91887 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.02708 | +0.00107 |
| 3 | – | 1 | paired | -0.00428 | -0.00259 |
| 4 | – | 5 | paired | -0.02250 | +0.00179 |
| 7 | backward_elimination | 1 | paired | -0.00428 | -0.00259 |
| 7 | best_party | 1 | paired | -0.00428 | -0.00259 |
| 7 | cost_aware | 1 | paired | -0.00428 | -0.00259 |
| 7 | diversity_selection | 1 | paired | -0.00428 | -0.00259 |
| 7 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 7 | equal_weights | 1 | paired | -0.02909 | +0.00182 |
| 7 | exhaustive_selection | 1 | paired | -0.00428 | -0.00259 |
| 7 | forward_selection | 1 | paired | -0.00428 | -0.00259 |
| 7 | learned_weights | 1 | paired | -0.02808 | +0.00184 |
| 7 | stacking | 1 | paired | -0.02146 | +0.00104 |
| 7 | threshold | 1 | paired | -0.02909 | +0.00182 |
| 7 | top_k | 1 | paired | -0.00428 | -0.00259 |
| 8 | backward_elimination | 5 | paired | -0.01197 | +0.00026 |
| 8 | best_party | 5 | paired | -0.01197 | +0.00026 |
| 8 | cost_aware | 5 | paired | -0.01197 | +0.00026 |
| 8 | diversity_selection | 5 | paired | -0.01197 | +0.00026 |
| 8 | dynamic_selection | 5 | paired | -0.02870 | +0.00332 |
| 8 | equal_weights | 5 | paired | -0.02870 | +0.00332 |
| 8 | exhaustive_selection | 5 | paired | -0.01197 | +0.00026 |
| 8 | forward_selection | 5 | paired | -0.01197 | +0.00026 |
| 8 | learned_weights | 5 | paired | -0.02830 | +0.00330 |
| 8 | stacking | 5 | paired | -0.01686 | +0.00210 |
| 8 | threshold | 5 | paired | -0.02870 | +0.00332 |
| 8 | top_k | 5 | paired | -0.01197 | +0.00026 |
| 9 | backward_elimination | 6 | paired | -0.02421 | +0.00067 |
| 9 | best_party | 6 | paired | -0.02421 | +0.00067 |
| 9 | cost_aware | 6 | paired | -0.02421 | +0.00067 |
| 9 | diversity_selection | 6 | paired | -0.02421 | +0.00067 |
| 9 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 9 | equal_weights | 6 | paired | -0.02708 | +0.00107 |
| 9 | exhaustive_selection | 6 | paired | -0.02421 | +0.00067 |
| 9 | forward_selection | 6 | paired | -0.02421 | +0.00067 |
| 9 | learned_weights | 6 | paired | -0.02710 | +0.00102 |
| 9 | stacking | 6 | paired | -0.02195 | +0.00036 |
| 9 | threshold | 6 | paired | -0.02708 | +0.00107 |
| 9 | top_k | 6 | paired | -0.02421 | +0.00067 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02009 | +0.00117 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00207 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02783 | +0.00205 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01349 | -0.00055 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00207 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01795 | +0.00009 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 559.2360 | 1.0884 | – | – | – |
| 2 | – | – | 0.1326 | 0.7581 | – | 7815168 | – |
| 3 | – | – | 0.1643 | 0.9979 | – | 7770112 | – |
| 4 | – | – | 0.1456 | 0.7131 | – | 7376896 | – |
| 5 | – | – | 451.4468 | 0.9213 | – | – | – |
| 6 | – | – | 609.5991 | 1.7973 | – | – | – |
| 7 | – | – | 609.8041 | – | backward_elimination 0.4927, best_party 0.4691, cost_aware 0.5935, diversity_selection 0.7248, dynamic_selection 1.3479, equal_weights 1.6900, exhaustive_selection 0.6073, forward_selection 0.4220, learned_weights 1.6271, stacking 1.3674, threshold 1.4187, top_k 0.5647 | 22622208 | – |
| 8 | – | – | 981.9985 | – | backward_elimination 0.5030, best_party 0.6324, cost_aware 0.9217, diversity_selection 0.7223, dynamic_selection 1.8979, equal_weights 1.2354, exhaustive_selection 0.3174, forward_selection 0.5452, learned_weights 1.3860, stacking 1.1838, threshold 1.3446, top_k 0.6126 | 35377152 | – |
| 9 | – | – | 419.2533 | – | backward_elimination 0.3300, best_party 0.3208, cost_aware 0.2959, diversity_selection 0.3936, dynamic_selection 1.5276, equal_weights 1.3728, exhaustive_selection 0.4330, forward_selection 0.4336, learned_weights 0.9925, stacking 1.7128, threshold 2.1173, top_k 0.6415 | 35164160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
