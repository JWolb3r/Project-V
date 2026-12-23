# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28815 | 0.56246 |
| 2 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 2 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37488 | 0.55810 |
| 2 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46508 | 0.64916 |
| 2 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 2 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46793 | 0.66920 |
| 2 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 2 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 2 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 2 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.45997 | 0.67534 |
| 2 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55481 | 0.71550 |
| 2 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37488 | 0.55810 |
| 2 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47281 | 0.68003 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.22819 | 0.55074 |
| 5 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 6 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 7 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23049 | 0.56076 |
| 8 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 8 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41300 | 0.56812 |
| 8 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53120 | 0.68067 |
| 8 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 8 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54415 | 0.71324 |
| 8 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 8 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 8 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 8 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52835 | 0.70976 |
| 8 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.60758 | 0.74119 |
| 8 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53120 | 0.68067 |
| 8 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53284 | 0.71259 |
| 9 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |
| 9 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.62985 |
| 9 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54709 | 0.70217 |
| 9 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |
| 9 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57506 | 0.71857 |
| 9 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |
| 9 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |
| 9 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |
| 9 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54566 | 0.70491 |
| 9 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.66164 | 0.75364 |
| 9 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51230 | 0.62985 |
| 9 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56302 | 0.72301 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.24222 | +0.30196 |
| 2 | backward_elimination | 3 | paired | +0.00727 | -0.00275 |
| 2 | best_party | 3 | paired | -0.09066 | -0.12468 |
| 2 | cost_aware | 3 | paired | -0.00047 | -0.03361 |
| 2 | diversity_selection | 3 | paired | +0.00727 | -0.00275 |
| 2 | dynamic_selection | 3 | paired | +0.00239 | -0.01357 |
| 2 | equal_weights | 3 | paired | +0.00727 | -0.00275 |
| 2 | exhaustive_selection | 3 | paired | +0.00727 | -0.00275 |
| 2 | forward_selection | 3 | paired | +0.00727 | -0.00275 |
| 2 | learned_weights | 3 | paired | -0.00557 | -0.00743 |
| 2 | stacking | 3 | paired | +0.08927 | +0.03272 |
| 2 | threshold | 3 | paired | -0.09066 | -0.12468 |
| 2 | top_k | 3 | paired | +0.00727 | -0.00275 |
| 4 | – | 5 | paired | -0.29044 | -0.15772 |
| 7 | – | 3 | paired | -0.23505 | -0.12201 |
| 8 | backward_elimination | 5 | paired | +0.01420 | +0.00412 |
| 8 | best_party | 5 | paired | -0.10564 | -0.14035 |
| 8 | cost_aware | 5 | paired | +0.01256 | -0.02780 |
| 8 | diversity_selection | 5 | paired | +0.01420 | +0.00412 |
| 8 | dynamic_selection | 5 | paired | +0.02552 | +0.00477 |
| 8 | equal_weights | 5 | paired | +0.01420 | +0.00412 |
| 8 | exhaustive_selection | 5 | paired | +0.01420 | +0.00412 |
| 8 | forward_selection | 5 | paired | +0.01420 | +0.00412 |
| 8 | learned_weights | 5 | paired | +0.00971 | +0.00129 |
| 8 | stacking | 5 | paired | +0.08894 | +0.03272 |
| 8 | threshold | 5 | paired | +0.01256 | -0.02780 |
| 8 | top_k | 5 | paired | +0.01420 | +0.00412 |
| 9 | backward_elimination | 6 | paired | +0.51710 | +0.46251 |
| 9 | best_party | 6 | paired | +0.46637 | +0.36934 |
| 9 | cost_aware | 6 | paired | +0.50116 | +0.44166 |
| 9 | diversity_selection | 6 | paired | +0.51710 | +0.46251 |
| 9 | dynamic_selection | 6 | paired | +0.52913 | +0.45806 |
| 9 | equal_weights | 6 | paired | +0.51710 | +0.46251 |
| 9 | exhaustive_selection | 6 | paired | +0.51710 | +0.46251 |
| 9 | forward_selection | 6 | paired | +0.51710 | +0.46251 |
| 9 | learned_weights | 6 | paired | +0.49973 | +0.44441 |
| 9 | stacking | 6 | paired | +0.61571 | +0.49313 |
| 9 | threshold | 6 | paired | +0.46637 | +0.36934 |
| 9 | top_k | 6 | paired | +0.51710 | +0.46251 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16796 | +0.14609 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09002 | +0.03477 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09443 | +0.00741 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18568 | +0.14975 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17109 | +0.12675 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.26464 | +0.18619 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12942 | +0.07229 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0349 | 0.1073 | – | 1560576 | – |
| 2 | – | – | 216.9041 | – | backward_elimination 0.1142, best_party 0.0379, cost_aware 0.0684, diversity_selection 0.0995, dynamic_selection 0.3257, equal_weights 0.5177, exhaustive_selection 0.4130, forward_selection 0.3648, learned_weights 0.1240, stacking 0.1241, threshold 0.0439, top_k 0.1142 | 12546048 | – |
| 3 | – | – | 85.2884 | 0.1201 | – | – | – |
| 4 | – | – | 0.0361 | 0.1388 | – | 1077248 | – |
| 5 | – | – | 77.6498 | 0.1281 | – | – | – |
| 6 | – | – | 1.7443 | 0.2288 | – | – | – |
| 7 | – | – | 0.0333 | 0.0969 | – | 1454080 | – |
| 8 | – | – | 211.0449 | – | backward_elimination 0.3589, best_party 0.1325, cost_aware 0.2086, diversity_selection 0.3871, dynamic_selection 0.3264, equal_weights 0.3556, exhaustive_selection 0.2816, forward_selection 0.2056, learned_weights 0.3025, stacking 0.2290, threshold 0.0978, top_k 0.1389 | 11075584 | – |
| 9 | – | – | 206.2152 | – | backward_elimination 0.2036, best_party 0.1009, cost_aware 0.1478, diversity_selection 0.2469, dynamic_selection 0.3186, equal_weights 0.1494, exhaustive_selection 0.1238, forward_selection 0.1863, learned_weights 0.1895, stacking 0.2027, threshold 0.0718, top_k 0.2831 | 11005952 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
