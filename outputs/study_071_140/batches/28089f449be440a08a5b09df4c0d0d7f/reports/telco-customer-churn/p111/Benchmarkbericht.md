# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62262 | 0.76650 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61647 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66767 | 0.79205 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68003 | 0.78708 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70662 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68744 | 0.78921 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67897 | 0.77786 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61889 | 0.77786 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68407 | 0.79986 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71125 | 0.80341 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73660 | 0.81263 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68100 | 0.79063 |
| 4 | telco-customer-churn | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 5 | telco-customer-churn | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61936 | 0.74734 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48047 | 0.73385 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71079 | 0.79560 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53579 | 0.75444 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60184 | 0.76792 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71175 | 0.79986 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73288 | 0.80128 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69171 | 0.79134 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71085 | 0.79631 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09957 | -0.03336 |
| 3 | backward_elimination | 1 | paired | -0.04322 | -0.02200 |
| 3 | best_party | 1 | paired | -0.04322 | -0.02200 |
| 3 | cost_aware | 1 | paired | -0.04322 | -0.02200 |
| 3 | diversity_selection | 1 | paired | -0.04322 | -0.02200 |
| 3 | dynamic_selection | 1 | paired | -0.10572 | -0.02200 |
| 3 | equal_weights | 1 | paired | -0.05452 | -0.00781 |
| 3 | exhaustive_selection | 1 | paired | -0.04322 | -0.02200 |
| 3 | forward_selection | 1 | paired | -0.04322 | -0.02200 |
| 3 | learned_weights | 1 | paired | -0.04216 | -0.01278 |
| 3 | stacking | 1 | paired | -0.01557 | -0.00923 |
| 3 | threshold | 1 | paired | -0.03475 | -0.01065 |
| 3 | top_k | 1 | paired | -0.04322 | -0.02200 |
| 4 | backward_elimination | 6 | paired | -0.03155 | -0.01774 |
| 4 | best_party | 6 | paired | -0.03155 | -0.01774 |
| 4 | cost_aware | 6 | paired | -0.03155 | -0.01774 |
| 4 | diversity_selection | 6 | paired | -0.03155 | -0.01774 |
| 4 | dynamic_selection | 6 | paired | -0.12283 | -0.03549 |
| 4 | equal_weights | 6 | paired | -0.05765 | -0.01348 |
| 4 | exhaustive_selection | 6 | paired | -0.03155 | -0.01774 |
| 4 | forward_selection | 6 | paired | -0.03155 | -0.01774 |
| 4 | learned_weights | 6 | paired | -0.03046 | -0.00994 |
| 4 | stacking | 6 | paired | -0.00511 | -0.00071 |
| 4 | threshold | 6 | paired | -0.06071 | -0.02271 |
| 4 | top_k | 6 | paired | -0.03155 | -0.01774 |
| 5 | – | 6 | paired | -0.12235 | -0.06600 |
| 8 | – | 7 | paired | -0.25871 | -0.07381 |
| 9 | backward_elimination | 7 | paired | -0.02833 | -0.01136 |
| 9 | best_party | 7 | paired | -0.02833 | -0.01136 |
| 9 | cost_aware | 7 | paired | -0.02833 | -0.01136 |
| 9 | diversity_selection | 7 | paired | -0.02839 | -0.01207 |
| 9 | dynamic_selection | 7 | paired | -0.20339 | -0.05323 |
| 9 | equal_weights | 7 | paired | -0.13734 | -0.03974 |
| 9 | exhaustive_selection | 7 | paired | -0.02833 | -0.01136 |
| 9 | forward_selection | 7 | paired | -0.02833 | -0.01136 |
| 9 | learned_weights | 7 | paired | -0.02743 | -0.00781 |
| 9 | stacking | 7 | paired | -0.00631 | -0.00639 |
| 9 | threshold | 7 | paired | -0.04747 | -0.01632 |
| 9 | top_k | 7 | paired | -0.02833 | -0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03439 | -0.01727 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14398 | -0.03691 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16021 | -0.05772 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03335 | -0.01017 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08317 | -0.02035 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00900 | -0.00544 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04764 | -0.01656 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03437 | -0.01703 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0583 | 0.0113 | – | – | – |
| 2 | – | – | 0.0022 | 0.0060 | – | – | – |
| 3 | – | – | 0.1080 | – | backward_elimination 0.0063, best_party 0.0056, cost_aware 0.0048, diversity_selection 0.0052, dynamic_selection 0.0235, equal_weights 0.0231, exhaustive_selection 0.0051, forward_selection 0.0055, learned_weights 0.0248, stacking 0.0242, threshold 0.0105, top_k 0.0051 | – | – |
| 4 | – | – | 0.1125 | – | backward_elimination 0.0066, best_party 0.0061, cost_aware 0.0056, diversity_selection 0.0063, dynamic_selection 0.0256, equal_weights 0.0261, exhaustive_selection 0.0064, forward_selection 0.0058, learned_weights 0.0260, stacking 0.0256, threshold 0.0209, top_k 0.0059 | – | – |
| 5 | – | – | 0.0024 | 0.0068 | – | – | – |
| 6 | – | – | 0.0569 | 0.0114 | – | – | – |
| 7 | – | – | 0.0552 | 0.0116 | – | – | – |
| 8 | – | – | 0.0025 | 0.0074 | – | – | – |
| 9 | – | – | 0.1093 | – | backward_elimination 0.0051, best_party 0.0048, cost_aware 0.0048, diversity_selection 0.0094, dynamic_selection 0.0242, equal_weights 0.0256, exhaustive_selection 0.0049, forward_selection 0.0051, learned_weights 0.0265, stacking 0.0260, threshold 0.0153, top_k 0.0049 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
