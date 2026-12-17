# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.20121 | 0.20391 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14714 | 0.14718 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15872 | 0.15876 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15939 | 0.15944 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.10330 | 0.10582 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30618 | 0.33720 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15360 | 0.15360 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29474 | 0.32116 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29539 | 0.32205 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.19309 | 0.19492 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14046 | 0.14063 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14798 | 0.14801 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.14889 | 0.14890 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.01632 | +0.01626 |
| 2 | best_party | 9 | paired | +0.01632 | +0.01626 |
| 2 | cost_aware | 9 | paired | +0.01632 | +0.01626 |
| 2 | diversity_selection | 9 | paired | +0.01632 | +0.01626 |
| 2 | dynamic_selection | 9 | paired | +0.05814 | +0.06073 |
| 2 | equal_weights | 9 | paired | +0.00407 | +0.00400 |
| 2 | exhaustive_selection | 9 | paired | +0.01632 | +0.01626 |
| 2 | forward_selection | 9 | paired | +0.01632 | +0.01626 |
| 2 | learned_weights | 9 | paired | +0.01565 | +0.01558 |
| 2 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 9 | paired | +0.01632 | +0.01626 |
| 2 | top_k | 9 | paired | +0.01632 | +0.01626 |
| 4 | – | 9 | paired | +0.01632 | +0.01626 |
| 5 | – | 3 | paired | -0.03162 | -0.02949 |
| 6 | – | 1 | paired | +0.01159 | +0.01135 |
| 7 | backward_elimination | 3 | paired | +0.16047 | +0.18674 |
| 7 | best_party | 3 | paired | +0.16047 | +0.18674 |
| 7 | cost_aware | 3 | paired | +0.16047 | +0.18674 |
| 7 | diversity_selection | 3 | paired | +0.16047 | +0.18674 |
| 7 | dynamic_selection | 3 | paired | +0.17126 | +0.20189 |
| 7 | equal_weights | 3 | paired | +0.01868 | +0.01829 |
| 7 | exhaustive_selection | 3 | paired | +0.16047 | +0.18674 |
| 7 | forward_selection | 3 | paired | +0.16047 | +0.18674 |
| 7 | learned_weights | 3 | paired | +0.15982 | +0.18584 |
| 7 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 3 | paired | +0.16047 | +0.18674 |
| 7 | top_k | 3 | paired | +0.16047 | +0.18674 |
| 8 | backward_elimination | 1 | paired | +0.01159 | +0.01135 |
| 8 | best_party | 1 | paired | +0.01159 | +0.01135 |
| 8 | cost_aware | 1 | paired | +0.01159 | +0.01135 |
| 8 | diversity_selection | 1 | paired | +0.01159 | +0.01135 |
| 8 | dynamic_selection | 1 | paired | +0.05580 | +0.05736 |
| 8 | equal_weights | 1 | paired | +0.00317 | +0.00307 |
| 8 | exhaustive_selection | 1 | paired | +0.01159 | +0.01135 |
| 8 | forward_selection | 1 | paired | +0.01159 | +0.01135 |
| 8 | learned_weights | 1 | paired | +0.01069 | +0.01045 |
| 8 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 8 | threshold | 1 | paired | +0.01159 | +0.01135 |
| 8 | top_k | 1 | paired | +0.01159 | +0.01135 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00864 | +0.00845 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09507 | +0.10666 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00123 | -0.00063 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06205 | +0.07063 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06280 | +0.07145 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.3620 | 2.9968 | – | – | – |
| 2 | – | – | 2.3032 | – | backward_elimination 0.9621, best_party 0.9974, cost_aware 1.1092, diversity_selection 1.1953, dynamic_selection 3.3028, equal_weights 2.9106, exhaustive_selection 1.1263, forward_selection 1.5437, learned_weights 2.0524, stacking 2.5543, threshold 1.3374, top_k 1.7314 | 34832384 | – |
| 3 | – | – | 11.0402 | 3.2001 | – | – | – |
| 4 | – | – | 0.2082 | 1.7577 | – | 7385088 | – |
| 5 | – | – | 0.1444 | 1.9099 | – | 6217728 | – |
| 6 | – | – | 0.2269 | 2.0284 | – | 5701632 | – |
| 7 | – | – | 5.0620 | – | backward_elimination 0.6544, best_party 0.5683, cost_aware 0.5768, diversity_selection 0.7946, dynamic_selection 1.8747, equal_weights 2.2509, exhaustive_selection 0.8566, forward_selection 0.5615, learned_weights 2.1180, stacking 2.1723, threshold 0.8876, top_k 0.9181 | 26648576 | – |
| 8 | – | – | 3.5984 | – | backward_elimination 1.1010, best_party 1.2248, cost_aware 1.1866, diversity_selection 0.8460, dynamic_selection 1.6602, equal_weights 1.8270, exhaustive_selection 1.0175, forward_selection 1.2970, learned_weights 1.8440, stacking 1.7446, threshold 0.9841, top_k 0.9540 | 15929344 | – |
| 9 | – | – | 9.9648 | 2.3159 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
