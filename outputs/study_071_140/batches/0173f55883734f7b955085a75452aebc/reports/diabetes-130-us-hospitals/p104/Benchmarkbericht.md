# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27918 | 0.55707 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28714 | 0.56022 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31641 | 0.56786 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38650 | 0.58530 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31433 | 0.57013 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.24051 | 0.53968 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27799 | 0.55743 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28983 | 0.56128 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31871 | 0.56893 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38201 | 0.58275 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31735 | 0.56917 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33837 | 0.56172 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.27260 | 0.55339 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.28390 | 0.55784 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31142 | 0.56586 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38924 | 0.58309 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31231 | 0.56670 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32705 | 0.55671 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.31909 | 0.56517 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33373 | 0.56308 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.02917 | -0.01833 |
| 1 | best_party | 9 | paired | -0.02917 | -0.01833 |
| 1 | cost_aware | 9 | paired | -0.02917 | -0.01833 |
| 1 | diversity_selection | 9 | paired | -0.02917 | -0.01833 |
| 1 | dynamic_selection | 9 | paired | -0.08372 | -0.02434 |
| 1 | equal_weights | 9 | paired | -0.07577 | -0.02118 |
| 1 | exhaustive_selection | 9 | paired | -0.02917 | -0.01833 |
| 1 | forward_selection | 9 | paired | -0.02917 | -0.01833 |
| 1 | learned_weights | 9 | paired | -0.04650 | -0.01355 |
| 1 | stacking | 9 | paired | +0.02359 | +0.00389 |
| 1 | threshold | 9 | paired | -0.04857 | -0.01128 |
| 1 | top_k | 9 | paired | -0.02917 | -0.01833 |
| 2 | – | 6 | paired | -0.12601 | -0.04052 |
| 4 | backward_elimination | 3 | paired | -0.02869 | -0.01584 |
| 4 | best_party | 3 | paired | -0.02869 | -0.01584 |
| 4 | cost_aware | 3 | paired | -0.02869 | -0.01584 |
| 4 | diversity_selection | 3 | paired | -0.02869 | -0.01584 |
| 4 | dynamic_selection | 3 | paired | -0.08907 | -0.02014 |
| 4 | equal_weights | 3 | paired | -0.07723 | -0.01629 |
| 4 | exhaustive_selection | 3 | paired | -0.02869 | -0.01584 |
| 4 | forward_selection | 3 | paired | -0.02869 | -0.01584 |
| 4 | learned_weights | 3 | paired | -0.04835 | -0.00864 |
| 4 | stacking | 3 | paired | +0.01495 | +0.00518 |
| 4 | threshold | 3 | paired | -0.04971 | -0.00839 |
| 4 | top_k | 3 | paired | -0.02869 | -0.01584 |
| 5 | backward_elimination | 6 | paired | -0.03947 | -0.02349 |
| 5 | best_party | 6 | paired | -0.03947 | -0.02349 |
| 5 | cost_aware | 6 | paired | -0.03947 | -0.02349 |
| 5 | diversity_selection | 6 | paired | -0.03947 | -0.02349 |
| 5 | dynamic_selection | 6 | paired | -0.09393 | -0.02682 |
| 5 | equal_weights | 6 | paired | -0.08262 | -0.02236 |
| 5 | exhaustive_selection | 6 | paired | -0.03947 | -0.02349 |
| 5 | forward_selection | 6 | paired | -0.03947 | -0.02349 |
| 5 | learned_weights | 6 | paired | -0.05510 | -0.01434 |
| 5 | stacking | 6 | paired | +0.02272 | +0.00289 |
| 5 | threshold | 6 | paired | -0.05421 | -0.01351 |
| 5 | top_k | 6 | paired | -0.03947 | -0.02349 |
| 7 | – | 3 | paired | -0.04797 | -0.01239 |
| 8 | – | 9 | paired | -0.02917 | -0.01833 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02042 | +0.00399 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07854 | -0.01994 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04999 | -0.01217 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08891 | -0.02376 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05083 | -0.01106 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06772 | -0.02374 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03244 | -0.01922 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.3400 | – | backward_elimination 0.1120, best_party 0.0940, cost_aware 0.0940, diversity_selection 0.0944, dynamic_selection 0.1799, equal_weights 0.1755, exhaustive_selection 0.1015, forward_selection 0.1043, learned_weights 0.1917, stacking 0.1900, threshold 0.1514, top_k 0.1056 | – | – |
| 2 | – | – | 0.0074 | 0.0624 | – | – | – |
| 3 | – | – | 19.8225 | 0.2353 | – | – | – |
| 4 | – | – | 5.7100 | – | backward_elimination 0.1075, best_party 0.1031, cost_aware 0.1248, diversity_selection 0.1041, dynamic_selection 0.1981, equal_weights 0.1994, exhaustive_selection 0.1108, forward_selection 0.1303, learned_weights 0.2382, stacking 0.2343, threshold 0.1860, top_k 0.1414 | – | – |
| 5 | – | – | 5.4661 | – | backward_elimination 0.1439, best_party 0.1356, cost_aware 0.1201, diversity_selection 0.1389, dynamic_selection 0.2431, equal_weights 0.2203, exhaustive_selection 0.1414, forward_selection 0.1412, learned_weights 0.2292, stacking 0.2391, threshold 0.1554, top_k 0.1383 | – | – |
| 6 | – | – | 16.5606 | 0.1943 | – | – | – |
| 7 | – | – | 0.0064 | 0.0574 | – | – | – |
| 8 | – | – | 0.0109 | 0.1355 | – | – | – |
| 9 | – | – | 20.7531 | 0.2404 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
