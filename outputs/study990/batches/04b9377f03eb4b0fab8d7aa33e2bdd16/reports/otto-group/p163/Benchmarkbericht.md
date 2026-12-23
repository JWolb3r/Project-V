# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 2 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 2 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41300 | 0.56812 |
| 2 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53120 | 0.68067 |
| 2 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 2 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54415 | 0.71324 |
| 2 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 2 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 2 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 2 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52835 | 0.70976 |
| 2 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60758 | 0.74119 |
| 2 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53120 | 0.68067 |
| 2 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53284 | 0.71259 |
| 3 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28815 | 0.56246 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23049 | 0.56076 |
| 6 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 6 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51230 | 0.62985 |
| 6 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54709 | 0.70217 |
| 6 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 6 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57506 | 0.71857 |
| 6 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 6 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 6 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 6 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54566 | 0.70491 |
| 6 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66164 | 0.75364 |
| 6 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51230 | 0.62985 |
| 6 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56302 | 0.72301 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.22819 | 0.55074 |
| 9 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |
| 9 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37488 | 0.55810 |
| 9 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46508 | 0.64916 |
| 9 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |
| 9 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46793 | 0.66920 |
| 9 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |
| 9 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |
| 9 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |
| 9 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45997 | 0.67534 |
| 9 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55481 | 0.71550 |
| 9 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37488 | 0.55810 |
| 9 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47281 | 0.68003 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.01420 | +0.00412 |
| 2 | best_party | 4 | paired | -0.10564 | -0.14035 |
| 2 | cost_aware | 4 | paired | +0.01256 | -0.02780 |
| 2 | diversity_selection | 4 | paired | +0.01420 | +0.00412 |
| 2 | dynamic_selection | 4 | paired | +0.02552 | +0.00477 |
| 2 | equal_weights | 4 | paired | +0.01420 | +0.00412 |
| 2 | exhaustive_selection | 4 | paired | +0.01420 | +0.00412 |
| 2 | forward_selection | 4 | paired | +0.01420 | +0.00412 |
| 2 | learned_weights | 4 | paired | +0.00971 | +0.00129 |
| 2 | stacking | 4 | paired | +0.08894 | +0.03272 |
| 2 | threshold | 4 | paired | +0.01256 | -0.02780 |
| 2 | top_k | 4 | paired | +0.01420 | +0.00412 |
| 3 | – | 7 | paired | +0.24222 | +0.30196 |
| 5 | – | 1 | paired | -0.23505 | -0.12201 |
| 6 | backward_elimination | 7 | paired | +0.51710 | +0.46251 |
| 6 | best_party | 7 | paired | +0.46637 | +0.36934 |
| 6 | cost_aware | 7 | paired | +0.50116 | +0.44166 |
| 6 | diversity_selection | 7 | paired | +0.51710 | +0.46251 |
| 6 | dynamic_selection | 7 | paired | +0.52913 | +0.45806 |
| 6 | equal_weights | 7 | paired | +0.51710 | +0.46251 |
| 6 | exhaustive_selection | 7 | paired | +0.51710 | +0.46251 |
| 6 | forward_selection | 7 | paired | +0.51710 | +0.46251 |
| 6 | learned_weights | 7 | paired | +0.49973 | +0.44441 |
| 6 | stacking | 7 | paired | +0.61571 | +0.49313 |
| 6 | threshold | 7 | paired | +0.46637 | +0.36934 |
| 6 | top_k | 7 | paired | +0.51710 | +0.46251 |
| 8 | – | 4 | paired | -0.29044 | -0.15772 |
| 9 | backward_elimination | 1 | paired | +0.00727 | -0.00275 |
| 9 | best_party | 1 | paired | -0.09066 | -0.12468 |
| 9 | cost_aware | 1 | paired | -0.00047 | -0.03361 |
| 9 | diversity_selection | 1 | paired | +0.00727 | -0.00275 |
| 9 | dynamic_selection | 1 | paired | +0.00239 | -0.01357 |
| 9 | equal_weights | 1 | paired | +0.00727 | -0.00275 |
| 9 | exhaustive_selection | 1 | paired | +0.00727 | -0.00275 |
| 9 | forward_selection | 1 | paired | +0.00727 | -0.00275 |
| 9 | learned_weights | 1 | paired | -0.00557 | -0.00743 |
| 9 | stacking | 1 | paired | +0.08927 | +0.03272 |
| 9 | threshold | 1 | paired | -0.09066 | -0.12468 |
| 9 | top_k | 1 | paired | +0.00727 | -0.00275 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12942 | +0.07229 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17109 | +0.12675 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.16796 | +0.14609 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09443 | +0.00741 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09002 | +0.03477 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.18568 | +0.14975 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.26464 | +0.18619 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.17952 | +0.15463 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 78.7621 | 0.3048 | – | – | – |
| 2 | – | – | 200.4766 | – | backward_elimination 0.1593, best_party 0.0414, cost_aware 0.0832, diversity_selection 0.1806, dynamic_selection 0.2049, equal_weights 0.3191, exhaustive_selection 0.2051, forward_selection 0.1971, learned_weights 0.1466, stacking 0.1335, threshold 0.1478, top_k 0.1262 | 10956800 | – |
| 3 | – | – | 0.0389 | 0.1352 | – | 1474560 | – |
| 4 | – | – | 84.1218 | 0.1398 | – | – | – |
| 5 | – | – | 0.0325 | 0.0800 | – | 1671168 | – |
| 6 | – | – | 194.3680 | – | backward_elimination 0.1355, best_party 0.0427, cost_aware 0.0934, diversity_selection 0.1223, dynamic_selection 0.1480, equal_weights 0.3738, exhaustive_selection 0.3797, forward_selection 0.1218, learned_weights 0.2127, stacking 0.1546, threshold 0.0788, top_k 0.1833 | 10596352 | – |
| 7 | – | – | 3.1970 | 0.3200 | – | – | – |
| 8 | – | – | 0.0327 | 0.1537 | – | 1527808 | – |
| 9 | – | – | 214.4207 | – | backward_elimination 0.2207, best_party 0.1015, cost_aware 0.2111, diversity_selection 0.3808, dynamic_selection 0.1771, equal_weights 0.2195, exhaustive_selection 0.1318, forward_selection 0.1168, learned_weights 0.1236, stacking 0.1407, threshold 0.0427, top_k 0.1148 | 12054528 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
