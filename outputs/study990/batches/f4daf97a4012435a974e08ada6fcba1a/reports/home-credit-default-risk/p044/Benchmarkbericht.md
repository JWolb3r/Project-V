# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32222 | 0.35985 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11502 | 0.11656 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29171 | 0.31639 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.29354 | 0.31901 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15122 | 0.15123 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.19988 | 0.20225 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.23382 | 0.24127 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.11391 | 0.11554 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.15032 | 0.15033 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.20093 | 0.20340 |
| 7 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31745 | 0.35376 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.10874 | 0.11081 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28181 | 0.30342 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28373 | 0.30602 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.15625 | +0.18145 |
| 4 | backward_elimination | 1 | paired | +0.15625 | +0.18145 |
| 4 | best_party | 1 | paired | +0.15625 | +0.18145 |
| 4 | cost_aware | 1 | paired | +0.15625 | +0.18145 |
| 4 | diversity_selection | 1 | paired | +0.15625 | +0.18145 |
| 4 | dynamic_selection | 1 | paired | +0.18493 | +0.22230 |
| 4 | equal_weights | 1 | paired | -0.02228 | -0.02099 |
| 4 | exhaustive_selection | 1 | paired | +0.15625 | +0.18145 |
| 4 | forward_selection | 1 | paired | +0.15625 | +0.18145 |
| 4 | learned_weights | 1 | paired | +0.15442 | +0.17884 |
| 4 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 4 | threshold | 1 | paired | +0.15625 | +0.18145 |
| 4 | top_k | 1 | paired | +0.15625 | +0.18145 |
| 5 | – | 3 | paired | +0.01630 | +0.01592 |
| 6 | backward_elimination | 3 | paired | +0.06600 | +0.06809 |
| 6 | best_party | 3 | paired | +0.06600 | +0.06809 |
| 6 | cost_aware | 3 | paired | +0.06600 | +0.06809 |
| 6 | diversity_selection | 3 | paired | +0.06496 | +0.06694 |
| 6 | dynamic_selection | 3 | paired | +0.09890 | +0.10596 |
| 6 | equal_weights | 3 | paired | -0.02102 | -0.01977 |
| 6 | exhaustive_selection | 3 | paired | +0.06600 | +0.06809 |
| 6 | forward_selection | 3 | paired | +0.06600 | +0.06809 |
| 6 | learned_weights | 3 | paired | +0.01540 | +0.01502 |
| 6 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 6 | threshold | 3 | paired | +0.06600 | +0.06809 |
| 6 | top_k | 3 | paired | +0.06600 | +0.06809 |
| 7 | – | 9 | paired | +0.14066 | +0.16284 |
| 8 | backward_elimination | 9 | paired | +0.14066 | +0.16284 |
| 8 | best_party | 9 | paired | +0.14066 | +0.16284 |
| 8 | cost_aware | 9 | paired | +0.14066 | +0.16284 |
| 8 | diversity_selection | 9 | paired | +0.14066 | +0.16284 |
| 8 | dynamic_selection | 9 | paired | +0.17438 | +0.21058 |
| 8 | equal_weights | 9 | paired | -0.03432 | -0.03237 |
| 8 | exhaustive_selection | 9 | paired | +0.14066 | +0.16284 |
| 8 | forward_selection | 9 | paired | +0.14066 | +0.16284 |
| 8 | learned_weights | 9 | paired | +0.13875 | +0.16024 |
| 8 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 9 | paired | +0.14066 | +0.16284 |
| 8 | top_k | 9 | paired | +0.14066 | +0.16284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15274 | +0.17961 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02587 | -0.02438 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12062 | +0.13708 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10285 | +0.11803 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12097 | +0.13746 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10440 | +0.12007 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.3646 | 4.1931 | – | – | – |
| 2 | – | – | 0.2304 | 1.5129 | – | 8556544 | – |
| 3 | – | – | 13.2277 | 3.6479 | – | – | – |
| 4 | – | – | 5.3023 | – | backward_elimination 0.4776, best_party 0.4755, cost_aware 0.4046, diversity_selection 0.4703, dynamic_selection 2.0249, equal_weights 2.3818, exhaustive_selection 0.5190, forward_selection 0.5148, learned_weights 2.3750, stacking 1.9167, threshold 0.4840, top_k 0.4079 | 33800192 | – |
| 5 | – | – | 0.1490 | 0.7208 | – | 9125888 | – |
| 6 | – | – | 4.9824 | – | backward_elimination 0.8813, best_party 1.0976, cost_aware 1.2795, diversity_selection 1.3108, dynamic_selection 2.1279, equal_weights 2.3891, exhaustive_selection 1.0164, forward_selection 1.0791, learned_weights 2.9990, stacking 1.8978, threshold 1.4447, top_k 0.9005 | 21401600 | – |
| 7 | – | – | 0.1547 | 1.0929 | – | 6316032 | – |
| 8 | – | – | 3.0211 | – | backward_elimination 0.4596, best_party 0.4140, cost_aware 0.4214, diversity_selection 0.4017, dynamic_selection 2.7615, equal_weights 2.0934, exhaustive_selection 0.4231, forward_selection 0.3372, learned_weights 1.6365, stacking 2.1471, threshold 0.6037, top_k 0.4261 | 34353152 | – |
| 9 | – | – | 10.9536 | 2.5812 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
