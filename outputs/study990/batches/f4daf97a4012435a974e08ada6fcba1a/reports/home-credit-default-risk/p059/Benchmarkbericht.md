# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47744 | 0.61345 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40466 | 0.48937 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.09199 | 0.09578 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38022 | 0.44419 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48968 | 0.64343 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51206 | 0.70738 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15373 | 0.15373 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48928 | 0.65007 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48968 | 0.64343 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49216 | 0.70239 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51492 | 0.69725 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.12562 | 0.12643 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51015 | 0.67943 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 6 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |
| 7 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 8 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38865 | 0.45759 |
| 9 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51568 | 0.69088 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.34015 | +0.47590 |
| 4 | backward_elimination | 3 | paired | +0.25372 | +0.32228 |
| 4 | best_party | 3 | paired | +0.25372 | +0.32228 |
| 4 | cost_aware | 3 | paired | +0.25372 | +0.32228 |
| 4 | diversity_selection | 3 | paired | +0.25372 | +0.32228 |
| 4 | dynamic_selection | 3 | paired | +0.26974 | +0.35406 |
| 4 | equal_weights | 3 | paired | -0.04293 | -0.03953 |
| 4 | exhaustive_selection | 3 | paired | +0.25372 | +0.32228 |
| 4 | forward_selection | 3 | paired | +0.25372 | +0.32228 |
| 4 | learned_weights | 3 | paired | +0.24530 | +0.30888 |
| 4 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 4 | threshold | 3 | paired | +0.25372 | +0.32228 |
| 4 | top_k | 3 | paired | +0.25372 | +0.32228 |
| 5 | backward_elimination | 1 | paired | +0.35487 | +0.56483 |
| 5 | best_party | 1 | paired | +0.35487 | +0.56483 |
| 5 | cost_aware | 1 | paired | +0.35487 | +0.56483 |
| 5 | diversity_selection | 1 | paired | +0.35238 | +0.50588 |
| 5 | dynamic_selection | 1 | paired | +0.37477 | +0.56983 |
| 5 | equal_weights | 1 | paired | +0.01644 | +0.01618 |
| 5 | exhaustive_selection | 1 | paired | +0.35487 | +0.56483 |
| 5 | forward_selection | 1 | paired | +0.35487 | +0.56483 |
| 5 | learned_weights | 1 | paired | +0.35198 | +0.51251 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.35238 | +0.50588 |
| 5 | top_k | 1 | paired | +0.35487 | +0.56483 |
| 6 | backward_elimination | 7 | paired | +0.37261 | +0.54770 |
| 6 | best_party | 7 | paired | +0.37261 | +0.54770 |
| 6 | cost_aware | 7 | paired | +0.37261 | +0.54770 |
| 6 | diversity_selection | 7 | paired | +0.37261 | +0.54770 |
| 6 | dynamic_selection | 7 | paired | +0.37185 | +0.55407 |
| 6 | equal_weights | 7 | paired | -0.01744 | -0.01675 |
| 6 | exhaustive_selection | 7 | paired | +0.37261 | +0.54770 |
| 6 | forward_selection | 7 | paired | +0.37261 | +0.54770 |
| 6 | learned_weights | 7 | paired | +0.36708 | +0.53625 |
| 6 | stacking | 7 | paired | +0.33590 | +0.77609 |
| 6 | threshold | 7 | paired | +0.37261 | +0.54770 |
| 6 | top_k | 7 | paired | +0.37261 | +0.54770 |
| 8 | – | 3 | paired | +0.25372 | +0.32228 |
| 9 | – | 7 | paired | +0.37261 | +0.54770 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32624 | +0.45862 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.33879 | +0.49265 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32216 | +0.44862 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32624 | +0.45862 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01464 | -0.01337 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32145 | +0.45255 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.32707 | +0.47827 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.8329 | 2.1689 | – | – | – |
| 2 | – | – | 0.0986 | 0.6473 | – | 7278592 | – |
| 3 | – | – | 9.9668 | 2.7903 | – | – | – |
| 4 | – | – | 4.0066 | – | backward_elimination 0.3431, best_party 0.2667, cost_aware 0.2948, diversity_selection 0.3423, dynamic_selection 1.9696, equal_weights 1.7894, exhaustive_selection 0.2719, forward_selection 0.3723, learned_weights 2.2162, stacking 1.8650, threshold 0.2690, top_k 0.2760 | 23687168 | – |
| 5 | – | – | 3.2116 | – | backward_elimination 0.3492, best_party 0.4701, cost_aware 0.4372, diversity_selection 0.7836, dynamic_selection 2.2483, equal_weights 2.2654, exhaustive_selection 0.4601, forward_selection 0.4225, learned_weights 2.1721, stacking 2.3674, threshold 0.7643, top_k 0.3630 | 17698816 | – |
| 6 | – | – | 2.6337 | – | backward_elimination 0.2928, best_party 0.2629, cost_aware 0.2599, diversity_selection 0.2697, dynamic_selection 1.6160, equal_weights 1.4430, exhaustive_selection 0.2494, forward_selection 0.2919, learned_weights 1.4716, stacking 1.4177, threshold 0.2928, top_k 0.2962 | 34402304 | – |
| 7 | – | – | 5.6679 | 1.3492 | – | – | – |
| 8 | – | – | 0.1593 | 1.0080 | – | 7258112 | – |
| 9 | – | – | 0.1182 | 0.7981 | – | 5857280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
