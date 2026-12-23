# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44407 | 0.67170 |
| 1 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32586 | 0.59543 |
| 1 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43363 | 0.65207 |
| 1 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44407 | 0.67170 |
| 1 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.45009 | 0.68366 |
| 1 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43189 | 0.67275 |
| 1 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44407 | 0.67170 |
| 1 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44407 | 0.67170 |
| 1 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36370 | 0.63833 |
| 1 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.59888 | 0.72325 |
| 1 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43363 | 0.65207 |
| 1 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44407 | 0.67170 |
| 2 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29780 | 0.51632 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30140 | 0.56618 |
| 5 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 6 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 6 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34318 | 0.55907 |
| 6 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48160 | 0.66823 |
| 6 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 6 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51676 | 0.70249 |
| 6 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47822 | 0.69021 |
| 6 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 6 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 6 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43565 | 0.66589 |
| 6 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.62546 | 0.74038 |
| 6 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 6 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.48734 | 0.68609 |
| 7 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32555 | 0.57967 |
| 8 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46964 | 0.68172 |
| 8 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37100 | 0.61062 |
| 8 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46964 | 0.68172 |
| 8 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46964 | 0.68172 |
| 8 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.45825 | 0.68504 |
| 8 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44211 | 0.67817 |
| 8 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46964 | 0.68172 |
| 8 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46964 | 0.68172 |
| 8 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.41382 | 0.65409 |
| 8 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.58856 | 0.72633 |
| 8 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.37100 | 0.61062 |
| 8 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.45687 | 0.68407 |
| 9 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.39814 | +0.41120 |
| 1 | best_party | 9 | paired | +0.27993 | +0.33492 |
| 1 | cost_aware | 9 | paired | +0.38770 | +0.39156 |
| 1 | diversity_selection | 9 | paired | +0.39814 | +0.41120 |
| 1 | dynamic_selection | 9 | paired | +0.40416 | +0.42316 |
| 1 | equal_weights | 9 | paired | +0.38596 | +0.41225 |
| 1 | exhaustive_selection | 9 | paired | +0.39814 | +0.41120 |
| 1 | forward_selection | 9 | paired | +0.39814 | +0.41120 |
| 1 | learned_weights | 9 | paired | +0.31777 | +0.37783 |
| 1 | stacking | 9 | paired | +0.55295 | +0.46275 |
| 1 | threshold | 9 | paired | +0.38770 | +0.39156 |
| 1 | top_k | 9 | paired | +0.39814 | +0.41120 |
| 2 | – | 3 | paired | -0.16774 | -0.16645 |
| 4 | – | 9 | paired | +0.25548 | +0.30567 |
| 6 | backward_elimination | 5 | paired | -0.03130 | -0.02238 |
| 6 | best_party | 5 | paired | -0.17545 | -0.14940 |
| 6 | cost_aware | 5 | paired | -0.03704 | -0.04024 |
| 6 | diversity_selection | 5 | paired | -0.03130 | -0.02238 |
| 6 | dynamic_selection | 5 | paired | -0.00187 | -0.00598 |
| 6 | equal_weights | 5 | paired | -0.04041 | -0.01826 |
| 6 | exhaustive_selection | 5 | paired | -0.03130 | -0.02238 |
| 6 | forward_selection | 5 | paired | -0.03130 | -0.02238 |
| 6 | learned_weights | 5 | paired | -0.08299 | -0.04258 |
| 6 | stacking | 5 | paired | +0.10682 | +0.03192 |
| 6 | threshold | 5 | paired | -0.03130 | -0.02238 |
| 6 | top_k | 5 | paired | -0.03130 | -0.02238 |
| 7 | – | 5 | paired | -0.19309 | -0.12880 |
| 8 | backward_elimination | 3 | paired | +0.00410 | -0.00105 |
| 8 | best_party | 3 | paired | -0.09454 | -0.07216 |
| 8 | cost_aware | 3 | paired | +0.00410 | -0.00105 |
| 8 | diversity_selection | 3 | paired | +0.00410 | -0.00105 |
| 8 | dynamic_selection | 3 | paired | -0.00729 | +0.00226 |
| 8 | equal_weights | 3 | paired | -0.02343 | -0.00461 |
| 8 | exhaustive_selection | 3 | paired | +0.00410 | -0.00105 |
| 8 | forward_selection | 3 | paired | +0.00410 | -0.00105 |
| 8 | learned_weights | 3 | paired | -0.05172 | -0.02868 |
| 8 | stacking | 3 | paired | +0.12302 | +0.04355 |
| 8 | threshold | 3 | paired | -0.09454 | -0.07216 |
| 8 | top_k | 3 | paired | -0.00867 | +0.00129 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12365 | +0.12926 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03512 | +0.00347 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12365 | +0.12926 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12365 | +0.12926 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11939 | +0.13004 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06102 | +0.10219 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11826 | +0.11676 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12365 | +0.12926 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00331 | +0.03779 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13167 | +0.13981 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08729 | +0.09901 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.26093 | +0.17941 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10737 | +0.12979 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 354.8623 | – | backward_elimination 0.1595, best_party 0.0914, cost_aware 0.1010, diversity_selection 0.1792, dynamic_selection 0.3084, equal_weights 0.2443, exhaustive_selection 0.1248, forward_selection 0.2868, learned_weights 0.6434, stacking 0.3068, threshold 0.1765, top_k 0.1795 | 11026432 | – |
| 2 | – | – | 0.0352 | 0.1105 | – | 1449984 | – |
| 3 | – | – | 61.8523 | 0.1227 | – | – | – |
| 4 | – | – | 0.0341 | 0.1037 | – | 1224704 | – |
| 5 | – | – | 86.2667 | 0.1409 | – | – | – |
| 6 | – | – | 352.9715 | – | backward_elimination 0.1423, best_party 0.0354, cost_aware 0.1023, diversity_selection 0.2343, dynamic_selection 0.2549, equal_weights 0.2302, exhaustive_selection 0.2199, forward_selection 0.2632, learned_weights 0.2385, stacking 0.1844, threshold 0.2610, top_k 0.1747 | 10870784 | – |
| 7 | – | – | 0.0213 | 0.0762 | – | 1454080 | – |
| 8 | – | – | 293.5024 | – | backward_elimination 0.2081, best_party 0.0664, cost_aware 0.1841, diversity_selection 0.1720, dynamic_selection 0.3309, equal_weights 0.2987, exhaustive_selection 0.2654, forward_selection 0.1854, learned_weights 0.3166, stacking 0.2984, threshold 0.0660, top_k 0.2459 | 11378688 | – |
| 9 | – | – | 1.8014 | 0.3415 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
