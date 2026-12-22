# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40263 | 0.70256 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.30214 | 0.66385 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52778 | 0.71593 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.19785 | 0.52808 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42225 | 0.69867 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31025 | 0.65265 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52122 | 0.71060 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 4 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 5 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44949 | 0.69959 |
| 6 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42965 | 0.70305 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41898 | 0.69727 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32110 | 0.66219 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51251 | 0.70947 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 7 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.44513 | 0.69692 |
| 8 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.06509 | -0.01187 |
| 1 | best_party | 9 | paired | -0.06509 | -0.01187 |
| 1 | cost_aware | 9 | paired | -0.06509 | -0.01187 |
| 1 | diversity_selection | 9 | paired | -0.06509 | -0.01187 |
| 1 | dynamic_selection | 9 | paired | -0.09212 | -0.01236 |
| 1 | equal_weights | 9 | paired | -0.19260 | -0.05107 |
| 1 | exhaustive_selection | 9 | paired | -0.06509 | -0.01187 |
| 1 | forward_selection | 9 | paired | -0.06509 | -0.01187 |
| 1 | learned_weights | 9 | paired | -0.06509 | -0.01187 |
| 1 | stacking | 9 | paired | +0.03303 | +0.00102 |
| 1 | threshold | 9 | paired | -0.06509 | -0.01187 |
| 1 | top_k | 9 | paired | -0.06509 | -0.01187 |
| 3 | – | 2 | paired | -0.29927 | -0.18613 |
| 4 | backward_elimination | 8 | paired | -0.05153 | -0.01256 |
| 4 | best_party | 8 | paired | -0.05153 | -0.01256 |
| 4 | cost_aware | 8 | paired | -0.05153 | -0.01256 |
| 4 | diversity_selection | 8 | paired | -0.05153 | -0.01256 |
| 4 | dynamic_selection | 8 | paired | -0.07877 | -0.01349 |
| 4 | equal_weights | 8 | paired | -0.19077 | -0.05951 |
| 4 | exhaustive_selection | 8 | paired | -0.05153 | -0.01256 |
| 4 | forward_selection | 8 | paired | -0.05153 | -0.01256 |
| 4 | learned_weights | 8 | paired | -0.05153 | -0.01256 |
| 4 | stacking | 8 | paired | +0.02019 | -0.00156 |
| 4 | threshold | 8 | paired | -0.05153 | -0.01256 |
| 4 | top_k | 8 | paired | -0.05153 | -0.01256 |
| 5 | – | 8 | paired | -0.05153 | -0.01256 |
| 6 | – | 9 | paired | -0.06509 | -0.01187 |
| 7 | backward_elimination | 2 | paired | -0.05199 | -0.01730 |
| 7 | best_party | 2 | paired | -0.05199 | -0.01730 |
| 7 | cost_aware | 2 | paired | -0.05199 | -0.01730 |
| 7 | diversity_selection | 2 | paired | -0.05199 | -0.01730 |
| 7 | dynamic_selection | 2 | paired | -0.07814 | -0.01694 |
| 7 | equal_weights | 2 | paired | -0.17602 | -0.05202 |
| 7 | exhaustive_selection | 2 | paired | -0.05199 | -0.01730 |
| 7 | forward_selection | 2 | paired | -0.05199 | -0.01730 |
| 7 | learned_weights | 2 | paired | -0.05199 | -0.01730 |
| 7 | stacking | 2 | paired | +0.01539 | -0.00475 |
| 7 | threshold | 2 | paired | -0.05199 | -0.01730 |
| 7 | top_k | 2 | paired | -0.05199 | -0.01730 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02287 | -0.00176 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13863 | -0.07019 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.18647 | -0.05420 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08301 | -0.01426 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05620 | -0.01391 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 157.8479 | – | backward_elimination 0.1822, best_party 0.1545, cost_aware 0.1623, diversity_selection 0.1431, dynamic_selection 0.3086, equal_weights 0.3174, exhaustive_selection 0.1689, forward_selection 0.1803, learned_weights 0.2967, stacking 0.3361, threshold 0.1802, top_k 0.2327 | – | – |
| 2 | – | – | 168.3132 | 0.3575 | – | – | – |
| 3 | – | – | 0.0634 | 0.2944 | – | – | – |
| 4 | – | – | 91.8645 | – | backward_elimination 0.2438, best_party 0.1918, cost_aware 0.1879, diversity_selection 0.1964, dynamic_selection 0.3908, equal_weights 0.4256, exhaustive_selection 0.1609, forward_selection 0.1555, learned_weights 0.4821, stacking 0.3775, threshold 0.2051, top_k 0.1526 | – | – |
| 5 | – | – | 0.0623 | 0.2851 | – | – | – |
| 6 | – | – | 0.1599 | 0.4120 | – | – | – |
| 7 | – | – | 118.9900 | – | backward_elimination 0.1711, best_party 0.1750, cost_aware 0.2025, diversity_selection 0.1853, dynamic_selection 0.3882, equal_weights 0.3207, exhaustive_selection 0.1513, forward_selection 0.1961, learned_weights 0.3913, stacking 0.3782, threshold 0.1784, top_k 0.1528 | – | – |
| 8 | – | – | 170.0867 | 0.3378 | – | – | – |
| 9 | – | – | 183.1374 | 0.3961 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
