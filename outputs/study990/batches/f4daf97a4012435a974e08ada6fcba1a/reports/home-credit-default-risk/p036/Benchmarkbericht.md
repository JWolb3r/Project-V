# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.12586 | 0.12663 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.17966 | 0.18045 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14034 | 0.14051 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15824 | 0.15827 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.15867 | 0.15871 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.17437 | 0.17485 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.13773 | 0.13801 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.13100 | 0.13154 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.13773 | 0.13801 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14521 | 0.14528 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.18689 | 0.18820 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.14697 | 0.14702 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.12944 | 0.13001 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.16352 | 0.16365 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | +0.01029 | +0.00997 |
| 4 | – | 1 | paired | -0.01143 | -0.01093 |
| 5 | backward_elimination | 1 | paired | +0.02138 | +0.02115 |
| 5 | best_party | 1 | paired | +0.02138 | +0.02115 |
| 5 | cost_aware | 1 | paired | +0.02138 | +0.02115 |
| 5 | diversity_selection | 1 | paired | +0.02138 | +0.02115 |
| 5 | dynamic_selection | 1 | paired | +0.04237 | +0.04289 |
| 5 | equal_weights | 1 | paired | +0.00305 | +0.00296 |
| 5 | exhaustive_selection | 1 | paired | +0.02138 | +0.02115 |
| 5 | forward_selection | 1 | paired | +0.02138 | +0.02115 |
| 5 | learned_weights | 1 | paired | +0.02095 | +0.02071 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.02138 | +0.02115 |
| 5 | top_k | 1 | paired | +0.02138 | +0.02115 |
| 6 | – | 9 | paired | +0.02045 | +0.02047 |
| 7 | backward_elimination | 3 | paired | +0.01029 | +0.00997 |
| 7 | best_party | 3 | paired | +0.01029 | +0.00997 |
| 7 | cost_aware | 3 | paired | +0.01029 | +0.00997 |
| 7 | diversity_selection | 3 | paired | +0.01029 | +0.00997 |
| 7 | dynamic_selection | 3 | paired | +0.03944 | +0.03954 |
| 7 | equal_weights | 3 | paired | +0.00280 | +0.00270 |
| 7 | exhaustive_selection | 3 | paired | +0.01029 | +0.00997 |
| 7 | forward_selection | 3 | paired | +0.01029 | +0.00997 |
| 7 | learned_weights | 3 | paired | -0.00393 | -0.00377 |
| 7 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 3 | paired | +0.00280 | +0.00270 |
| 7 | top_k | 3 | paired | +0.01029 | +0.00997 |
| 8 | backward_elimination | 9 | paired | +0.02045 | +0.02047 |
| 8 | best_party | 9 | paired | +0.02045 | +0.02047 |
| 8 | cost_aware | 9 | paired | +0.02045 | +0.02047 |
| 8 | diversity_selection | 9 | paired | +0.02045 | +0.02047 |
| 8 | dynamic_selection | 9 | paired | +0.04382 | +0.04502 |
| 8 | equal_weights | 9 | paired | +0.00391 | +0.00384 |
| 8 | exhaustive_selection | 9 | paired | +0.02045 | +0.02047 |
| 8 | forward_selection | 9 | paired | +0.02045 | +0.02047 |
| 8 | learned_weights | 9 | paired | -0.01362 | -0.01317 |
| 8 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 9 | paired | +0.02045 | +0.02047 |
| 8 | top_k | 9 | paired | +0.02045 | +0.02047 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01488 | +0.01477 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00113 | +0.00126 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00644 | +0.00650 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00325 | +0.00317 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04188 | +0.04249 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01737 | +0.01720 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.5668 | 3.4058 | – | – | – |
| 2 | – | – | 0.2176 | 1.4617 | – | 6938624 | – |
| 3 | – | – | 11.3319 | 2.4099 | – | – | – |
| 4 | – | – | 0.2647 | 2.2306 | – | 5701632 | – |
| 5 | – | – | 3.4654 | – | backward_elimination 1.5178, best_party 1.4348, cost_aware 1.5247, diversity_selection 1.7713, dynamic_selection 3.8457, equal_weights 2.6738, exhaustive_selection 1.2490, forward_selection 1.3592, learned_weights 2.5367, stacking 2.9644, threshold 1.2098, top_k 2.2833 | 33415168 | – |
| 6 | – | – | 0.1377 | 1.1410 | – | 7106560 | – |
| 7 | – | – | 2.6046 | – | backward_elimination 1.5338, best_party 1.9040, cost_aware 1.4610, diversity_selection 1.6474, dynamic_selection 3.0251, equal_weights 2.3237, exhaustive_selection 1.7760, forward_selection 1.8742, learned_weights 3.1199, stacking 2.6747, threshold 3.3380, top_k 1.4152 | 24326144 | – |
| 8 | – | – | 4.1114 | – | backward_elimination 1.7634, best_party 2.3024, cost_aware 2.0505, diversity_selection 2.0555, dynamic_selection 3.2742, equal_weights 3.3204, exhaustive_selection 2.0521, forward_selection 1.6917, learned_weights 3.2999, stacking 4.2261, threshold 1.6253, top_k 1.1333 | 35352576 | – |
| 9 | – | – | 10.0074 | 2.4348 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
