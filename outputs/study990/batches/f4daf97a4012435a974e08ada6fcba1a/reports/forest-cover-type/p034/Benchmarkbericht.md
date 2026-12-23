# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12541 | 0.11735 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13010 | 0.12025 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12541 | 0.11735 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12529 | 0.11361 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.24113 | 0.58914 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 1 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 2 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12508 | 0.11354 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15105 | 0.15488 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15105 | 0.15488 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.17861 | 0.17697 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15124 | 0.15502 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26493 | 0.62405 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15105 | 0.15488 |
| 3 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.16910 | 0.17222 |
| 4 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 5 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.11623 | 0.06758 |
| 6 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.15105 | 0.15488 |
| 7 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12992 | 0.12928 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13833 | 0.14479 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.12992 | 0.12928 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13086 | 0.12098 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23297 | 0.56102 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 8 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00027 | +0.02671 |
| 1 | best_party | 4 | paired | +0.00027 | +0.02671 |
| 1 | cost_aware | 4 | paired | +0.00027 | +0.02671 |
| 1 | diversity_selection | 4 | paired | +0.00060 | +0.03052 |
| 1 | dynamic_selection | 4 | paired | +0.00530 | +0.03342 |
| 1 | equal_weights | 4 | paired | +0.00060 | +0.03052 |
| 1 | exhaustive_selection | 4 | paired | +0.00027 | +0.02671 |
| 1 | forward_selection | 4 | paired | +0.00027 | +0.02671 |
| 1 | learned_weights | 4 | paired | +0.00049 | +0.02678 |
| 1 | stacking | 4 | paired | +0.11633 | +0.50231 |
| 1 | threshold | 4 | paired | +0.00027 | +0.02671 |
| 1 | top_k | 4 | paired | +0.00027 | +0.02671 |
| 2 | – | 4 | paired | +0.00027 | +0.02671 |
| 3 | backward_elimination | 7 | paired | +0.04079 | +0.08342 |
| 3 | best_party | 7 | paired | +0.02273 | +0.06609 |
| 3 | cost_aware | 7 | paired | +0.02273 | +0.06609 |
| 3 | diversity_selection | 7 | paired | +0.04079 | +0.08342 |
| 3 | dynamic_selection | 7 | paired | +0.05030 | +0.08817 |
| 3 | equal_weights | 7 | paired | +0.04079 | +0.08342 |
| 3 | exhaustive_selection | 7 | paired | +0.04079 | +0.08342 |
| 3 | forward_selection | 7 | paired | +0.04079 | +0.08342 |
| 3 | learned_weights | 7 | paired | +0.02292 | +0.06623 |
| 3 | stacking | 7 | paired | +0.13662 | +0.53526 |
| 3 | threshold | 7 | paired | +0.02273 | +0.06609 |
| 3 | top_k | 7 | paired | +0.04079 | +0.08342 |
| 5 | – | 9 | paired | -0.01287 | -0.02206 |
| 6 | – | 7 | paired | +0.02273 | +0.06609 |
| 8 | backward_elimination | 9 | paired | +0.00172 | +0.03131 |
| 8 | best_party | 9 | paired | +0.00172 | +0.03131 |
| 8 | cost_aware | 9 | paired | +0.00172 | +0.03131 |
| 8 | diversity_selection | 9 | paired | +0.00082 | +0.03964 |
| 8 | dynamic_selection | 9 | paired | +0.00923 | +0.05514 |
| 8 | equal_weights | 9 | paired | +0.00082 | +0.03964 |
| 8 | exhaustive_selection | 9 | paired | +0.00172 | +0.03131 |
| 8 | forward_selection | 9 | paired | +0.00172 | +0.03131 |
| 8 | learned_weights | 9 | paired | +0.00176 | +0.03133 |
| 8 | stacking | 9 | paired | +0.10387 | +0.47137 |
| 8 | threshold | 9 | paired | +0.00172 | +0.03131 |
| 8 | top_k | 9 | paired | +0.00172 | +0.03131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02161 | +0.05891 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01407 | +0.05119 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11894 | +0.50298 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01407 | +0.05119 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00839 | +0.04145 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00338 | +0.02358 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9273 | – | backward_elimination 1.0247, best_party 0.8566, cost_aware 0.8748, diversity_selection 1.4126, dynamic_selection 1.5290, equal_weights 1.5052, exhaustive_selection 0.7524, forward_selection 0.7164, learned_weights 1.5318, stacking 1.4754, threshold 0.7753, top_k 0.7600 | 25542656 | – |
| 2 | – | – | 0.1922 | 1.1324 | – | 18694144 | – |
| 3 | – | – | 1.7428 | – | backward_elimination 1.7598, best_party 0.8111, cost_aware 0.7340, diversity_selection 1.4915, dynamic_selection 2.0637, equal_weights 1.7544, exhaustive_selection 1.6258, forward_selection 1.4080, learned_weights 1.4778, stacking 1.4852, threshold 0.6526, top_k 1.5790 | 20377600 | – |
| 4 | – | – | 2.5724 | 1.2797 | – | – | – |
| 5 | – | – | 0.2231 | 1.4844 | – | 14766080 | – |
| 6 | – | – | 0.2010 | 1.3315 | – | 20353024 | – |
| 7 | – | – | 2.3773 | 1.6795 | – | – | – |
| 8 | – | – | 2.0305 | – | backward_elimination 0.8876, best_party 0.7996, cost_aware 0.8152, diversity_selection 1.5101, dynamic_selection 1.7395, equal_weights 2.1450, exhaustive_selection 0.9828, forward_selection 0.8003, learned_weights 1.3503, stacking 1.6722, threshold 0.8965, top_k 0.7654 | 20013056 | – |
| 9 | – | – | 3.1576 | 1.4835 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
