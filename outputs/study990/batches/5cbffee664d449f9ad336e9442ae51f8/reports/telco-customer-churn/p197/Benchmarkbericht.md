# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70269 | 0.78141 |
| 2 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67036 | 0.76153 |
| 2 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67036 | 0.76153 |
| 2 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68193 | 0.78992 |
| 2 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67036 | 0.76153 |
| 2 | telco-customer-churn | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69401 | 0.78850 |
| 2 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 2 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70561 | 0.78637 |
| 3 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 4 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68508 | 0.76437 |
| 5 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 5 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70919 | 0.78282 |
| 5 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70919 | 0.78282 |
| 5 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70919 | 0.78282 |
| 5 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67858 | 0.79418 |
| 5 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 5 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 5 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70919 | 0.78282 |
| 5 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71327 | 0.79560 |
| 5 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70430 | 0.79773 |
| 5 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 5 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 6 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.67036 | 0.76153 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68508 | 0.76437 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68508 | 0.76437 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64758 | 0.77857 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68996 | 0.78424 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69004 | 0.78070 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00690 | +0.01703 |
| 2 | backward_elimination | 7 | paired | -0.00283 | +0.00781 |
| 2 | best_party | 7 | paired | -0.03808 | -0.01703 |
| 2 | cost_aware | 7 | paired | -0.03808 | -0.01703 |
| 2 | diversity_selection | 7 | paired | -0.00283 | +0.00781 |
| 2 | dynamic_selection | 7 | paired | -0.02651 | +0.01136 |
| 2 | equal_weights | 7 | paired | -0.00283 | +0.00781 |
| 2 | exhaustive_selection | 7 | paired | -0.00283 | +0.00781 |
| 2 | forward_selection | 7 | paired | -0.03808 | -0.01703 |
| 2 | learned_weights | 7 | paired | -0.00283 | +0.00781 |
| 2 | stacking | 7 | paired | -0.01444 | +0.00994 |
| 2 | threshold | 7 | paired | -0.00283 | +0.00781 |
| 2 | top_k | 7 | paired | -0.00283 | +0.00781 |
| 4 | – | 6 | paired | -0.01687 | -0.01136 |
| 5 | backward_elimination | 3 | paired | +0.02094 | +0.03478 |
| 5 | best_party | 3 | paired | +0.01340 | +0.01845 |
| 5 | cost_aware | 3 | paired | +0.01340 | +0.01845 |
| 5 | diversity_selection | 3 | paired | +0.01340 | +0.01845 |
| 5 | dynamic_selection | 3 | paired | -0.01721 | +0.02981 |
| 5 | equal_weights | 3 | paired | +0.02094 | +0.03478 |
| 5 | exhaustive_selection | 3 | paired | +0.02094 | +0.03478 |
| 5 | forward_selection | 3 | paired | +0.01340 | +0.01845 |
| 5 | learned_weights | 3 | paired | +0.01748 | +0.03123 |
| 5 | stacking | 3 | paired | +0.00851 | +0.03336 |
| 5 | threshold | 3 | paired | +0.02094 | +0.03478 |
| 5 | top_k | 3 | paired | +0.02094 | +0.03478 |
| 8 | – | 7 | paired | -0.03808 | -0.01703 |
| 9 | backward_elimination | 6 | paired | -0.01191 | +0.00497 |
| 9 | best_party | 6 | paired | -0.01687 | -0.01136 |
| 9 | cost_aware | 6 | paired | -0.01687 | -0.01136 |
| 9 | diversity_selection | 6 | paired | -0.01191 | +0.00497 |
| 9 | dynamic_selection | 6 | paired | -0.05437 | +0.00284 |
| 9 | equal_weights | 6 | paired | -0.01191 | +0.00497 |
| 9 | exhaustive_selection | 6 | paired | -0.01191 | +0.00497 |
| 9 | forward_selection | 6 | paired | -0.01191 | +0.00497 |
| 9 | learned_weights | 6 | paired | -0.01191 | +0.00497 |
| 9 | stacking | 6 | paired | -0.01199 | +0.00852 |
| 9 | threshold | 6 | paired | -0.01191 | +0.00497 |
| 9 | top_k | 6 | paired | -0.01191 | +0.00497 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00207 | +0.01585 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01220 | +0.00213 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00207 | +0.01585 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00597 | +0.01727 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00207 | +0.01585 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00091 | +0.01467 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01385 | -0.00331 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00207 | +0.01585 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03270 | +0.01467 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01385 | -0.00331 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01602 | -0.00379 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.00207 | +0.01585 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00045 | +0.01041 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0282 | 0.1007 | – | 184320 | – |
| 2 | – | – | 0.2440 | – | backward_elimination 0.2223, best_party 0.0457, cost_aware 0.0420, diversity_selection 0.1405, dynamic_selection 0.1732, equal_weights 0.1337, exhaustive_selection 0.2698, forward_selection 0.0681, learned_weights 0.1989, stacking 0.2261, threshold 0.2196, top_k 0.1720 | 6582272 | – |
| 3 | – | – | 0.1264 | 0.1058 | – | – | – |
| 4 | – | – | 0.0253 | 0.0921 | – | 131072 | – |
| 5 | – | – | 0.2110 | – | backward_elimination 0.1870, best_party 0.0665, cost_aware 0.0552, diversity_selection 0.0584, dynamic_selection 0.1661, equal_weights 0.2685, exhaustive_selection 0.2434, forward_selection 0.0960, learned_weights 0.1584, stacking 0.1478, threshold 0.1969, top_k 0.2279 | 6836224 | – |
| 6 | – | – | 0.1162 | 0.0996 | – | – | – |
| 7 | – | – | 0.1789 | 0.1224 | – | – | – |
| 8 | – | – | 0.0241 | 0.0778 | – | 180224 | – |
| 9 | – | – | 0.2315 | – | backward_elimination 0.1829, best_party 0.0641, cost_aware 0.0643, diversity_selection 0.1525, dynamic_selection 0.1459, equal_weights 0.1428, exhaustive_selection 0.1920, forward_selection 0.1383, learned_weights 0.1280, stacking 0.1357, threshold 0.1238, top_k 0.1304 | 6533120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
