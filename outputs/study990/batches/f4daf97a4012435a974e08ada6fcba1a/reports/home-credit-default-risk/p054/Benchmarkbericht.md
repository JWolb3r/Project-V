# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14537 | 0.14542 |
| 2 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51875 | 0.73135 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.11319 | 0.11489 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54341 | 0.79037 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.54586 | 0.79890 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.49154 | 0.90529 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15217 | 0.15217 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50613 | 0.76411 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.52589 | 0.86274 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23492 | 0.24243 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51650 | 0.88267 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.51939 | 0.80547 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31489 | 0.34967 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.08624 | 0.09071 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28686 | 0.31055 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28792 | 0.31202 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.00231 | +0.00224 |
| 3 | backward_elimination | 9 | paired | +0.40280 | +0.65572 |
| 3 | best_party | 9 | paired | +0.40280 | +0.65572 |
| 3 | cost_aware | 9 | paired | +0.40280 | +0.65572 |
| 3 | diversity_selection | 9 | paired | +0.40280 | +0.65572 |
| 3 | dynamic_selection | 9 | paired | +0.37568 | +0.58817 |
| 3 | equal_weights | 9 | paired | -0.02988 | -0.02829 |
| 3 | exhaustive_selection | 9 | paired | +0.40280 | +0.65572 |
| 3 | forward_selection | 9 | paired | +0.40280 | +0.65572 |
| 3 | learned_weights | 9 | paired | +0.40034 | +0.64719 |
| 3 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 3 | threshold | 9 | paired | +0.40280 | +0.65572 |
| 3 | top_k | 9 | paired | +0.40280 | +0.65572 |
| 5 | – | 4 | paired | +0.35662 | +0.76998 |
| 6 | – | 2 | paired | +0.01488 | +0.01462 |
| 7 | backward_elimination | 4 | paired | +0.38447 | +0.67016 |
| 7 | best_party | 4 | paired | +0.37121 | +0.62880 |
| 7 | cost_aware | 4 | paired | +0.38447 | +0.67016 |
| 7 | diversity_selection | 4 | paired | +0.38447 | +0.67016 |
| 7 | dynamic_selection | 4 | paired | +0.39097 | +0.72743 |
| 7 | equal_weights | 4 | paired | +0.10000 | +0.10712 |
| 7 | exhaustive_selection | 4 | paired | +0.38447 | +0.67016 |
| 7 | forward_selection | 4 | paired | +0.38447 | +0.67016 |
| 7 | learned_weights | 4 | paired | +0.38158 | +0.74736 |
| 7 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 4 | paired | +0.38447 | +0.67016 |
| 7 | top_k | 4 | paired | +0.38447 | +0.67016 |
| 8 | backward_elimination | 2 | paired | +0.15063 | +0.17446 |
| 8 | best_party | 2 | paired | +0.15063 | +0.17446 |
| 8 | cost_aware | 2 | paired | +0.15063 | +0.17446 |
| 8 | diversity_selection | 2 | paired | +0.15063 | +0.17446 |
| 8 | dynamic_selection | 2 | paired | +0.17760 | +0.21212 |
| 8 | equal_weights | 2 | paired | -0.05105 | -0.04684 |
| 8 | exhaustive_selection | 2 | paired | +0.15063 | +0.17446 |
| 8 | forward_selection | 2 | paired | +0.15063 | +0.17446 |
| 8 | learned_weights | 2 | paired | +0.14957 | +0.17300 |
| 8 | stacking | 2 | paired | +0.34168 | +0.78172 |
| 8 | threshold | 2 | paired | +0.15063 | +0.17446 |
| 8 | top_k | 2 | paired | +0.15063 | +0.17446 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12460 | +0.26228 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.30821 | +0.48633 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00636 | +0.01066 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31050 | +0.52252 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31475 | +0.50924 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.31263 | +0.50012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1238 | 1.7425 | – | 6463488 | – |
| 2 | – | – | 8.8026 | 2.2718 | – | – | – |
| 3 | – | – | 3.3589 | – | backward_elimination 0.3956, best_party 0.3797, cost_aware 0.3399, diversity_selection 0.3023, dynamic_selection 2.3698, equal_weights 2.4830, exhaustive_selection 0.5142, forward_selection 0.4821, learned_weights 2.9349, stacking 2.6825, threshold 0.4492, top_k 0.6219 | 34557952 | – |
| 4 | – | – | 7.1573 | 1.6793 | – | – | – |
| 5 | – | – | 0.1543 | 0.6273 | – | 7577600 | – |
| 6 | – | – | 0.1480 | 1.3820 | – | 7520256 | – |
| 7 | – | – | 2.9563 | – | backward_elimination 1.3745, best_party 0.2180, cost_aware 0.5022, diversity_selection 0.5246, dynamic_selection 2.5559, equal_weights 3.0369, exhaustive_selection 2.3668, forward_selection 0.5762, learned_weights 2.1386, stacking 2.2116, threshold 0.6268, top_k 0.7421 | 22761472 | – |
| 8 | – | – | 4.0634 | – | backward_elimination 0.7391, best_party 0.2921, cost_aware 0.2838, diversity_selection 0.3016, dynamic_selection 2.1299, equal_weights 1.9301, exhaustive_selection 0.3115, forward_selection 0.2776, learned_weights 1.6316, stacking 1.6949, threshold 0.2586, top_k 0.2128 | 36216832 | – |
| 9 | – | – | 9.7913 | 2.2573 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
