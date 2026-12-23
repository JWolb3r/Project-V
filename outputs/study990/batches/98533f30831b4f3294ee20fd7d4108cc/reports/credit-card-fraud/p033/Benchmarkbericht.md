# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50019 | 0.97061 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56038 | 0.99259 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60352 | 0.99199 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60371 | 0.99201 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59920 | 0.99470 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62894 | 0.99403 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 3 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 4 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51995 | 0.99094 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58881 | 0.99056 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50932 | 0.96930 |
| 8 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63171 | 0.99410 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.04029 | -0.00848 |
| 2 | backward_elimination | 4 | paired | +0.06323 | +0.01292 |
| 2 | best_party | 4 | paired | +0.06323 | +0.01292 |
| 2 | cost_aware | 4 | paired | +0.06323 | +0.01292 |
| 2 | diversity_selection | 4 | paired | +0.06323 | +0.01292 |
| 2 | dynamic_selection | 4 | paired | +0.01990 | +0.01350 |
| 2 | equal_weights | 4 | paired | +0.00625 | +0.00279 |
| 2 | exhaustive_selection | 4 | paired | +0.06323 | +0.01292 |
| 2 | forward_selection | 4 | paired | +0.06323 | +0.01292 |
| 2 | learned_weights | 4 | paired | +0.06305 | +0.01290 |
| 2 | stacking | 4 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 4 | paired | +0.06323 | +0.01292 |
| 2 | top_k | 4 | paired | +0.06323 | +0.01292 |
| 3 | backward_elimination | 6 | paired | +0.09123 | +0.01501 |
| 3 | best_party | 6 | paired | +0.09123 | +0.01501 |
| 3 | cost_aware | 6 | paired | +0.09123 | +0.01501 |
| 3 | diversity_selection | 6 | paired | +0.09123 | +0.01501 |
| 3 | dynamic_selection | 6 | paired | +0.05872 | +0.01561 |
| 3 | equal_weights | 6 | paired | +0.00625 | +0.00279 |
| 3 | exhaustive_selection | 6 | paired | +0.09123 | +0.01501 |
| 3 | forward_selection | 6 | paired | +0.09123 | +0.01501 |
| 3 | learned_weights | 6 | paired | +0.08846 | +0.01494 |
| 3 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 6 | paired | +0.09123 | +0.01501 |
| 3 | top_k | 6 | paired | +0.09123 | +0.01501 |
| 5 | backward_elimination | 9 | paired | +0.04833 | +0.01146 |
| 5 | best_party | 9 | paired | +0.04833 | +0.01146 |
| 5 | cost_aware | 9 | paired | +0.04833 | +0.01146 |
| 5 | diversity_selection | 9 | paired | +0.04833 | +0.01146 |
| 5 | dynamic_selection | 9 | paired | -0.02053 | +0.01185 |
| 5 | equal_weights | 9 | paired | +0.00625 | +0.00279 |
| 5 | exhaustive_selection | 9 | paired | +0.04833 | +0.01146 |
| 5 | forward_selection | 9 | paired | +0.04833 | +0.01146 |
| 5 | learned_weights | 9 | paired | +0.04833 | +0.01146 |
| 5 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 9 | paired | +0.04833 | +0.01146 |
| 5 | top_k | 9 | paired | +0.04833 | +0.01146 |
| 7 | – | 4 | paired | -0.03116 | -0.00980 |
| 8 | – | 6 | paired | +0.09123 | +0.01501 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06661 | +0.01310 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00659 | -0.00109 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01936 | +0.01365 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06760 | +0.01313 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00625 | +0.00279 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0499 | 0.3254 | – | 9744384 | – |
| 2 | – | – | 0.7087 | – | backward_elimination 0.1691, best_party 0.0952, cost_aware 0.1095, diversity_selection 0.1121, dynamic_selection 0.2082, equal_weights 0.2481, exhaustive_selection 0.0940, forward_selection 0.1236, learned_weights 0.2358, stacking 0.2813, threshold 0.1102, top_k 0.1414 | 10743808 | – |
| 3 | – | – | 0.5179 | – | backward_elimination 0.1263, best_party 0.1233, cost_aware 0.1216, diversity_selection 0.1385, dynamic_selection 0.2178, equal_weights 0.2526, exhaustive_selection 0.1781, forward_selection 0.1646, learned_weights 0.2998, stacking 0.3389, threshold 0.1676, top_k 0.1448 | 10276864 | – |
| 4 | – | – | 0.7962 | 0.2481 | – | – | – |
| 5 | – | – | 0.6896 | – | backward_elimination 0.1161, best_party 0.1301, cost_aware 0.1139, diversity_selection 0.1041, dynamic_selection 0.3540, equal_weights 0.2629, exhaustive_selection 0.1365, forward_selection 0.1716, learned_weights 0.2738, stacking 0.3087, threshold 0.1320, top_k 0.1518 | 11423744 | – |
| 6 | – | – | 0.7600 | 0.2912 | – | – | – |
| 7 | – | – | 0.0454 | 0.2679 | – | 10022912 | – |
| 8 | – | – | 0.0511 | 0.2430 | – | 6492160 | – |
| 9 | – | – | 0.7650 | 0.3110 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
