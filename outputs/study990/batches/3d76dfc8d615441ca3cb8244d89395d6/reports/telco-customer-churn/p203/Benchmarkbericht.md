# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66239 | 0.77786 |
| 2 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68070 | 0.77360 |
| 2 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68070 | 0.77360 |
| 2 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66239 | 0.77786 |
| 2 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57615 | 0.77005 |
| 2 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61463 | 0.77573 |
| 2 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66239 | 0.77786 |
| 2 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66239 | 0.77786 |
| 2 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65429 | 0.78070 |
| 2 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68351 | 0.78992 |
| 2 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66792 | 0.78566 |
| 2 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66239 | 0.77786 |
| 3 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67002 | 0.78070 |
| 3 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65403 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65403 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65403 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55416 | 0.75940 |
| 3 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61204 | 0.76579 |
| 3 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67002 | 0.78070 |
| 3 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65403 | 0.76224 |
| 3 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64984 | 0.77999 |
| 3 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66679 | 0.78353 |
| 3 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67002 | 0.78070 |
| 3 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67002 | 0.78070 |
| 4 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60376 | 0.71753 |
| 5 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 6 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64005 | 0.74450 |
| 7 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66324 | 0.77786 |
| 7 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54215 | 0.75869 |
| 7 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59196 | 0.76366 |
| 7 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66805 | 0.77857 |
| 7 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68529 | 0.77928 |
| 7 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66242 | 0.78070 |
| 7 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68539 | 0.77147 |
| 8 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 9 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.73456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.03956 | +0.00213 |
| 2 | best_party | 5 | paired | -0.02125 | -0.00213 |
| 2 | cost_aware | 5 | paired | -0.02125 | -0.00213 |
| 2 | diversity_selection | 5 | paired | -0.03956 | +0.00213 |
| 2 | dynamic_selection | 5 | paired | -0.12580 | -0.00568 |
| 2 | equal_weights | 5 | paired | -0.08733 | +0.00000 |
| 2 | exhaustive_selection | 5 | paired | -0.03956 | +0.00213 |
| 2 | forward_selection | 5 | paired | -0.03956 | +0.00213 |
| 2 | learned_weights | 5 | paired | -0.04767 | +0.00497 |
| 2 | stacking | 5 | paired | -0.01844 | +0.01419 |
| 2 | threshold | 5 | paired | -0.03404 | +0.00994 |
| 2 | top_k | 5 | paired | -0.03956 | +0.00213 |
| 3 | backward_elimination | 1 | paired | -0.02577 | +0.01632 |
| 3 | best_party | 1 | paired | -0.04176 | -0.00213 |
| 3 | cost_aware | 1 | paired | -0.04176 | -0.00213 |
| 3 | diversity_selection | 1 | paired | -0.04176 | -0.00213 |
| 3 | dynamic_selection | 1 | paired | -0.14163 | -0.00497 |
| 3 | equal_weights | 1 | paired | -0.08375 | +0.00142 |
| 3 | exhaustive_selection | 1 | paired | -0.02577 | +0.01632 |
| 3 | forward_selection | 1 | paired | -0.04176 | -0.00213 |
| 3 | learned_weights | 1 | paired | -0.04595 | +0.01561 |
| 3 | stacking | 1 | paired | -0.02900 | +0.01916 |
| 3 | threshold | 1 | paired | -0.02577 | +0.01632 |
| 3 | top_k | 1 | paired | -0.02577 | +0.01632 |
| 4 | – | 8 | paired | -0.10468 | -0.06104 |
| 6 | – | 1 | paired | -0.05574 | -0.01987 |
| 7 | backward_elimination | 8 | paired | -0.04520 | -0.00071 |
| 7 | best_party | 8 | paired | -0.02305 | -0.00710 |
| 7 | cost_aware | 8 | paired | -0.02305 | -0.00710 |
| 7 | diversity_selection | 8 | paired | -0.02305 | -0.00710 |
| 7 | dynamic_selection | 8 | paired | -0.16630 | -0.01987 |
| 7 | equal_weights | 8 | paired | -0.11648 | -0.01490 |
| 7 | exhaustive_selection | 8 | paired | -0.02305 | -0.00710 |
| 7 | forward_selection | 8 | paired | -0.02305 | -0.00710 |
| 7 | learned_weights | 8 | paired | -0.04040 | +0.00000 |
| 7 | stacking | 8 | paired | -0.02316 | +0.00071 |
| 7 | threshold | 8 | paired | -0.04602 | +0.00213 |
| 7 | top_k | 8 | paired | -0.02305 | -0.00710 |
| 9 | – | 5 | paired | -0.10085 | -0.04116 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02869 | -0.00379 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03479 | -0.00237 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08709 | -0.04069 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02353 | +0.01136 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03479 | -0.00237 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02946 | +0.00379 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04467 | +0.00686 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03528 | +0.00946 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09585 | -0.00449 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02946 | +0.00379 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02869 | -0.00379 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14458 | -0.01017 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03684 | +0.00591 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0766 | 0.0746 | – | – | – |
| 2 | – | – | 0.3372 | – | backward_elimination 0.2403, best_party 0.0437, cost_aware 0.0370, diversity_selection 0.1600, dynamic_selection 0.3439, equal_weights 0.2898, exhaustive_selection 0.1931, forward_selection 0.2272, learned_weights 0.3780, stacking 0.3284, threshold 0.1130, top_k 0.1929 | 6307840 | – |
| 3 | – | – | 0.2376 | – | backward_elimination 0.1770, best_party 0.0425, cost_aware 0.0240, diversity_selection 0.0255, dynamic_selection 0.1123, equal_weights 0.1495, exhaustive_selection 0.0758, forward_selection 0.0260, learned_weights 0.1262, stacking 0.1336, threshold 0.0725, top_k 0.0683 | 6713344 | – |
| 4 | – | – | 0.0258 | 0.0253 | – | 106496 | – |
| 5 | – | – | 0.0823 | 0.0569 | – | – | – |
| 6 | – | – | 0.0149 | 0.0349 | – | 77824 | – |
| 7 | – | – | 0.3117 | – | backward_elimination 0.0588, best_party 0.0182, cost_aware 0.0193, diversity_selection 0.0187, dynamic_selection 0.1110, equal_weights 0.1180, exhaustive_selection 0.0193, forward_selection 0.0416, learned_weights 0.1566, stacking 0.1467, threshold 0.0535, top_k 0.0195 | 5996544 | – |
| 8 | – | – | 0.0983 | 0.0800 | – | – | – |
| 9 | – | – | 0.0165 | 0.0404 | – | 81920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
