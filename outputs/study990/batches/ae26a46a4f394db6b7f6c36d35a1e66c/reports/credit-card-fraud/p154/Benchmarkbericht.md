# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.68851 | 0.99781 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83882 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84172 | 0.99935 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83604 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83882 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65357 | 0.99889 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.72748 | 0.99903 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90265 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90265 | 0.99951 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 5 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89442 | 0.99946 |
| 6 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 7 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61781 | 0.99853 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80612 | 0.99925 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 8 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84661 | 0.99933 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.21615 | -0.00177 |
| 2 | backward_elimination | 3 | paired | -0.03734 | -0.00005 |
| 2 | best_party | 3 | paired | -0.03734 | -0.00005 |
| 2 | cost_aware | 3 | paired | -0.03734 | -0.00005 |
| 2 | diversity_selection | 3 | paired | -0.03734 | -0.00005 |
| 2 | dynamic_selection | 3 | paired | -0.04791 | -0.00005 |
| 2 | equal_weights | 3 | paired | -0.04514 | -0.00005 |
| 2 | exhaustive_selection | 3 | paired | -0.03734 | -0.00005 |
| 2 | forward_selection | 3 | paired | -0.03734 | -0.00005 |
| 2 | learned_weights | 3 | paired | -0.04223 | -0.00004 |
| 2 | stacking | 3 | paired | -0.04791 | -0.00005 |
| 2 | threshold | 3 | paired | -0.04514 | -0.00005 |
| 2 | top_k | 3 | paired | -0.03734 | -0.00005 |
| 5 | backward_elimination | 6 | paired | -0.01261 | -0.00009 |
| 5 | best_party | 6 | paired | -0.01261 | -0.00009 |
| 5 | cost_aware | 6 | paired | -0.01261 | -0.00009 |
| 5 | diversity_selection | 6 | paired | -0.01261 | -0.00009 |
| 5 | dynamic_selection | 6 | paired | -0.25346 | -0.00065 |
| 5 | equal_weights | 6 | paired | -0.17955 | -0.00051 |
| 5 | exhaustive_selection | 6 | paired | -0.01261 | -0.00009 |
| 5 | forward_selection | 6 | paired | -0.01261 | -0.00009 |
| 5 | learned_weights | 6 | paired | -0.00437 | -0.00004 |
| 5 | stacking | 6 | paired | -0.00437 | -0.00004 |
| 5 | threshold | 6 | paired | -0.01261 | -0.00009 |
| 5 | top_k | 6 | paired | -0.01261 | -0.00009 |
| 7 | – | 6 | paired | -0.28922 | -0.00102 |
| 8 | backward_elimination | 4 | paired | -0.03289 | -0.00012 |
| 8 | best_party | 4 | paired | -0.03289 | -0.00012 |
| 8 | cost_aware | 4 | paired | -0.03289 | -0.00012 |
| 8 | diversity_selection | 4 | paired | -0.03289 | -0.00012 |
| 8 | dynamic_selection | 4 | paired | -0.11240 | -0.00035 |
| 8 | equal_weights | 4 | paired | -0.09854 | -0.00033 |
| 8 | exhaustive_selection | 4 | paired | -0.03289 | -0.00012 |
| 8 | forward_selection | 4 | paired | -0.03289 | -0.00012 |
| 8 | learned_weights | 4 | paired | -0.03289 | -0.00012 |
| 8 | stacking | 4 | paired | -0.09291 | -0.00030 |
| 8 | threshold | 4 | paired | -0.03289 | -0.00012 |
| 8 | top_k | 4 | paired | -0.03289 | -0.00012 |
| 9 | – | 3 | paired | -0.03734 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03021 | -0.00009 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10774 | -0.00030 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04840 | -0.00013 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18090 | -0.00095 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02650 | -0.00006 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13792 | -0.00035 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02761 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0370 | 0.2689 | – | 8019968 | – |
| 2 | – | – | 247.1080 | – | backward_elimination 0.1166, best_party 0.1166, cost_aware 0.0987, diversity_selection 0.1264, dynamic_selection 0.2203, equal_weights 0.2912, exhaustive_selection 0.1158, forward_selection 0.1783, learned_weights 0.2124, stacking 0.2308, threshold 0.1735, top_k 0.0873 | 10244096 | – |
| 3 | – | – | 12.0344 | 0.2369 | – | – | – |
| 4 | – | – | 15.9904 | 0.2743 | – | – | – |
| 5 | – | – | 152.3158 | – | backward_elimination 0.1206, best_party 0.1092, cost_aware 0.0862, diversity_selection 0.1053, dynamic_selection 0.1885, equal_weights 0.1822, exhaustive_selection 0.0939, forward_selection 0.0841, learned_weights 0.2184, stacking 0.2219, threshold 0.1115, top_k 0.1060 | 9846784 | – |
| 6 | – | – | 41.2458 | 0.1695 | – | – | – |
| 7 | – | – | 0.0388 | 0.2776 | – | 9379840 | – |
| 8 | – | – | 315.6952 | – | backward_elimination 0.1247, best_party 0.1040, cost_aware 0.1205, diversity_selection 0.0971, dynamic_selection 0.2503, equal_weights 0.2068, exhaustive_selection 0.1001, forward_selection 0.0899, learned_weights 0.1993, stacking 0.2032, threshold 0.1144, top_k 0.1124 | 10125312 | – |
| 9 | – | – | 0.0344 | 0.2258 | – | 7417856 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
