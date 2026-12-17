# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.07960 | 0.07872 |
| 2 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.10025 | 0.08164 |
| 3 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.06967 | 0.02782 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12691 | 0.13806 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.16803 | 0.19271 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.13750 | 0.15750 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11225 | 0.08994 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35605 | 0.63891 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 4 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15558 | 0.17897 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.13074 | 0.14804 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15495 | 0.17190 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15090 | 0.17420 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11490 | 0.08740 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.30325 | 0.59984 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15495 | 0.17190 |
| 7 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15836 | 0.16404 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15685 | 0.10983 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12111 | 0.13662 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12111 | 0.13662 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11642 | 0.09930 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19437 | 0.21511 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.07627 | 0.06279 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15685 | 0.10983 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12111 | 0.13662 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11762 | 0.13324 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.37609 | 0.60686 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11642 | 0.09930 |
| 8 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.12111 | 0.13662 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04520 | -0.00812 |
| 2 | – | 6 | paired | -0.02806 | -0.00715 |
| 3 | – | 9 | paired | -0.05943 | -0.06182 |
| 4 | backward_elimination | 9 | paired | +0.02648 | +0.08933 |
| 4 | best_party | 9 | paired | -0.00219 | +0.04842 |
| 4 | cost_aware | 9 | paired | +0.02648 | +0.08933 |
| 4 | diversity_selection | 9 | paired | +0.02648 | +0.08933 |
| 4 | dynamic_selection | 9 | paired | +0.03894 | +0.10307 |
| 4 | equal_weights | 9 | paired | +0.00840 | +0.06786 |
| 4 | exhaustive_selection | 9 | paired | +0.02648 | +0.08933 |
| 4 | forward_selection | 9 | paired | +0.02648 | +0.08933 |
| 4 | learned_weights | 9 | paired | -0.01685 | +0.00029 |
| 4 | stacking | 9 | paired | +0.22695 | +0.54926 |
| 4 | threshold | 9 | paired | +0.02648 | +0.08933 |
| 4 | top_k | 9 | paired | +0.02648 | +0.08933 |
| 7 | backward_elimination | 5 | paired | +0.03356 | +0.07721 |
| 7 | best_party | 5 | paired | +0.00593 | +0.06121 |
| 7 | cost_aware | 5 | paired | +0.03015 | +0.08507 |
| 7 | diversity_selection | 5 | paired | +0.03356 | +0.07721 |
| 7 | dynamic_selection | 5 | paired | +0.02609 | +0.08737 |
| 7 | equal_weights | 5 | paired | +0.03356 | +0.07721 |
| 7 | exhaustive_selection | 5 | paired | +0.03356 | +0.07721 |
| 7 | forward_selection | 5 | paired | +0.03356 | +0.07721 |
| 7 | learned_weights | 5 | paired | -0.00991 | +0.00057 |
| 7 | stacking | 5 | paired | +0.17844 | +0.51301 |
| 7 | threshold | 5 | paired | +0.03015 | +0.08507 |
| 7 | top_k | 5 | paired | +0.03356 | +0.07721 |
| 8 | backward_elimination | 6 | paired | +0.02854 | +0.02104 |
| 8 | best_party | 6 | paired | -0.00720 | +0.04783 |
| 8 | cost_aware | 6 | paired | -0.00720 | +0.04783 |
| 8 | diversity_selection | 6 | paired | -0.01189 | +0.01051 |
| 8 | dynamic_selection | 6 | paired | +0.06606 | +0.12632 |
| 8 | equal_weights | 6 | paired | -0.05204 | -0.02601 |
| 8 | exhaustive_selection | 6 | paired | +0.02854 | +0.02104 |
| 8 | forward_selection | 6 | paired | -0.00720 | +0.04783 |
| 8 | learned_weights | 6 | paired | -0.01070 | +0.04445 |
| 8 | stacking | 6 | paired | +0.24778 | +0.51807 |
| 8 | threshold | 6 | paired | -0.01189 | +0.01051 |
| 8 | top_k | 6 | paired | -0.00720 | +0.04783 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01248 | +0.01510 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01761 | +0.07146 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00336 | +0.03969 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.21772 | +0.52678 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01648 | +0.07407 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04423 | -0.02570 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01605 | +0.05901 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00115 | +0.05249 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02953 | +0.06253 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01761 | +0.07146 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04370 | +0.10559 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01491 | +0.06163 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02953 | +0.06253 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2204 | 1.2961 | – | 18898944 | – |
| 2 | – | – | 0.2374 | 0.8243 | – | 19963904 | – |
| 3 | – | – | 0.1939 | 0.8275 | – | 14315520 | – |
| 4 | – | – | 2.8716 | – | backward_elimination 2.1589, best_party 1.3898, cost_aware 2.9810, diversity_selection 2.1059, dynamic_selection 3.1518, equal_weights 2.9148, exhaustive_selection 1.8090, forward_selection 2.3924, learned_weights 3.4723, stacking 3.1709, threshold 2.5113, top_k 2.6378 | 18739200 | – |
| 5 | – | – | 3.2581 | 1.7070 | – | – | – |
| 6 | – | – | 3.3451 | 1.6313 | – | – | – |
| 7 | – | – | 3.4404 | – | backward_elimination 4.0085, best_party 1.1478, cost_aware 2.5558, diversity_selection 3.0094, dynamic_selection 3.1226, equal_weights 3.7738, exhaustive_selection 2.8929, forward_selection 3.3080, learned_weights 3.1969, stacking 4.1047, threshold 2.5079, top_k 3.0513 | 25276416 | – |
| 8 | – | – | 2.9017 | – | backward_elimination 2.0194, best_party 1.0527, cost_aware 0.8983, diversity_selection 2.0233, dynamic_selection 3.3101, equal_weights 2.8316, exhaustive_selection 2.9410, forward_selection 1.0780, learned_weights 3.1432, stacking 5.2935, threshold 2.2657, top_k 0.8596 | 19767296 | – |
| 9 | – | – | 3.0305 | 2.2030 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
