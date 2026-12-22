# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50523 | 0.68722 |
| 2 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41568 | 0.59026 |
| 2 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51498 | 0.69804 |
| 2 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51498 | 0.69804 |
| 2 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53145 | 0.70742 |
| 2 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51099 | 0.69893 |
| 2 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51498 | 0.69804 |
| 2 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51498 | 0.69804 |
| 2 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49683 | 0.68916 |
| 2 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70297 | 0.76721 |
| 2 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51099 | 0.69893 |
| 2 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50523 | 0.68722 |
| 3 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41568 | 0.59026 |
| 4 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35967 | 0.59535 |
| 5 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31604 | 0.56545 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44205 | 0.61070 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54904 | 0.71364 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51215 | 0.69772 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51075 | 0.68996 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69731 | 0.76883 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52804 | 0.67364 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51521 | 0.69570 |
| 9 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46300 | 0.61239 |
| 9 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52042 | 0.66645 |
| 9 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51521 | 0.69570 |
| 9 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53703 | 0.71041 |
| 9 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50227 | 0.69368 |
| 9 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51521 | 0.69570 |
| 9 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51521 | 0.69570 |
| 9 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51085 | 0.68956 |
| 9 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69804 | 0.76527 |
| 9 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52042 | 0.66645 |
| 9 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51521 | 0.69570 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.07455 | -0.04347 |
| 2 | best_party | 8 | paired | -0.16410 | -0.14043 |
| 2 | cost_aware | 8 | paired | -0.06481 | -0.03264 |
| 2 | diversity_selection | 8 | paired | -0.06481 | -0.03264 |
| 2 | dynamic_selection | 8 | paired | -0.04834 | -0.02327 |
| 2 | equal_weights | 8 | paired | -0.06879 | -0.03176 |
| 2 | exhaustive_selection | 8 | paired | -0.06481 | -0.03264 |
| 2 | forward_selection | 8 | paired | -0.06481 | -0.03264 |
| 2 | learned_weights | 8 | paired | -0.08296 | -0.04153 |
| 2 | stacking | 8 | paired | +0.12319 | +0.03652 |
| 2 | threshold | 8 | paired | -0.06879 | -0.03176 |
| 2 | top_k | 8 | paired | -0.07455 | -0.04347 |
| 3 | – | 8 | paired | -0.16410 | -0.14043 |
| 4 | – | 1 | paired | -0.21441 | -0.13510 |
| 5 | – | 6 | paired | -0.26671 | -0.16823 |
| 7 | backward_elimination | 1 | paired | -0.04604 | -0.05680 |
| 7 | best_party | 1 | paired | -0.13203 | -0.11975 |
| 7 | cost_aware | 1 | paired | -0.04604 | -0.05680 |
| 7 | diversity_selection | 1 | paired | -0.04604 | -0.05680 |
| 7 | dynamic_selection | 1 | paired | -0.02503 | -0.01681 |
| 7 | equal_weights | 1 | paired | -0.06192 | -0.03272 |
| 7 | exhaustive_selection | 1 | paired | -0.04604 | -0.05680 |
| 7 | forward_selection | 1 | paired | -0.04604 | -0.05680 |
| 7 | learned_weights | 1 | paired | -0.06333 | -0.04048 |
| 7 | stacking | 1 | paired | +0.12323 | +0.03838 |
| 7 | threshold | 1 | paired | -0.04604 | -0.05680 |
| 7 | top_k | 1 | paired | -0.04604 | -0.05680 |
| 9 | backward_elimination | 6 | paired | -0.06754 | -0.03798 |
| 9 | best_party | 6 | paired | -0.11975 | -0.12128 |
| 9 | cost_aware | 6 | paired | -0.06233 | -0.06723 |
| 9 | diversity_selection | 6 | paired | -0.06754 | -0.03798 |
| 9 | dynamic_selection | 6 | paired | -0.04572 | -0.02327 |
| 9 | equal_weights | 6 | paired | -0.08048 | -0.04000 |
| 9 | exhaustive_selection | 6 | paired | -0.06754 | -0.03798 |
| 9 | forward_selection | 6 | paired | -0.06754 | -0.03798 |
| 9 | learned_weights | 6 | paired | -0.07190 | -0.04412 |
| 9 | stacking | 6 | paired | +0.11529 | +0.03159 |
| 9 | threshold | 6 | paired | -0.06233 | -0.06723 |
| 9 | top_k | 6 | paired | -0.06754 | -0.03798 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21508 | -0.14792 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05773 | -0.05222 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05946 | -0.04247 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06271 | -0.04608 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13863 | -0.12715 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05905 | -0.05193 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07040 | -0.03483 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.12057 | +0.03550 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03970 | -0.02112 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06271 | -0.04608 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07273 | -0.04204 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4323 | 0.0972 | – | – | – |
| 2 | – | – | 6.4721 | – | backward_elimination 0.2961, best_party 0.0744, cost_aware 0.2215, diversity_selection 0.2289, dynamic_selection 0.8137, equal_weights 0.7672, exhaustive_selection 0.2873, forward_selection 0.2887, learned_weights 0.4213, stacking 0.3893, threshold 0.4211, top_k 0.3669 | – | – |
| 3 | – | – | 0.0368 | 0.0794 | – | – | – |
| 4 | – | – | 0.0387 | 0.0786 | – | – | – |
| 5 | – | – | 0.0662 | 0.0820 | – | – | – |
| 6 | – | – | 2.3919 | 0.0983 | – | – | – |
| 7 | – | – | 6.5391 | – | backward_elimination 0.1813, best_party 0.0777, cost_aware 0.1539, diversity_selection 0.1561, dynamic_selection 0.4078, equal_weights 0.4241, exhaustive_selection 0.2420, forward_selection 0.1678, learned_weights 0.4143, stacking 0.6816, threshold 0.2059, top_k 0.1711 | – | – |
| 8 | – | – | 2.3884 | 0.1007 | – | – | – |
| 9 | – | – | 6.6570 | – | backward_elimination 0.3109, best_party 0.1007, cost_aware 0.1539, diversity_selection 0.3157, dynamic_selection 0.5147, equal_weights 0.4319, exhaustive_selection 0.3036, forward_selection 0.2913, learned_weights 0.4124, stacking 0.3752, threshold 0.1444, top_k 0.2717 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
