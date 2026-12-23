# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.19504 | 0.19697 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.13801 | 0.13829 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16269 | 0.16277 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 1 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.18949 | 0.19102 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.14725 | 0.14729 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15783 | 0.15786 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 3 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.18418 | 0.18524 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.14046 | 0.14063 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17173 | 0.17212 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.17192 | 0.17232 |
| 6 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 7 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.11466 | 0.11619 |
| 8 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.15782 | 0.15785 |
| 9 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.16309 | 0.16318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.02816 | +0.02787 |
| 1 | best_party | 4 | paired | +0.02816 | +0.02787 |
| 1 | cost_aware | 4 | paired | +0.02816 | +0.02787 |
| 1 | diversity_selection | 4 | paired | +0.02816 | +0.02787 |
| 1 | dynamic_selection | 4 | paired | +0.06012 | +0.06166 |
| 1 | equal_weights | 4 | paired | +0.00309 | +0.00298 |
| 1 | exhaustive_selection | 4 | paired | +0.02816 | +0.02787 |
| 1 | forward_selection | 4 | paired | +0.02816 | +0.02787 |
| 1 | learned_weights | 4 | paired | +0.02776 | +0.02746 |
| 1 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 1 | threshold | 4 | paired | +0.02816 | +0.02787 |
| 1 | top_k | 4 | paired | +0.02816 | +0.02787 |
| 2 | backward_elimination | 6 | paired | +0.01475 | +0.01467 |
| 2 | best_party | 6 | paired | +0.01475 | +0.01467 |
| 2 | cost_aware | 6 | paired | +0.01475 | +0.01467 |
| 2 | diversity_selection | 6 | paired | +0.01475 | +0.01467 |
| 2 | dynamic_selection | 6 | paired | +0.04642 | +0.04784 |
| 2 | equal_weights | 6 | paired | +0.00419 | +0.00411 |
| 2 | exhaustive_selection | 6 | paired | +0.01475 | +0.01467 |
| 2 | forward_selection | 6 | paired | +0.01475 | +0.01467 |
| 2 | learned_weights | 6 | paired | +0.01477 | +0.01468 |
| 2 | stacking | 6 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 6 | paired | +0.01475 | +0.01467 |
| 2 | top_k | 6 | paired | +0.01475 | +0.01467 |
| 5 | backward_elimination | 3 | paired | +0.03463 | +0.03476 |
| 5 | best_party | 3 | paired | +0.03463 | +0.03476 |
| 5 | cost_aware | 3 | paired | +0.03463 | +0.03476 |
| 5 | diversity_selection | 3 | paired | +0.03463 | +0.03476 |
| 5 | dynamic_selection | 3 | paired | +0.04689 | +0.04769 |
| 5 | equal_weights | 3 | paired | +0.00317 | +0.00307 |
| 5 | exhaustive_selection | 3 | paired | +0.03463 | +0.03476 |
| 5 | forward_selection | 3 | paired | +0.03463 | +0.03476 |
| 5 | learned_weights | 3 | paired | +0.03444 | +0.03457 |
| 5 | stacking | 3 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 3 | paired | +0.03463 | +0.03476 |
| 5 | top_k | 3 | paired | +0.03463 | +0.03476 |
| 7 | – | 3 | paired | -0.02263 | -0.02136 |
| 8 | – | 6 | paired | +0.01475 | +0.01467 |
| 9 | – | 4 | paired | +0.02816 | +0.02787 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02566 | +0.02557 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00676 | +0.00706 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00348 | +0.00339 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02585 | +0.02577 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05114 | +0.05239 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3462 | – | backward_elimination 0.8548, best_party 0.7102, cost_aware 0.7404, diversity_selection 0.7700, dynamic_selection 1.7531, equal_weights 1.4211, exhaustive_selection 0.6571, forward_selection 0.7468, learned_weights 1.5806, stacking 1.9169, threshold 0.7247, top_k 0.5609 | 23908352 | – |
| 2 | – | – | 2.8592 | – | backward_elimination 0.9189, best_party 0.7521, cost_aware 1.0595, diversity_selection 0.7618, dynamic_selection 1.3431, equal_weights 1.2727, exhaustive_selection 0.9451, forward_selection 1.1512, learned_weights 1.8928, stacking 1.6125, threshold 0.9553, top_k 1.0287 | 18939904 | – |
| 3 | – | – | 7.6210 | 1.7526 | – | – | – |
| 4 | – | – | 9.0501 | 2.3211 | – | – | – |
| 5 | – | – | 0.3375 | – | backward_elimination 1.3730, best_party 1.2144, cost_aware 0.8741, diversity_selection 1.1290, dynamic_selection 1.5400, equal_weights 1.3246, exhaustive_selection 0.7258, forward_selection 1.1315, learned_weights 1.6015, stacking 1.3719, threshold 0.8485, top_k 0.8782 | 7966720 | – |
| 6 | – | – | 7.2246 | 2.0483 | – | – | – |
| 7 | – | – | 0.2187 | 1.0879 | – | 7847936 | – |
| 8 | – | – | 0.1427 | 1.0767 | – | 7999488 | – |
| 9 | – | – | 0.1444 | 1.0928 | – | 6754304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
