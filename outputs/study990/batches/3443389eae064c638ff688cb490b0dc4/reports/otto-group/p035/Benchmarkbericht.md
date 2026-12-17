# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46787 | 0.54016 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46787 | 0.54016 |
| 4 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46787 | 0.54016 |
| 4 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51872 | 0.64399 |
| 4 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48232 | 0.55899 |
| 4 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51985 | 0.66217 |
| 4 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 4 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48922 | 0.55842 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49104 | 0.58024 |
| 7 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46506 | 0.55640 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.45785 | 0.53975 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50508 | 0.63696 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46931 | 0.55422 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51438 | 0.65845 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48788 | 0.57111 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49104 | 0.58024 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49104 | 0.58024 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51305 | 0.64051 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50131 | 0.59017 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53054 | 0.66257 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.49994 | 0.57070 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.06442 | -0.07288 |
| 4 | backward_elimination | 1 | paired | -0.04308 | -0.05462 |
| 4 | best_party | 1 | paired | -0.06442 | -0.07288 |
| 4 | cost_aware | 1 | paired | -0.06442 | -0.07288 |
| 4 | diversity_selection | 1 | paired | -0.04308 | -0.05462 |
| 4 | dynamic_selection | 1 | paired | -0.01357 | +0.03095 |
| 4 | equal_weights | 1 | paired | -0.04308 | -0.05462 |
| 4 | exhaustive_selection | 1 | paired | -0.04308 | -0.05462 |
| 4 | forward_selection | 1 | paired | -0.04308 | -0.05462 |
| 4 | learned_weights | 1 | paired | -0.04997 | -0.05406 |
| 4 | stacking | 1 | paired | -0.01244 | +0.04913 |
| 4 | threshold | 1 | paired | -0.04308 | -0.05462 |
| 4 | top_k | 1 | paired | -0.04308 | -0.05462 |
| 6 | – | 5 | paired | -0.04728 | -0.03693 |
| 7 | – | 3 | paired | -0.06592 | -0.05713 |
| 8 | backward_elimination | 3 | paired | -0.04310 | -0.04242 |
| 8 | best_party | 3 | paired | -0.07313 | -0.07377 |
| 8 | cost_aware | 3 | paired | -0.04310 | -0.04242 |
| 8 | diversity_selection | 3 | paired | -0.04310 | -0.04242 |
| 8 | dynamic_selection | 3 | paired | -0.02590 | +0.02343 |
| 8 | equal_weights | 3 | paired | -0.04310 | -0.04242 |
| 8 | exhaustive_selection | 3 | paired | -0.04310 | -0.04242 |
| 8 | forward_selection | 3 | paired | -0.04310 | -0.04242 |
| 8 | learned_weights | 3 | paired | -0.06167 | -0.05931 |
| 8 | stacking | 3 | paired | -0.01660 | +0.04493 |
| 8 | threshold | 3 | paired | -0.04310 | -0.04242 |
| 8 | top_k | 3 | paired | -0.04310 | -0.04242 |
| 9 | backward_elimination | 5 | paired | -0.03838 | -0.04646 |
| 9 | best_party | 5 | paired | -0.04728 | -0.03693 |
| 9 | cost_aware | 5 | paired | -0.04728 | -0.03693 |
| 9 | diversity_selection | 5 | paired | -0.03838 | -0.04646 |
| 9 | dynamic_selection | 5 | paired | -0.02527 | +0.02335 |
| 9 | equal_weights | 5 | paired | -0.03838 | -0.04646 |
| 9 | exhaustive_selection | 5 | paired | -0.03838 | -0.04646 |
| 9 | forward_selection | 5 | paired | -0.03838 | -0.04646 |
| 9 | learned_weights | 5 | paired | -0.03700 | -0.02699 |
| 9 | stacking | 5 | paired | -0.00777 | +0.04541 |
| 9 | threshold | 5 | paired | -0.03838 | -0.04646 |
| 9 | top_k | 5 | paired | -0.03838 | -0.04646 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01227 | +0.04649 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02158 | +0.02591 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06161 | -0.06119 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05921 | -0.05565 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04955 | -0.04678 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05160 | -0.05074 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04152 | -0.04783 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4859 | 0.3219 | – | – | – |
| 2 | – | – | 0.0343 | 0.2127 | – | 2060288 | – |
| 3 | – | – | 0.5157 | 0.3126 | – | – | – |
| 4 | – | – | 0.3377 | – | backward_elimination 0.3162, best_party 0.1362, cost_aware 0.1382, diversity_selection 0.2715, dynamic_selection 0.3493, equal_weights 0.2747, exhaustive_selection 0.3024, forward_selection 0.3094, learned_weights 0.2943, stacking 0.2614, threshold 0.3518, top_k 0.3067 | 12480512 | – |
| 5 | – | – | 0.4610 | 0.4810 | – | – | – |
| 6 | – | – | 0.0343 | 0.1737 | – | 1900544 | – |
| 7 | – | – | 0.0361 | 0.1826 | – | 3489792 | – |
| 8 | – | – | 0.4310 | – | backward_elimination 0.2717, best_party 0.1302, cost_aware 0.2926, diversity_selection 0.4197, dynamic_selection 0.3294, equal_weights 0.2396, exhaustive_selection 0.2558, forward_selection 0.2694, learned_weights 0.2678, stacking 0.2595, threshold 0.2923, top_k 0.3018 | 13549568 | – |
| 9 | – | – | 0.4506 | – | backward_elimination 0.3132, best_party 0.1654, cost_aware 0.1244, diversity_selection 0.2942, dynamic_selection 0.3234, equal_weights 0.3801, exhaustive_selection 0.2472, forward_selection 0.3165, learned_weights 0.3574, stacking 0.2785, threshold 0.4243, top_k 0.2960 | 11051008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
