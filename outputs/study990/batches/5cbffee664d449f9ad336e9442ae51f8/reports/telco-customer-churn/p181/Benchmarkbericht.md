# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 3 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 4 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68487 | 0.79134 |
| 4 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70835 | 0.79773 |
| 4 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 4 | telco-customer-churn | knn | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71280 | 0.78779 |
| 4 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70835 | 0.79773 |
| 4 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70835 | 0.79773 |
| 4 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69498 | 0.77005 |
| 5 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70573 | 0.77857 |
| 6 | telco-customer-churn | knn | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67503 | 0.77360 |
| 6 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65200 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67503 | 0.77360 |
| 6 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 6 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68852 | 0.77076 |
| 6 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67732 | 0.77928 |
| 6 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67503 | 0.77360 |
| 6 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65049 | 0.78070 |
| 8 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67936 | 0.78637 |
| 8 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 8 | telco-customer-churn | knn | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69675 | 0.78637 |
| 8 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67790 | 0.78566 |
| 8 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67936 | 0.78637 |
| 8 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68342 | 0.76863 |
| 9 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69045 | 0.77218 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.01854 | -0.00710 |
| 4 | backward_elimination | 7 | paired | -0.01346 | -0.00852 |
| 4 | best_party | 7 | paired | -0.01346 | -0.00852 |
| 4 | cost_aware | 7 | paired | -0.01346 | -0.00852 |
| 4 | diversity_selection | 7 | paired | -0.01346 | -0.00852 |
| 4 | dynamic_selection | 7 | paired | -0.02358 | +0.01278 |
| 4 | equal_weights | 7 | paired | -0.00009 | +0.01916 |
| 4 | exhaustive_selection | 7 | paired | -0.01346 | -0.00852 |
| 4 | forward_selection | 7 | paired | -0.01346 | -0.00852 |
| 4 | learned_weights | 7 | paired | +0.00435 | +0.00923 |
| 4 | stacking | 7 | paired | -0.00009 | +0.01916 |
| 4 | threshold | 7 | paired | -0.00009 | +0.01916 |
| 4 | top_k | 7 | paired | -0.01346 | -0.00852 |
| 5 | – | 7 | paired | -0.00272 | +0.00000 |
| 6 | backward_elimination | 1 | paired | -0.00534 | +0.00781 |
| 6 | best_party | 1 | paired | -0.00534 | +0.00781 |
| 6 | cost_aware | 1 | paired | -0.00534 | +0.00781 |
| 6 | diversity_selection | 1 | paired | -0.02076 | +0.00923 |
| 6 | dynamic_selection | 1 | paired | -0.04379 | +0.00781 |
| 6 | equal_weights | 1 | paired | -0.02076 | +0.00923 |
| 6 | exhaustive_selection | 1 | paired | -0.00534 | +0.00781 |
| 6 | forward_selection | 1 | paired | -0.00534 | +0.00781 |
| 6 | learned_weights | 1 | paired | -0.00727 | +0.00639 |
| 6 | stacking | 1 | paired | -0.01847 | +0.01490 |
| 6 | threshold | 1 | paired | -0.02076 | +0.00923 |
| 6 | top_k | 1 | paired | -0.00534 | +0.00781 |
| 8 | backward_elimination | 3 | paired | -0.01854 | -0.00710 |
| 8 | best_party | 3 | paired | -0.01854 | -0.00710 |
| 8 | cost_aware | 3 | paired | -0.01854 | -0.00710 |
| 8 | diversity_selection | 3 | paired | -0.01854 | -0.00710 |
| 8 | dynamic_selection | 3 | paired | -0.05147 | +0.00497 |
| 8 | equal_weights | 3 | paired | -0.02260 | +0.01065 |
| 8 | exhaustive_selection | 3 | paired | -0.01854 | -0.00710 |
| 8 | forward_selection | 3 | paired | -0.01854 | -0.00710 |
| 8 | learned_weights | 3 | paired | -0.00521 | +0.01065 |
| 8 | stacking | 3 | paired | -0.02406 | +0.00994 |
| 8 | threshold | 3 | paired | -0.02260 | +0.01065 |
| 8 | top_k | 3 | paired | -0.01854 | -0.00710 |
| 9 | – | 1 | paired | -0.00534 | +0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01448 | +0.01301 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00887 | +0.00024 |
| knn | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01421 | +0.01467 |
| knn | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00271 | +0.00875 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01759 | -0.00213 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03961 | +0.00852 |
| knn | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01245 | -0.00260 |
| knn | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01448 | +0.01301 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0888 | 0.0845 | – | – | – |
| 2 | – | – | 0.0177 | 0.0499 | – | 45056 | – |
| 3 | – | – | 0.1027 | 0.0697 | – | – | – |
| 4 | – | – | 0.1226 | – | backward_elimination 0.2869, best_party 0.0538, cost_aware 0.0498, diversity_selection 0.0478, dynamic_selection 0.1032, equal_weights 0.1231, exhaustive_selection 0.0510, forward_selection 0.0563, learned_weights 0.1146, stacking 0.1082, threshold 0.0986, top_k 0.0499 | 6402048 | – |
| 5 | – | – | 0.0210 | 0.0617 | – | 16384 | – |
| 6 | – | – | 0.1210 | – | backward_elimination 0.0532, best_party 0.0526, cost_aware 0.0511, diversity_selection 0.1009, dynamic_selection 0.1013, equal_weights 0.1014, exhaustive_selection 0.1061, forward_selection 0.0618, learned_weights 0.1207, stacking 0.1168, threshold 0.1208, top_k 0.0645 | 6598656 | – |
| 7 | – | – | 0.1140 | 0.0730 | – | – | – |
| 8 | – | – | 0.1192 | – | backward_elimination 0.0494, best_party 0.0519, cost_aware 0.0613, diversity_selection 0.0500, dynamic_selection 0.0953, equal_weights 0.0978, exhaustive_selection 0.0489, forward_selection 0.0471, learned_weights 0.0935, stacking 0.0944, threshold 0.0969, top_k 0.0479 | 6565888 | – |
| 9 | – | – | 0.0175 | 0.0569 | – | 225280 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
