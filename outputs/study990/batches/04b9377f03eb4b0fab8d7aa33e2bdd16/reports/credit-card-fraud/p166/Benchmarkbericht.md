# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80531 | 0.99902 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70188 | 0.99902 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74976 | 0.99905 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71028 | 0.99903 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 2 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84674 | 0.99921 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87485 | 0.99940 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87485 | 0.99940 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87083 | 0.99944 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88154 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90146 | 0.99956 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86908 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87288 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83316 | 0.99932 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 7 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87485 | 0.99940 |
| 8 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86827 | 0.99939 |
| 9 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.40736 | -0.00086 |
| 2 | backward_elimination | 9 | paired | -0.06029 | -0.00033 |
| 2 | best_party | 9 | paired | -0.10172 | -0.00053 |
| 2 | cost_aware | 9 | paired | -0.06029 | -0.00033 |
| 2 | diversity_selection | 9 | paired | -0.06029 | -0.00033 |
| 2 | dynamic_selection | 9 | paired | -0.40736 | -0.00086 |
| 2 | equal_weights | 9 | paired | -0.20515 | -0.00053 |
| 2 | exhaustive_selection | 9 | paired | -0.06029 | -0.00033 |
| 2 | forward_selection | 9 | paired | -0.06029 | -0.00033 |
| 2 | learned_weights | 9 | paired | -0.15727 | -0.00049 |
| 2 | stacking | 9 | paired | -0.19674 | -0.00051 |
| 2 | threshold | 9 | paired | -0.06029 | -0.00033 |
| 2 | top_k | 9 | paired | -0.06029 | -0.00033 |
| 3 | backward_elimination | 5 | paired | -0.00319 | -0.00002 |
| 3 | best_party | 5 | paired | -0.02981 | -0.00018 |
| 3 | cost_aware | 5 | paired | -0.02981 | -0.00018 |
| 3 | diversity_selection | 5 | paired | -0.00319 | -0.00002 |
| 3 | dynamic_selection | 5 | paired | -0.10578 | -0.00033 |
| 3 | equal_weights | 5 | paired | -0.03383 | -0.00014 |
| 3 | exhaustive_selection | 5 | paired | -0.00319 | -0.00002 |
| 3 | forward_selection | 5 | paired | -0.00319 | -0.00002 |
| 3 | learned_weights | 5 | paired | -0.02311 | -0.00012 |
| 3 | stacking | 5 | paired | -0.03504 | -0.00012 |
| 3 | threshold | 5 | paired | -0.00319 | -0.00002 |
| 3 | top_k | 5 | paired | -0.00319 | -0.00002 |
| 6 | backward_elimination | 4 | paired | -0.01487 | +0.00002 |
| 6 | best_party | 4 | paired | -0.01568 | +0.00000 |
| 6 | cost_aware | 4 | paired | -0.01568 | +0.00000 |
| 6 | diversity_selection | 4 | paired | -0.01568 | +0.00000 |
| 6 | dynamic_selection | 4 | paired | -0.04783 | -0.00004 |
| 6 | equal_weights | 4 | paired | -0.01487 | +0.00002 |
| 6 | exhaustive_selection | 4 | paired | -0.01568 | +0.00000 |
| 6 | forward_selection | 4 | paired | -0.01568 | +0.00000 |
| 6 | learned_weights | 4 | paired | -0.01108 | +0.00005 |
| 6 | stacking | 4 | paired | -0.01743 | +0.00005 |
| 6 | threshold | 4 | paired | -0.05079 | -0.00007 |
| 6 | top_k | 4 | paired | -0.01568 | +0.00000 |
| 7 | – | 5 | paired | -0.02981 | -0.00018 |
| 8 | – | 4 | paired | -0.01568 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02639 | -0.00012 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08462 | -0.00022 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18699 | -0.00041 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02612 | -0.00011 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.00017 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03809 | -0.00014 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15095 | -0.00035 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02639 | -0.00012 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02639 | -0.00012 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02639 | -0.00012 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08307 | -0.00019 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04907 | -0.00023 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06382 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0388 | 0.2366 | – | 6475776 | – |
| 2 | – | – | 450.3984 | – | backward_elimination 0.2335, best_party 0.1110, cost_aware 0.2079, diversity_selection 0.2342, dynamic_selection 0.3402, equal_weights 0.3931, exhaustive_selection 0.2183, forward_selection 0.2031, learned_weights 0.2893, stacking 0.2931, threshold 0.2045, top_k 0.1651 | 9560064 | – |
| 3 | – | – | 206.4731 | – | backward_elimination 0.1884, best_party 0.0956, cost_aware 0.0966, diversity_selection 0.1930, dynamic_selection 0.3841, equal_weights 0.3008, exhaustive_selection 0.1912, forward_selection 0.2065, learned_weights 0.3043, stacking 0.2980, threshold 0.2071, top_k 0.2201 | 9895936 | – |
| 4 | – | – | 10.6793 | 0.3154 | – | – | – |
| 5 | – | – | 17.7571 | 0.3232 | – | – | – |
| 6 | – | – | 245.4676 | – | backward_elimination 0.2494, best_party 0.0825, cost_aware 0.0961, diversity_selection 0.1031, dynamic_selection 0.2965, equal_weights 0.3109, exhaustive_selection 0.0946, forward_selection 0.1068, learned_weights 0.3043, stacking 0.2755, threshold 0.1805, top_k 0.1196 | 10387456 | – |
| 7 | – | – | 0.0312 | 0.2072 | – | 9412608 | – |
| 8 | – | – | 0.0358 | 0.2436 | – | 6553600 | – |
| 9 | – | – | 40.1188 | 0.2586 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
