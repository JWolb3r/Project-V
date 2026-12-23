# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46039 | 0.72250 |
| 3 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 4 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65619 | 0.75940 |
| 5 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54243 | 0.76153 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58320 | 0.76792 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68512 | 0.78211 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69807 | 0.78637 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66108 | 0.78211 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 7 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68080 | 0.77076 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48528 | 0.74663 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57282 | 0.76579 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69265 | 0.78708 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72312 | 0.80199 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65606 | 0.78779 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69335 | 0.78070 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66333 | 0.76650 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47193 | 0.74166 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52693 | 0.75160 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.63981 | 0.77431 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74097 | 0.81050 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64657 | 0.78070 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67488 | 0.75444 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.27879 | -0.08517 |
| 4 | – | 3 | paired | -0.08552 | -0.05394 |
| 6 | backward_elimination | 1 | paired | -0.04139 | -0.02910 |
| 6 | best_party | 1 | paired | -0.04139 | -0.02910 |
| 6 | cost_aware | 1 | paired | -0.04139 | -0.02910 |
| 6 | diversity_selection | 1 | paired | -0.04139 | -0.02910 |
| 6 | dynamic_selection | 1 | paired | -0.17976 | -0.03833 |
| 6 | equal_weights | 1 | paired | -0.13899 | -0.03194 |
| 6 | exhaustive_selection | 1 | paired | -0.04139 | -0.02910 |
| 6 | forward_selection | 1 | paired | -0.04139 | -0.02910 |
| 6 | learned_weights | 1 | paired | -0.03707 | -0.01774 |
| 6 | stacking | 1 | paired | -0.02413 | -0.01348 |
| 6 | threshold | 1 | paired | -0.06111 | -0.01774 |
| 6 | top_k | 1 | paired | -0.04139 | -0.02910 |
| 7 | – | 1 | paired | -0.04139 | -0.02910 |
| 8 | backward_elimination | 3 | paired | -0.04837 | -0.03265 |
| 8 | best_party | 3 | paired | -0.04837 | -0.03265 |
| 8 | cost_aware | 3 | paired | -0.04837 | -0.03265 |
| 8 | diversity_selection | 3 | paired | -0.04837 | -0.03265 |
| 8 | dynamic_selection | 3 | paired | -0.25643 | -0.06671 |
| 8 | equal_weights | 3 | paired | -0.16889 | -0.04755 |
| 8 | exhaustive_selection | 3 | paired | -0.04837 | -0.03265 |
| 8 | forward_selection | 3 | paired | -0.04837 | -0.03265 |
| 8 | learned_weights | 3 | paired | -0.04906 | -0.02626 |
| 8 | stacking | 3 | paired | -0.01860 | -0.01136 |
| 8 | threshold | 3 | paired | -0.08565 | -0.02555 |
| 8 | top_k | 3 | paired | -0.04837 | -0.03265 |
| 9 | backward_elimination | 5 | paired | -0.07586 | -0.04116 |
| 9 | best_party | 5 | paired | -0.06430 | -0.05323 |
| 9 | cost_aware | 5 | paired | -0.06430 | -0.05323 |
| 9 | diversity_selection | 5 | paired | -0.06430 | -0.05323 |
| 9 | dynamic_selection | 5 | paired | -0.26725 | -0.06600 |
| 9 | equal_weights | 5 | paired | -0.21225 | -0.05607 |
| 9 | exhaustive_selection | 5 | paired | -0.06430 | -0.05323 |
| 9 | forward_selection | 5 | paired | -0.06430 | -0.05323 |
| 9 | learned_weights | 5 | paired | -0.09937 | -0.03336 |
| 9 | stacking | 5 | paired | +0.00179 | +0.00284 |
| 9 | threshold | 5 | paired | -0.09262 | -0.02697 |
| 9 | top_k | 5 | paired | -0.06430 | -0.05323 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01364 | -0.00733 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05520 | -0.03430 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06183 | -0.02579 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13523 | -0.05607 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07979 | -0.02342 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23448 | -0.05701 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17338 | -0.04519 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05135 | -0.03833 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0587 | 0.0108 | – | – | – |
| 2 | – | – | 0.0023 | 0.0067 | – | – | – |
| 3 | – | – | 0.0577 | 0.0112 | – | – | – |
| 4 | – | – | 0.0022 | 0.0066 | – | – | – |
| 5 | – | – | 0.0565 | 0.0123 | – | – | – |
| 6 | – | – | 0.1001 | – | backward_elimination 0.0073, best_party 0.0061, cost_aware 0.0058, diversity_selection 0.0060, dynamic_selection 0.0248, equal_weights 0.0242, exhaustive_selection 0.0056, forward_selection 0.0062, learned_weights 0.0232, stacking 0.0235, threshold 0.0100, top_k 0.0055 | – | – |
| 7 | – | – | 0.0025 | 0.0073 | – | – | – |
| 8 | – | – | 0.1127 | – | backward_elimination 0.0041, best_party 0.0042, cost_aware 0.0039, diversity_selection 0.0038, dynamic_selection 0.0232, equal_weights 0.0220, exhaustive_selection 0.0043, forward_selection 0.0038, learned_weights 0.0232, stacking 0.0256, threshold 0.0149, top_k 0.0043 | – | – |
| 9 | – | – | 0.1086 | – | backward_elimination 0.0049, best_party 0.0049, cost_aware 0.0049, diversity_selection 0.0048, dynamic_selection 0.0229, equal_weights 0.0216, exhaustive_selection 0.0049, forward_selection 0.0045, learned_weights 0.0211, stacking 0.0214, threshold 0.0136, top_k 0.0049 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
