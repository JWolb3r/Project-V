# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06932 | 0.03741 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05634 | 0.07088 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12778 | 0.06227 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08529 | 0.06889 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12322 | 0.13351 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12322 | 0.13351 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.14603 | 0.18439 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.05423 | 0.04857 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12778 | 0.06227 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12322 | 0.13351 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08195 | 0.09596 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36910 | 0.63602 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12322 | 0.13351 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12322 | 0.13351 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.14409 | 0.09815 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24663 | 0.37996 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08216 | 0.05700 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16997 | 0.30142 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36090 | 0.64362 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 6 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16128 | 0.26620 |
| 7 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.09235 | 0.11081 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.13741 | 0.12655 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11378 | 0.08755 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16689 | 0.10903 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16689 | 0.10903 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20644 | 0.22901 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06717 | 0.04339 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16689 | 0.10903 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16689 | 0.10903 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08654 | 0.10721 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42026 | 0.63880 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11378 | 0.08755 |
| 9 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16689 | 0.10903 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.05900 | -0.05138 |
| 2 | – | 8 | paired | -0.07275 | -0.01877 |
| 3 | backward_elimination | 5 | paired | -0.00054 | -0.02652 |
| 3 | best_party | 5 | paired | -0.04302 | -0.01990 |
| 3 | cost_aware | 5 | paired | -0.00510 | +0.04471 |
| 3 | diversity_selection | 5 | paired | -0.00510 | +0.04471 |
| 3 | dynamic_selection | 5 | paired | +0.01772 | +0.09560 |
| 3 | equal_weights | 5 | paired | -0.07408 | -0.04022 |
| 3 | exhaustive_selection | 5 | paired | -0.00054 | -0.02652 |
| 3 | forward_selection | 5 | paired | -0.00510 | +0.04471 |
| 3 | learned_weights | 5 | paired | -0.04637 | +0.00717 |
| 3 | stacking | 5 | paired | +0.24079 | +0.54722 |
| 3 | threshold | 5 | paired | -0.00510 | +0.04471 |
| 3 | top_k | 5 | paired | -0.00510 | +0.04471 |
| 6 | backward_elimination | 8 | paired | +0.01499 | +0.00850 |
| 6 | best_party | 8 | paired | +0.03218 | +0.17655 |
| 6 | cost_aware | 8 | paired | +0.03218 | +0.17655 |
| 6 | diversity_selection | 8 | paired | +0.03218 | +0.17655 |
| 6 | dynamic_selection | 8 | paired | +0.11753 | +0.29032 |
| 6 | equal_weights | 8 | paired | -0.04694 | -0.03264 |
| 6 | exhaustive_selection | 8 | paired | +0.03218 | +0.17655 |
| 6 | forward_selection | 8 | paired | +0.03218 | +0.17655 |
| 6 | learned_weights | 8 | paired | +0.04088 | +0.21178 |
| 6 | stacking | 8 | paired | +0.23180 | +0.55398 |
| 6 | threshold | 8 | paired | +0.03218 | +0.17655 |
| 6 | top_k | 8 | paired | +0.03218 | +0.17655 |
| 7 | – | 4 | paired | -0.03245 | +0.02398 |
| 9 | backward_elimination | 4 | paired | +0.01261 | +0.03972 |
| 9 | best_party | 4 | paired | -0.01102 | +0.00071 |
| 9 | cost_aware | 4 | paired | +0.04209 | +0.02220 |
| 9 | diversity_selection | 4 | paired | +0.04209 | +0.02220 |
| 9 | dynamic_selection | 4 | paired | +0.08164 | +0.14218 |
| 9 | equal_weights | 4 | paired | -0.05763 | -0.04344 |
| 9 | exhaustive_selection | 4 | paired | +0.04209 | +0.02220 |
| 9 | forward_selection | 4 | paired | +0.04209 | +0.02220 |
| 9 | learned_weights | 4 | paired | -0.03826 | +0.02038 |
| 9 | stacking | 4 | paired | +0.29546 | +0.55197 |
| 9 | threshold | 4 | paired | -0.01102 | +0.00071 |
| 9 | top_k | 4 | paired | +0.04209 | +0.02220 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02306 | +0.08116 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02306 | +0.08116 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01458 | +0.07977 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00535 | +0.07399 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00902 | +0.00723 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02458 | +0.05741 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.25602 | +0.55106 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07229 | +0.17603 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05955 | -0.03877 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02306 | +0.08116 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05474 | -0.01539 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00729 | +0.05245 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02306 | +0.08116 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2664 | 1.1712 | – | 14188544 | – |
| 2 | – | – | 0.2273 | 1.4677 | – | 11300864 | – |
| 3 | – | – | 7.4606 | – | backward_elimination 1.1367, best_party 0.7635, cost_aware 1.3986, diversity_selection 1.4518, dynamic_selection 3.6443, equal_weights 3.3555, exhaustive_selection 1.3108, forward_selection 1.5390, learned_weights 2.3729, stacking 2.6967, threshold 1.0514, top_k 1.0859 | 20529152 | – |
| 4 | – | – | 5.4433 | 2.6991 | – | – | – |
| 5 | – | – | 4.2877 | 1.9424 | – | – | – |
| 6 | – | – | 5.2983 | – | backward_elimination 1.5241, best_party 0.5257, cost_aware 0.5975, diversity_selection 0.5230, dynamic_selection 2.3748, equal_weights 2.3432, exhaustive_selection 0.6233, forward_selection 0.5227, learned_weights 2.4591, stacking 2.5499, threshold 0.6492, top_k 1.1238 | 20516864 | – |
| 7 | – | – | 0.5409 | 1.6673 | – | 19087360 | – |
| 8 | – | – | 4.9466 | 2.5530 | – | – | – |
| 9 | – | – | 6.0539 | – | backward_elimination 1.8532, best_party 0.4797, cost_aware 1.4397, diversity_selection 1.3260, dynamic_selection 4.0708, equal_weights 4.1283, exhaustive_selection 2.2914, forward_selection 1.6467, learned_weights 3.8158, stacking 3.9677, threshold 0.8894, top_k 1.7148 | 25952256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
