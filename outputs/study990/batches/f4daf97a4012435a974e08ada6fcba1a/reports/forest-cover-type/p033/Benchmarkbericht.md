# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.15105 | 0.15488 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.15105 | 0.15488 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.17861 | 0.17697 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.15124 | 0.15502 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26493 | 0.62405 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.15105 | 0.15488 |
| 1 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16910 | 0.17222 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.11623 | 0.06758 |
| 3 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.15105 | 0.15488 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12541 | 0.11735 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13010 | 0.12025 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12541 | 0.11735 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12529 | 0.11361 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24113 | 0.58914 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 7 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12508 | 0.11354 |
| 8 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12992 | 0.12928 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13833 | 0.14479 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12992 | 0.12928 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13086 | 0.12098 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23297 | 0.56102 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13082 | 0.12095 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.04079 | +0.08342 |
| 1 | best_party | 6 | paired | +0.02273 | +0.06609 |
| 1 | cost_aware | 6 | paired | +0.02273 | +0.06609 |
| 1 | diversity_selection | 6 | paired | +0.04079 | +0.08342 |
| 1 | dynamic_selection | 6 | paired | +0.05030 | +0.08817 |
| 1 | equal_weights | 6 | paired | +0.04079 | +0.08342 |
| 1 | exhaustive_selection | 6 | paired | +0.04079 | +0.08342 |
| 1 | forward_selection | 6 | paired | +0.04079 | +0.08342 |
| 1 | learned_weights | 6 | paired | +0.02292 | +0.06623 |
| 1 | stacking | 6 | paired | +0.13662 | +0.53526 |
| 1 | threshold | 6 | paired | +0.02273 | +0.06609 |
| 1 | top_k | 6 | paired | +0.04079 | +0.08342 |
| 2 | – | 8 | paired | -0.01287 | -0.02206 |
| 3 | – | 6 | paired | +0.02273 | +0.06609 |
| 4 | backward_elimination | 5 | paired | +0.00027 | +0.02671 |
| 4 | best_party | 5 | paired | +0.00027 | +0.02671 |
| 4 | cost_aware | 5 | paired | +0.00027 | +0.02671 |
| 4 | diversity_selection | 5 | paired | +0.00060 | +0.03052 |
| 4 | dynamic_selection | 5 | paired | +0.00530 | +0.03342 |
| 4 | equal_weights | 5 | paired | +0.00060 | +0.03052 |
| 4 | exhaustive_selection | 5 | paired | +0.00027 | +0.02671 |
| 4 | forward_selection | 5 | paired | +0.00027 | +0.02671 |
| 4 | learned_weights | 5 | paired | +0.00049 | +0.02678 |
| 4 | stacking | 5 | paired | +0.11633 | +0.50231 |
| 4 | threshold | 5 | paired | +0.00027 | +0.02671 |
| 4 | top_k | 5 | paired | +0.00027 | +0.02671 |
| 7 | – | 5 | paired | +0.00027 | +0.02671 |
| 9 | backward_elimination | 8 | paired | +0.00172 | +0.03131 |
| 9 | best_party | 8 | paired | +0.00172 | +0.03131 |
| 9 | cost_aware | 8 | paired | +0.00172 | +0.03131 |
| 9 | diversity_selection | 8 | paired | +0.00082 | +0.03964 |
| 9 | dynamic_selection | 8 | paired | +0.00923 | +0.05514 |
| 9 | equal_weights | 8 | paired | +0.00082 | +0.03964 |
| 9 | exhaustive_selection | 8 | paired | +0.00172 | +0.03131 |
| 9 | forward_selection | 8 | paired | +0.00172 | +0.03131 |
| 9 | learned_weights | 8 | paired | +0.00176 | +0.03133 |
| 9 | stacking | 8 | paired | +0.10387 | +0.47137 |
| 9 | threshold | 8 | paired | +0.00172 | +0.03131 |
| 9 | top_k | 8 | paired | +0.00172 | +0.03131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01407 | +0.05119 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01407 | +0.05119 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00338 | +0.02358 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00839 | +0.04145 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01426 | +0.04715 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.11894 | +0.50298 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02161 | +0.05891 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00824 | +0.04137 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.8667 | – | backward_elimination 1.6089, best_party 0.7391, cost_aware 0.8889, diversity_selection 1.4048, dynamic_selection 1.3749, equal_weights 1.4695, exhaustive_selection 1.3454, forward_selection 1.6689, learned_weights 1.6384, stacking 1.6794, threshold 0.8689, top_k 1.7182 | 19873792 | – |
| 2 | – | – | 0.1794 | 1.3282 | – | 12824576 | – |
| 3 | – | – | 0.2202 | 1.2518 | – | 11653120 | – |
| 4 | – | – | 1.9598 | – | backward_elimination 0.9763, best_party 0.9764, cost_aware 0.7282, diversity_selection 1.8465, dynamic_selection 1.4790, equal_weights 1.5948, exhaustive_selection 0.7816, forward_selection 0.5984, learned_weights 1.4081, stacking 1.5309, threshold 0.8048, top_k 0.7039 | 25079808 | – |
| 5 | – | – | 2.5064 | 1.2544 | – | – | – |
| 6 | – | – | 2.3541 | 1.4325 | – | – | – |
| 7 | – | – | 0.1829 | 1.1521 | – | 18477056 | – |
| 8 | – | – | 2.5116 | 1.7320 | – | – | – |
| 9 | – | – | 2.0966 | – | backward_elimination 0.7318, best_party 0.8136, cost_aware 0.8477, diversity_selection 2.0165, dynamic_selection 1.8264, equal_weights 1.7519, exhaustive_selection 0.9175, forward_selection 0.9842, learned_weights 1.7944, stacking 1.6008, threshold 0.7489, top_k 0.8157 | 18567168 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
