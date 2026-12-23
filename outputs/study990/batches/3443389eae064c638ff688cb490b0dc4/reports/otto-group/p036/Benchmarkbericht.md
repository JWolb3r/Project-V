# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.45785 | 0.53975 |
| 2 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50508 | 0.63696 |
| 2 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46931 | 0.55422 |
| 2 | otto-group | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51438 | 0.65845 |
| 2 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 2 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48788 | 0.57111 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46787 | 0.54016 |
| 5 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46787 | 0.54016 |
| 5 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51872 | 0.64399 |
| 5 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48232 | 0.55899 |
| 5 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51985 | 0.66217 |
| 5 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48922 | 0.55842 |
| 6 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46787 | 0.54016 |
| 7 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49104 | 0.58024 |
| 8 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49104 | 0.58024 |
| 8 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49104 | 0.58024 |
| 8 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51305 | 0.64051 |
| 8 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50131 | 0.59017 |
| 8 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53054 | 0.66257 |
| 8 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 8 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.46506 | 0.55640 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.04310 | -0.04242 |
| 2 | best_party | 3 | paired | -0.07313 | -0.07377 |
| 2 | cost_aware | 3 | paired | -0.04310 | -0.04242 |
| 2 | diversity_selection | 3 | paired | -0.04310 | -0.04242 |
| 2 | dynamic_selection | 3 | paired | -0.02590 | +0.02343 |
| 2 | equal_weights | 3 | paired | -0.04310 | -0.04242 |
| 2 | exhaustive_selection | 3 | paired | -0.04310 | -0.04242 |
| 2 | forward_selection | 3 | paired | -0.04310 | -0.04242 |
| 2 | learned_weights | 3 | paired | -0.06167 | -0.05931 |
| 2 | stacking | 3 | paired | -0.01660 | +0.04493 |
| 2 | threshold | 3 | paired | -0.04310 | -0.04242 |
| 2 | top_k | 3 | paired | -0.04310 | -0.04242 |
| 5 | backward_elimination | 1 | paired | -0.04308 | -0.05462 |
| 5 | best_party | 1 | paired | -0.06442 | -0.07288 |
| 5 | cost_aware | 1 | paired | -0.06442 | -0.07288 |
| 5 | diversity_selection | 1 | paired | -0.04308 | -0.05462 |
| 5 | dynamic_selection | 1 | paired | -0.01357 | +0.03095 |
| 5 | equal_weights | 1 | paired | -0.04308 | -0.05462 |
| 5 | exhaustive_selection | 1 | paired | -0.04308 | -0.05462 |
| 5 | forward_selection | 1 | paired | -0.04308 | -0.05462 |
| 5 | learned_weights | 1 | paired | -0.04997 | -0.05406 |
| 5 | stacking | 1 | paired | -0.01244 | +0.04913 |
| 5 | threshold | 1 | paired | -0.04308 | -0.05462 |
| 5 | top_k | 1 | paired | -0.04308 | -0.05462 |
| 6 | – | 1 | paired | -0.06442 | -0.07288 |
| 7 | – | 4 | paired | -0.04728 | -0.03693 |
| 8 | backward_elimination | 4 | paired | -0.03838 | -0.04646 |
| 8 | best_party | 4 | paired | -0.04728 | -0.03693 |
| 8 | cost_aware | 4 | paired | -0.04728 | -0.03693 |
| 8 | diversity_selection | 4 | paired | -0.03838 | -0.04646 |
| 8 | dynamic_selection | 4 | paired | -0.02527 | +0.02335 |
| 8 | equal_weights | 4 | paired | -0.03838 | -0.04646 |
| 8 | exhaustive_selection | 4 | paired | -0.03838 | -0.04646 |
| 8 | forward_selection | 4 | paired | -0.03838 | -0.04646 |
| 8 | learned_weights | 4 | paired | -0.03700 | -0.02699 |
| 8 | stacking | 4 | paired | -0.00777 | +0.04541 |
| 8 | threshold | 4 | paired | -0.03838 | -0.04646 |
| 8 | top_k | 4 | paired | -0.03838 | -0.04646 |
| 9 | – | 3 | paired | -0.06592 | -0.05713 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04955 | -0.04678 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05160 | -0.05074 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01227 | +0.04649 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05921 | -0.05565 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02158 | +0.02591 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06161 | -0.06119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4999 | 0.2990 | – | – | – |
| 2 | – | – | 0.3519 | – | backward_elimination 0.3618, best_party 0.1411, cost_aware 0.4096, diversity_selection 0.2902, dynamic_selection 0.2905, equal_weights 0.3279, exhaustive_selection 0.3070, forward_selection 0.3264, learned_weights 0.2954, stacking 0.3239, threshold 0.3725, top_k 0.2470 | 13594624 | – |
| 3 | – | – | 0.5178 | 0.4563 | – | – | – |
| 4 | – | – | 0.4220 | 0.3556 | – | – | – |
| 5 | – | – | 0.4177 | – | backward_elimination 0.2659, best_party 0.1316, cost_aware 0.1644, diversity_selection 0.4432, dynamic_selection 0.4126, equal_weights 0.2811, exhaustive_selection 0.2960, forward_selection 0.3137, learned_weights 0.2960, stacking 0.3055, threshold 0.3161, top_k 0.3391 | 12722176 | – |
| 6 | – | – | 0.0460 | 0.1932 | – | 2240512 | – |
| 7 | – | – | 0.0443 | 0.2606 | – | 1413120 | – |
| 8 | – | – | 0.3682 | – | backward_elimination 0.3928, best_party 0.1471, cost_aware 0.1606, diversity_selection 0.3132, dynamic_selection 0.4083, equal_weights 0.2863, exhaustive_selection 0.3142, forward_selection 0.2836, learned_weights 0.3038, stacking 0.2818, threshold 0.2684, top_k 0.2545 | 11051008 | – |
| 9 | – | – | 0.0385 | 0.1652 | – | 3182592 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
