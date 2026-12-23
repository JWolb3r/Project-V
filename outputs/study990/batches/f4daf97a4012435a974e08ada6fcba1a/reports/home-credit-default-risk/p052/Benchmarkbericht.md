# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51582 | 0.74429 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.13146 | 0.13199 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51615 | 0.75250 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52287 | 0.78209 |
| 3 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.17688 | 0.17754 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50440 | 0.70397 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52267 | 0.88337 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.14297 | 0.14308 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51295 | 0.88978 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 5 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51131 | 0.89215 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.15211 | 0.15211 |
| 7 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.13606 | 0.13638 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50414 | 0.68115 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.11644 | 0.11783 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51775 | 0.71118 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52215 | 0.72187 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.38794 | +0.64678 |
| 2 | best_party | 4 | paired | +0.38794 | +0.64678 |
| 2 | cost_aware | 4 | paired | +0.38794 | +0.64678 |
| 2 | diversity_selection | 4 | paired | +0.38794 | +0.64678 |
| 2 | dynamic_selection | 4 | paired | +0.38090 | +0.60898 |
| 2 | equal_weights | 4 | paired | -0.00347 | -0.00332 |
| 2 | exhaustive_selection | 4 | paired | +0.38794 | +0.64678 |
| 2 | forward_selection | 4 | paired | +0.38794 | +0.64678 |
| 2 | learned_weights | 4 | paired | +0.38123 | +0.61719 |
| 2 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 2 | threshold | 4 | paired | +0.38794 | +0.64678 |
| 2 | top_k | 4 | paired | +0.38794 | +0.64678 |
| 3 | – | 1 | paired | +0.03959 | +0.03998 |
| 5 | backward_elimination | 9 | paired | +0.36824 | +0.74897 |
| 5 | best_party | 9 | paired | +0.36824 | +0.74897 |
| 5 | cost_aware | 9 | paired | +0.36824 | +0.74897 |
| 5 | diversity_selection | 9 | paired | +0.36133 | +0.56079 |
| 5 | dynamic_selection | 9 | paired | +0.37960 | +0.74019 |
| 5 | equal_weights | 9 | paired | -0.00010 | -0.00010 |
| 5 | exhaustive_selection | 9 | paired | +0.36824 | +0.74897 |
| 5 | forward_selection | 9 | paired | +0.36824 | +0.74897 |
| 5 | learned_weights | 9 | paired | +0.36988 | +0.74660 |
| 5 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 5 | threshold | 9 | paired | +0.36824 | +0.74897 |
| 5 | top_k | 9 | paired | +0.36824 | +0.74897 |
| 6 | – | 9 | paired | +0.00904 | +0.00893 |
| 7 | – | 4 | paired | +0.00113 | +0.00107 |
| 8 | backward_elimination | 1 | paired | +0.38486 | +0.58431 |
| 8 | best_party | 1 | paired | +0.38486 | +0.58431 |
| 8 | cost_aware | 1 | paired | +0.38486 | +0.58431 |
| 8 | diversity_selection | 1 | paired | +0.38486 | +0.58431 |
| 8 | dynamic_selection | 1 | paired | +0.36685 | +0.54360 |
| 8 | equal_weights | 1 | paired | -0.02085 | -0.01972 |
| 8 | exhaustive_selection | 1 | paired | +0.38486 | +0.58431 |
| 8 | forward_selection | 1 | paired | +0.38486 | +0.58431 |
| 8 | learned_weights | 1 | paired | +0.38045 | +0.57363 |
| 8 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 8 | threshold | 1 | paired | +0.38486 | +0.58431 |
| 8 | top_k | 1 | paired | +0.38486 | +0.58431 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.37804 | +0.59729 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01659 | +0.01666 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.37719 | +0.64581 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00814 | -0.00771 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.37578 | +0.63092 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.38035 | +0.66002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.4594 | 1.6811 | – | – | – |
| 2 | – | – | 7.7926 | – | backward_elimination 0.3323, best_party 0.3825, cost_aware 0.3229, diversity_selection 0.2922, dynamic_selection 2.3353, equal_weights 2.4408, exhaustive_selection 0.5682, forward_selection 0.3329, learned_weights 5.5743, stacking 2.1352, threshold 0.4694, top_k 0.2784 | 24113152 | – |
| 3 | – | – | 0.1703 | 0.8107 | – | 7270400 | – |
| 4 | – | – | 16.0707 | 3.9816 | – | – | – |
| 5 | – | – | 5.3690 | – | backward_elimination 0.6067, best_party 0.3735, cost_aware 0.4229, diversity_selection 0.6994, dynamic_selection 2.9963, equal_weights 3.1570, exhaustive_selection 0.4114, forward_selection 0.3410, learned_weights 2.4584, stacking 2.2291, threshold 0.3885, top_k 0.4788 | 33538048 | – |
| 6 | – | – | 0.1411 | 1.1378 | – | 5697536 | – |
| 7 | – | – | 0.1951 | 1.2368 | – | 7589888 | – |
| 8 | – | – | 4.9396 | – | backward_elimination 0.5844, best_party 0.5154, cost_aware 0.4780, diversity_selection 0.3399, dynamic_selection 2.6985, equal_weights 2.4548, exhaustive_selection 0.4048, forward_selection 0.5054, learned_weights 3.3637, stacking 3.2438, threshold 0.7191, top_k 0.6503 | 35299328 | – |
| 9 | – | – | 10.4383 | 2.4293 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
