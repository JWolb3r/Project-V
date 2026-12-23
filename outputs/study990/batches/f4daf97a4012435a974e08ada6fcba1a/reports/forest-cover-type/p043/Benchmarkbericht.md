# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.07960 | 0.07872 |
| 2 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.10025 | 0.08164 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15685 | 0.10983 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12111 | 0.13662 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12111 | 0.13662 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11642 | 0.09930 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.19437 | 0.21511 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.07627 | 0.06279 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15685 | 0.10983 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12111 | 0.13662 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11762 | 0.13324 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.37609 | 0.60686 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11642 | 0.09930 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12111 | 0.13662 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13074 | 0.14804 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15495 | 0.17190 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15090 | 0.17420 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11490 | 0.08740 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30325 | 0.59984 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15495 | 0.17190 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15836 | 0.16404 |
| 5 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06967 | 0.02782 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12691 | 0.13806 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.16803 | 0.19271 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13750 | 0.15750 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11225 | 0.08994 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35605 | 0.63891 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15558 | 0.17897 |
| 7 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 8 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.04520 | -0.00812 |
| 2 | – | 8 | paired | -0.02806 | -0.00715 |
| 3 | backward_elimination | 8 | paired | +0.02854 | +0.02104 |
| 3 | best_party | 8 | paired | -0.00720 | +0.04783 |
| 3 | cost_aware | 8 | paired | -0.00720 | +0.04783 |
| 3 | diversity_selection | 8 | paired | -0.01189 | +0.01051 |
| 3 | dynamic_selection | 8 | paired | +0.06606 | +0.12632 |
| 3 | equal_weights | 8 | paired | -0.05204 | -0.02601 |
| 3 | exhaustive_selection | 8 | paired | +0.02854 | +0.02104 |
| 3 | forward_selection | 8 | paired | -0.00720 | +0.04783 |
| 3 | learned_weights | 8 | paired | -0.01070 | +0.04445 |
| 3 | stacking | 8 | paired | +0.24778 | +0.51807 |
| 3 | threshold | 8 | paired | -0.01189 | +0.01051 |
| 3 | top_k | 8 | paired | -0.00720 | +0.04783 |
| 4 | backward_elimination | 7 | paired | +0.03356 | +0.07721 |
| 4 | best_party | 7 | paired | +0.00593 | +0.06121 |
| 4 | cost_aware | 7 | paired | +0.03015 | +0.08507 |
| 4 | diversity_selection | 7 | paired | +0.03356 | +0.07721 |
| 4 | dynamic_selection | 7 | paired | +0.02609 | +0.08737 |
| 4 | equal_weights | 7 | paired | +0.03356 | +0.07721 |
| 4 | exhaustive_selection | 7 | paired | +0.03356 | +0.07721 |
| 4 | forward_selection | 7 | paired | +0.03356 | +0.07721 |
| 4 | learned_weights | 7 | paired | -0.00991 | +0.00057 |
| 4 | stacking | 7 | paired | +0.17844 | +0.51301 |
| 4 | threshold | 7 | paired | +0.03015 | +0.08507 |
| 4 | top_k | 7 | paired | +0.03356 | +0.07721 |
| 5 | – | 9 | paired | -0.05943 | -0.06182 |
| 6 | backward_elimination | 9 | paired | +0.02648 | +0.08933 |
| 6 | best_party | 9 | paired | -0.00219 | +0.04842 |
| 6 | cost_aware | 9 | paired | +0.02648 | +0.08933 |
| 6 | diversity_selection | 9 | paired | +0.02648 | +0.08933 |
| 6 | dynamic_selection | 9 | paired | +0.03894 | +0.10307 |
| 6 | equal_weights | 9 | paired | +0.00840 | +0.06786 |
| 6 | exhaustive_selection | 9 | paired | +0.02648 | +0.08933 |
| 6 | forward_selection | 9 | paired | +0.02648 | +0.08933 |
| 6 | learned_weights | 9 | paired | -0.01685 | +0.00029 |
| 6 | stacking | 9 | paired | +0.22695 | +0.54926 |
| 6 | threshold | 9 | paired | +0.02648 | +0.08933 |
| 6 | top_k | 9 | paired | +0.02648 | +0.08933 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01761 | +0.07146 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02953 | +0.06253 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00115 | +0.05249 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01248 | +0.01510 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01761 | +0.07146 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00336 | +0.03969 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.21772 | +0.52678 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01605 | +0.05901 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01491 | +0.06163 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01648 | +0.07407 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02953 | +0.06253 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04370 | +0.10559 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04423 | -0.02570 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2576 | 0.9440 | – | 18907136 | – |
| 2 | – | – | 0.1808 | 1.0571 | – | 13737984 | – |
| 3 | – | – | 2.9108 | – | backward_elimination 2.0722, best_party 0.9103, cost_aware 1.0523, diversity_selection 1.9138, dynamic_selection 2.7927, equal_weights 3.1773, exhaustive_selection 2.4061, forward_selection 0.9737, learned_weights 3.1526, stacking 2.8423, threshold 2.0264, top_k 0.8976 | 19021824 | – |
| 4 | – | – | 2.9140 | – | backward_elimination 3.3933, best_party 0.7913, cost_aware 1.8704, diversity_selection 3.0157, dynamic_selection 2.9166, equal_weights 2.7399, exhaustive_selection 4.0720, forward_selection 3.1585, learned_weights 3.3220, stacking 4.2785, threshold 1.7034, top_k 2.9155 | 25067520 | – |
| 5 | – | – | 0.2265 | 1.1266 | – | 20865024 | – |
| 6 | – | – | 2.9533 | – | backward_elimination 1.8019, best_party 1.0456, cost_aware 2.0606, diversity_selection 2.1096, dynamic_selection 3.2190, equal_weights 3.3141, exhaustive_selection 2.3473, forward_selection 2.2465, learned_weights 2.8421, stacking 2.4989, threshold 1.5072, top_k 2.4054 | 21266432 | – |
| 7 | – | – | 2.9675 | 1.9480 | – | – | – |
| 8 | – | – | 2.9141 | 1.4052 | – | – | – |
| 9 | – | – | 3.5604 | 1.5195 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
