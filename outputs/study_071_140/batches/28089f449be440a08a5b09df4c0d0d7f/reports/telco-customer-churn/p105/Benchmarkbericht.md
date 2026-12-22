# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67713 | 0.77431 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73100 | 0.81050 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70214 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70214 | 0.79063 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73100 | 0.81050 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71271 | 0.80696 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73100 | 0.81050 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73100 | 0.81050 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73588 | 0.81476 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74712 | 0.81973 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72993 | 0.81121 |
| 3 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73100 | 0.81050 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70815 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70815 | 0.79418 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70291 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71612 | 0.79915 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71204 | 0.79560 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71356 | 0.79844 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71543 | 0.79844 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71612 | 0.79915 |
| 4 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71612 | 0.79915 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 7 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71411 | 0.79773 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73268 | 0.80483 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70222 | 0.79418 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72033 | 0.79915 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73315 | 0.80696 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72978 | 0.80412 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72033 | 0.79915 |
| 8 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73019 | 0.80341 |
| 9 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70815 | 0.79418 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.06205 | -0.03336 |
| 3 | backward_elimination | 5 | paired | -0.01071 | -0.00284 |
| 3 | best_party | 5 | paired | -0.03958 | -0.02271 |
| 3 | cost_aware | 5 | paired | -0.03958 | -0.02271 |
| 3 | diversity_selection | 5 | paired | -0.01071 | -0.00284 |
| 3 | dynamic_selection | 5 | paired | -0.02900 | -0.00639 |
| 3 | equal_weights | 5 | paired | -0.01179 | -0.00213 |
| 3 | exhaustive_selection | 5 | paired | -0.01071 | -0.00284 |
| 3 | forward_selection | 5 | paired | -0.01071 | -0.00284 |
| 3 | learned_weights | 5 | paired | -0.00583 | +0.00142 |
| 3 | stacking | 5 | paired | +0.00541 | +0.00639 |
| 3 | threshold | 5 | paired | -0.01179 | -0.00213 |
| 3 | top_k | 5 | paired | -0.01071 | -0.00284 |
| 4 | backward_elimination | 2 | paired | -0.01015 | -0.00426 |
| 4 | best_party | 2 | paired | -0.01404 | -0.00568 |
| 4 | cost_aware | 2 | paired | -0.01404 | -0.00568 |
| 4 | diversity_selection | 2 | paired | -0.01015 | -0.00426 |
| 4 | dynamic_selection | 2 | paired | -0.01928 | -0.00426 |
| 4 | equal_weights | 2 | paired | -0.00607 | -0.00071 |
| 4 | exhaustive_selection | 2 | paired | -0.01015 | -0.00426 |
| 4 | forward_selection | 2 | paired | -0.01015 | -0.00426 |
| 4 | learned_weights | 2 | paired | -0.00863 | -0.00142 |
| 4 | stacking | 2 | paired | -0.00676 | -0.00142 |
| 4 | threshold | 2 | paired | -0.00607 | -0.00071 |
| 4 | top_k | 2 | paired | -0.00607 | -0.00071 |
| 7 | – | 2 | paired | -0.00808 | -0.00213 |
| 8 | backward_elimination | 6 | paired | -0.00899 | -0.00426 |
| 8 | best_party | 6 | paired | -0.00899 | -0.00426 |
| 8 | cost_aware | 6 | paired | -0.00899 | -0.00426 |
| 8 | diversity_selection | 6 | paired | -0.00650 | -0.00284 |
| 8 | dynamic_selection | 6 | paired | -0.03696 | -0.01348 |
| 8 | equal_weights | 6 | paired | -0.01885 | -0.00852 |
| 8 | exhaustive_selection | 6 | paired | -0.00899 | -0.00426 |
| 8 | forward_selection | 6 | paired | -0.00899 | -0.00426 |
| 8 | learned_weights | 6 | paired | -0.00603 | -0.00071 |
| 8 | stacking | 6 | paired | -0.00940 | -0.00355 |
| 8 | threshold | 6 | paired | -0.01885 | -0.00852 |
| 8 | top_k | 6 | paired | -0.00899 | -0.00426 |
| 9 | – | 5 | paired | -0.03357 | -0.01916 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00379 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00859 | -0.00260 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00379 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00358 | +0.00047 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02087 | -0.01088 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01224 | -0.00379 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02087 | -0.01088 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02841 | -0.00804 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01224 | -0.00379 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00912 | -0.00331 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00995 | -0.00379 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00683 | -0.00024 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03456 | -0.01822 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0028 | 0.0107 | – | – | – |
| 2 | – | – | 0.0578 | 0.0108 | – | – | – |
| 3 | – | – | 0.0762 | – | backward_elimination 0.0155, best_party 0.0078, cost_aware 0.0079, diversity_selection 0.0146, dynamic_selection 0.0214, equal_weights 0.0222, exhaustive_selection 0.0140, forward_selection 0.0139, learned_weights 0.0211, stacking 0.0220, threshold 0.0218, top_k 0.0144 | – | – |
| 4 | – | – | 0.0689 | – | backward_elimination 0.0145, best_party 0.0078, cost_aware 0.0073, diversity_selection 0.0137, dynamic_selection 0.0225, equal_weights 0.0222, exhaustive_selection 0.0146, forward_selection 0.0146, learned_weights 0.0217, stacking 0.0215, threshold 0.0210, top_k 0.0209 | – | – |
| 5 | – | – | 0.0592 | 0.0129 | – | – | – |
| 6 | – | – | 0.0614 | 0.0127 | – | – | – |
| 7 | – | – | 0.0030 | 0.0099 | – | – | – |
| 8 | – | – | 0.0703 | – | backward_elimination 0.0080, best_party 0.0081, cost_aware 0.0081, diversity_selection 0.0305, dynamic_selection 0.0241, equal_weights 0.0241, exhaustive_selection 0.0092, forward_selection 0.0088, learned_weights 0.0240, stacking 0.0254, threshold 0.0225, top_k 0.0082 | – | – |
| 9 | – | – | 0.0031 | 0.0105 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
