# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32321 | 0.39625 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35390 | 0.39973 |
| 6 | otto-group | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40668 | 0.45806 |
| 6 | otto-group | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34081 | 0.39423 |
| 6 | otto-group | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40683 | 0.46824 |
| 6 | otto-group | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40683 | 0.46824 |
| 6 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47306 | 0.63728 |
| 6 | otto-group | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40668 | 0.45806 |
| 6 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40683 | 0.46824 |
| 6 | otto-group | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40683 | 0.46824 |
| 6 | otto-group | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40681 | 0.45976 |
| 6 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56236 | 0.68665 |
| 6 | otto-group | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40668 | 0.45806 |
| 6 | otto-group | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40668 | 0.45806 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41898 | 0.47035 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35198 | 0.44788 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46409 | 0.62371 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41898 | 0.47035 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42179 | 0.49079 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41686 | 0.47455 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58141 | 0.69255 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42005 | 0.47309 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42179 | 0.49079 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33275 | 0.41694 |
| 9 | otto-group | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41585 | 0.50057 |
| 9 | otto-group | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37636 | 0.49709 |
| 9 | otto-group | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42451 | 0.52642 |
| 9 | otto-group | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42451 | 0.52642 |
| 9 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46214 | 0.64019 |
| 9 | otto-group | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41585 | 0.50057 |
| 9 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42451 | 0.52642 |
| 9 | otto-group | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42451 | 0.52642 |
| 9 | otto-group | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41597 | 0.51495 |
| 9 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55938 | 0.68520 |
| 9 | otto-group | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37636 | 0.49709 |
| 9 | otto-group | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41585 | 0.50057 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.20777 | -0.21728 |
| 5 | – | 4 | paired | -0.18442 | -0.21744 |
| 6 | backward_elimination | 1 | paired | -0.12561 | -0.15498 |
| 6 | best_party | 1 | paired | -0.19148 | -0.21881 |
| 6 | cost_aware | 1 | paired | -0.12546 | -0.14480 |
| 6 | diversity_selection | 1 | paired | -0.12546 | -0.14480 |
| 6 | dynamic_selection | 1 | paired | -0.05923 | +0.02424 |
| 6 | equal_weights | 1 | paired | -0.12561 | -0.15498 |
| 6 | exhaustive_selection | 1 | paired | -0.12546 | -0.14480 |
| 6 | forward_selection | 1 | paired | -0.12546 | -0.14480 |
| 6 | learned_weights | 1 | paired | -0.12548 | -0.15328 |
| 6 | stacking | 1 | paired | +0.03007 | +0.07361 |
| 6 | threshold | 1 | paired | -0.12561 | -0.15498 |
| 6 | top_k | 1 | paired | -0.12561 | -0.15498 |
| 7 | backward_elimination | 4 | paired | -0.11934 | -0.14682 |
| 7 | best_party | 4 | paired | -0.18634 | -0.16928 |
| 7 | cost_aware | 4 | paired | -0.11652 | -0.12637 |
| 7 | diversity_selection | 4 | paired | -0.11652 | -0.12637 |
| 7 | dynamic_selection | 4 | paired | -0.07422 | +0.00654 |
| 7 | equal_weights | 4 | paired | -0.11934 | -0.14682 |
| 7 | exhaustive_selection | 4 | paired | -0.11652 | -0.12637 |
| 7 | forward_selection | 4 | paired | -0.11652 | -0.12637 |
| 7 | learned_weights | 4 | paired | -0.12146 | -0.14261 |
| 7 | stacking | 4 | paired | +0.04310 | +0.07539 |
| 7 | threshold | 4 | paired | -0.11827 | -0.14407 |
| 7 | top_k | 4 | paired | -0.11652 | -0.12637 |
| 8 | – | 1 | paired | -0.19954 | -0.19611 |
| 9 | backward_elimination | 3 | paired | -0.11513 | -0.11296 |
| 9 | best_party | 3 | paired | -0.15463 | -0.11644 |
| 9 | cost_aware | 3 | paired | -0.10648 | -0.08710 |
| 9 | diversity_selection | 3 | paired | -0.10648 | -0.08710 |
| 9 | dynamic_selection | 3 | paired | -0.06885 | +0.02666 |
| 9 | equal_weights | 3 | paired | -0.11513 | -0.11296 |
| 9 | exhaustive_selection | 3 | paired | -0.10648 | -0.08710 |
| 9 | forward_selection | 3 | paired | -0.10648 | -0.08710 |
| 9 | learned_weights | 3 | paired | -0.11501 | -0.09858 |
| 9 | stacking | 3 | paired | +0.02839 | +0.07167 |
| 9 | threshold | 3 | paired | -0.15463 | -0.11644 |
| 9 | top_k | 3 | paired | -0.11513 | -0.11296 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06743 | +0.01915 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12003 | -0.13825 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19724 | -0.21027 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03385 | +0.07356 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12003 | -0.13825 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13283 | -0.13849 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11615 | -0.11942 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12065 | -0.13149 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11909 | -0.13144 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17748 | -0.16817 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5715 | 0.3647 | – | – | – |
| 2 | – | – | 0.0353 | 0.1150 | – | 4153344 | – |
| 3 | – | – | 0.3935 | 0.2933 | – | – | – |
| 4 | – | – | 0.4175 | 0.3194 | – | – | – |
| 5 | – | – | 0.0239 | 0.1182 | – | 2551808 | – |
| 6 | – | – | 0.6273 | – | backward_elimination 0.4561, best_party 0.0857, cost_aware 0.2511, diversity_selection 0.2369, dynamic_selection 0.3401, equal_weights 0.3443, exhaustive_selection 0.2075, forward_selection 0.2239, learned_weights 0.3546, stacking 0.4357, threshold 0.3775, top_k 0.4345 | 11931648 | – |
| 7 | – | – | 0.5973 | – | backward_elimination 0.3619, best_party 0.0814, cost_aware 0.2549, diversity_selection 0.2606, dynamic_selection 0.3632, equal_weights 0.4138, exhaustive_selection 0.1965, forward_selection 0.2170, learned_weights 0.3516, stacking 0.3645, threshold 0.3052, top_k 0.4195 | 11112448 | – |
| 8 | – | – | 0.0220 | 0.0919 | – | 1433600 | – |
| 9 | – | – | 0.6113 | – | backward_elimination 0.4123, best_party 0.1040, cost_aware 0.2381, diversity_selection 0.2623, dynamic_selection 0.4113, equal_weights 0.3944, exhaustive_selection 0.2719, forward_selection 0.2172, learned_weights 0.4160, stacking 0.4242, threshold 0.0581, top_k 0.3500 | 13025280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
