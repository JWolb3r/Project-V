# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77333 | 0.96756 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77333 | 0.96756 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78177 | 0.97650 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74034 | 0.96531 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 1 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78196 | 0.97375 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77937 | 0.96894 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77937 | 0.96894 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78356 | 0.97700 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.74087 | 0.96650 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 3 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77883 | 0.97444 |
| 4 | scania-aps-failure | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77937 | 0.96894 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.73563 | 0.96444 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77511 | 0.96800 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77511 | 0.96800 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.78218 | 0.97631 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77511 | 0.96800 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.77924 | 0.97275 |
| 9 | scania-aps-failure | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.72762 | 0.96200 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.01944 | +0.00962 |
| 1 | best_party | 2 | paired | +0.01080 | +0.00344 |
| 1 | cost_aware | 2 | paired | +0.01080 | +0.00344 |
| 1 | diversity_selection | 2 | paired | +0.01944 | +0.00962 |
| 1 | dynamic_selection | 2 | paired | +0.01924 | +0.01238 |
| 1 | equal_weights | 2 | paired | +0.01944 | +0.00962 |
| 1 | exhaustive_selection | 2 | paired | +0.01944 | +0.00962 |
| 1 | forward_selection | 2 | paired | +0.01944 | +0.00962 |
| 1 | learned_weights | 2 | paired | -0.02218 | +0.00119 |
| 1 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 1 | threshold | 2 | paired | +0.01944 | +0.00962 |
| 1 | top_k | 2 | paired | +0.01944 | +0.00962 |
| 3 | backward_elimination | 5 | paired | +0.01146 | +0.00894 |
| 3 | best_party | 5 | paired | +0.01200 | +0.00344 |
| 3 | cost_aware | 5 | paired | +0.01200 | +0.00344 |
| 3 | diversity_selection | 5 | paired | +0.01146 | +0.00894 |
| 3 | dynamic_selection | 5 | paired | +0.01620 | +0.01150 |
| 3 | equal_weights | 5 | paired | +0.01146 | +0.00894 |
| 3 | exhaustive_selection | 5 | paired | +0.01146 | +0.00894 |
| 3 | forward_selection | 5 | paired | +0.01146 | +0.00894 |
| 3 | learned_weights | 5 | paired | -0.02650 | +0.00100 |
| 3 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 3 | threshold | 5 | paired | +0.01146 | +0.00894 |
| 3 | top_k | 5 | paired | +0.01146 | +0.00894 |
| 4 | – | 5 | paired | +0.01200 | +0.00344 |
| 6 | – | 2 | paired | -0.02689 | +0.00031 |
| 8 | backward_elimination | 7 | paired | +0.01764 | +0.00887 |
| 8 | best_party | 7 | paired | +0.01351 | +0.00412 |
| 8 | cost_aware | 7 | paired | +0.01351 | +0.00412 |
| 8 | diversity_selection | 7 | paired | +0.01764 | +0.00887 |
| 8 | dynamic_selection | 7 | paired | +0.02058 | +0.01244 |
| 8 | equal_weights | 7 | paired | +0.01764 | +0.00887 |
| 8 | exhaustive_selection | 7 | paired | +0.01764 | +0.00887 |
| 8 | forward_selection | 7 | paired | +0.01764 | +0.00887 |
| 8 | learned_weights | 7 | paired | +0.01351 | +0.00412 |
| 8 | stacking | 7 | paired | -0.26753 | +0.01269 |
| 8 | threshold | 7 | paired | +0.01764 | +0.00887 |
| 8 | top_k | 7 | paired | +0.01764 | +0.00887 |
| 9 | – | 7 | paired | -0.03397 | -0.00188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01211 | +0.00367 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01211 | +0.00367 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01172 | +0.00210 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01629 | +0.00062 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01867 | +0.01210 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01618 | +0.00915 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7095 | – | backward_elimination 0.4232, best_party 0.1681, cost_aware 0.1404, diversity_selection 0.2723, dynamic_selection 0.3268, equal_weights 0.4666, exhaustive_selection 0.2957, forward_selection 0.2622, learned_weights 0.3157, stacking 0.3027, threshold 0.2733, top_k 0.3465 | 25387008 | – |
| 2 | – | – | 1.8302 | 0.4042 | – | – | – |
| 3 | – | – | 0.5092 | – | backward_elimination 0.3305, best_party 0.1708, cost_aware 0.1292, diversity_selection 0.2679, dynamic_selection 0.2831, equal_weights 0.3626, exhaustive_selection 0.3192, forward_selection 0.3706, learned_weights 0.3381, stacking 0.3024, threshold 0.2885, top_k 0.3160 | 24178688 | – |
| 4 | – | – | 0.0392 | 0.1616 | – | 4800512 | – |
| 5 | – | – | 1.5784 | 0.3079 | – | – | – |
| 6 | – | – | 0.0460 | 0.2096 | – | 4571136 | – |
| 7 | – | – | 1.5630 | 0.4425 | – | – | – |
| 8 | – | – | 0.5240 | – | backward_elimination 0.3440, best_party 0.1476, cost_aware 0.2192, diversity_selection 0.3114, dynamic_selection 0.3873, equal_weights 0.3069, exhaustive_selection 0.2920, forward_selection 0.3368, learned_weights 0.3442, stacking 0.3460, threshold 0.4450, top_k 0.3306 | 23281664 | – |
| 9 | – | – | 0.0363 | 0.1994 | – | 4874240 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
