# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43138 | 0.66822 |
| 3 | forest-cover-type | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41882 | 0.68180 |
| 3 | forest-cover-type | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38330 | 0.67358 |
| 3 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.45928 | 0.68922 |
| 3 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59854 | 0.72004 |
| 3 | forest-cover-type | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 3 | forest-cover-type | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44051 | 0.66859 |
| 4 | forest-cover-type | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30640 | 0.53302 |
| 5 | forest-cover-type | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41674 | 0.60842 |
| 6 | forest-cover-type | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68593 | 0.82009 |
| 6 | forest-cover-type | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49806 | 0.74635 |
| 6 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76804 | 0.84775 |
| 6 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77958 | 0.85284 |
| 6 | forest-cover-type | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 6 | forest-cover-type | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76586 | 0.84693 |
| 7 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 8 | forest-cover-type | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66302 | 0.78957 |
| 8 | forest-cover-type | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60555 | 0.77803 |
| 8 | forest-cover-type | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48231 | 0.73614 |
| 8 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67030 | 0.77929 |
| 8 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72544 | 0.80871 |
| 8 | forest-cover-type | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 8 | forest-cover-type | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66014 | 0.77647 |
| 9 | forest-cover-type | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26608 | 0.50142 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.42406 | -0.25163 |
| 3 | best_party | 2 | paired | -0.42406 | -0.25163 |
| 3 | cost_aware | 2 | paired | -0.42406 | -0.25163 |
| 3 | diversity_selection | 2 | paired | -0.43319 | -0.25200 |
| 3 | dynamic_selection | 2 | paired | -0.44575 | -0.23842 |
| 3 | equal_weights | 2 | paired | -0.48127 | -0.24664 |
| 3 | exhaustive_selection | 2 | paired | -0.42406 | -0.25163 |
| 3 | forward_selection | 2 | paired | -0.42406 | -0.25163 |
| 3 | learned_weights | 2 | paired | -0.40529 | -0.23100 |
| 3 | stacking | 2 | paired | -0.26603 | -0.20018 |
| 3 | threshold | 2 | paired | -0.42406 | -0.25163 |
| 3 | top_k | 2 | paired | -0.42406 | -0.25163 |
| 4 | – | 2 | paired | -0.55817 | -0.38719 |
| 5 | – | 7 | paired | -0.44958 | -0.31230 |
| 6 | backward_elimination | 1 | paired | -0.09876 | -0.07514 |
| 6 | best_party | 1 | paired | -0.09876 | -0.07514 |
| 6 | cost_aware | 1 | paired | -0.09876 | -0.07514 |
| 6 | diversity_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | dynamic_selection | 1 | paired | -0.17869 | -0.10199 |
| 6 | equal_weights | 1 | paired | -0.36657 | -0.17573 |
| 6 | exhaustive_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | forward_selection | 1 | paired | -0.09876 | -0.07514 |
| 6 | learned_weights | 1 | paired | -0.09659 | -0.07433 |
| 6 | stacking | 1 | paired | -0.08505 | -0.06924 |
| 6 | threshold | 1 | paired | -0.09876 | -0.07514 |
| 6 | top_k | 1 | paired | -0.09876 | -0.07514 |
| 8 | backward_elimination | 7 | paired | -0.20619 | -0.14425 |
| 8 | best_party | 7 | paired | -0.20619 | -0.14425 |
| 8 | cost_aware | 7 | paired | -0.20619 | -0.14425 |
| 8 | diversity_selection | 7 | paired | -0.20330 | -0.13115 |
| 8 | dynamic_selection | 7 | paired | -0.26077 | -0.14268 |
| 8 | equal_weights | 7 | paired | -0.38401 | -0.18457 |
| 8 | exhaustive_selection | 7 | paired | -0.20619 | -0.14425 |
| 8 | forward_selection | 7 | paired | -0.20619 | -0.14425 |
| 8 | learned_weights | 7 | paired | -0.19602 | -0.14142 |
| 8 | stacking | 7 | paired | -0.14088 | -0.11200 |
| 8 | threshold | 7 | paired | -0.20619 | -0.14425 |
| 8 | top_k | 7 | paired | -0.20619 | -0.14425 |
| 9 | – | 1 | paired | -0.59855 | -0.42066 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16399 | -0.12714 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23264 | -0.14892 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.53543 | -0.37338 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29507 | -0.16103 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24509 | -0.15276 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.41062 | -0.20231 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24300 | -0.15701 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7974 | 207.4592 | – | – | – |
| 2 | – | – | 1.4585 | 154.6704 | – | – | – |
| 3 | – | – | 5.9942 | – | backward_elimination 902.5483, best_party 922.3914, cost_aware 935.5557, diversity_selection 1815.7869, dynamic_selection 4230.8676, equal_weights 4262.9963, exhaustive_selection 932.4793, forward_selection 937.3237, learned_weights 4237.9188, stacking 4253.9030, threshold 925.1950, top_k 921.4897 | 20873216 | – |
| 4 | – | – | 0.2697 | 655.1972 | – | 16752640 | – |
| 5 | – | – | 0.2964 | 312.5951 | – | 16015360 | – |
| 6 | – | – | 6.8359 | – | backward_elimination 690.9937, best_party 691.0537, cost_aware 668.2257, diversity_selection 683.3424, dynamic_selection 4466.2445, equal_weights 4409.6200, exhaustive_selection 675.3498, forward_selection 664.9491, learned_weights 4323.8341, stacking 5068.6793, threshold 759.0410, top_k 983.1635 | 18362368 | – |
| 7 | – | – | 1.6217 | 203.8225 | – | – | – |
| 8 | – | – | 6.7105 | – | backward_elimination 1179.5185, best_party 1052.7762, cost_aware 926.6828, diversity_selection 1700.8237, dynamic_selection 4337.1858, equal_weights 4017.3084, exhaustive_selection 870.6859, forward_selection 803.8285, learned_weights 3894.9558, stacking 3661.8654, threshold 676.8598, top_k 655.8860 | 18931712 | – |
| 9 | – | – | 0.3022 | 662.4438 | – | 15192064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
