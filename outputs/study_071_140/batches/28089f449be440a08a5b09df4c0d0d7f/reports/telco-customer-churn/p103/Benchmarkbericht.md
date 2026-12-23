# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 2 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62477 | 0.75940 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61946 | 0.77715 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64952 | 0.78070 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69272 | 0.78282 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69985 | 0.78353 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64952 | 0.78070 |
| 3 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68928 | 0.77360 |
| 4 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65577 | 0.76508 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67591 | 0.77857 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67591 | 0.77857 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65274 | 0.78850 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69931 | 0.79844 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72651 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 5 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69721 | 0.80483 |
| 6 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64649 | 0.77005 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69522 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58877 | 0.76295 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64271 | 0.77644 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72150 | 0.79915 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69522 | 0.79347 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71080 | 0.78992 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09742 | -0.04045 |
| 3 | backward_elimination | 1 | paired | -0.03292 | -0.02626 |
| 3 | best_party | 1 | paired | -0.03292 | -0.02626 |
| 3 | cost_aware | 1 | paired | -0.03292 | -0.02626 |
| 3 | diversity_selection | 1 | paired | -0.03292 | -0.02626 |
| 3 | dynamic_selection | 1 | paired | -0.10273 | -0.02271 |
| 3 | equal_weights | 1 | paired | -0.07267 | -0.01916 |
| 3 | exhaustive_selection | 1 | paired | -0.03292 | -0.02626 |
| 3 | forward_selection | 1 | paired | -0.03292 | -0.02626 |
| 3 | learned_weights | 1 | paired | -0.02948 | -0.01703 |
| 3 | stacking | 1 | paired | -0.02235 | -0.01632 |
| 3 | threshold | 1 | paired | -0.07267 | -0.01916 |
| 3 | top_k | 1 | paired | -0.03292 | -0.02626 |
| 4 | – | 7 | paired | -0.08341 | -0.04258 |
| 5 | backward_elimination | 6 | paired | -0.04450 | -0.00852 |
| 5 | best_party | 6 | paired | -0.06581 | -0.03478 |
| 5 | cost_aware | 6 | paired | -0.06581 | -0.03478 |
| 5 | diversity_selection | 6 | paired | -0.04450 | -0.00852 |
| 5 | dynamic_selection | 6 | paired | -0.08898 | -0.02484 |
| 5 | equal_weights | 6 | paired | -0.04450 | -0.00852 |
| 5 | exhaustive_selection | 6 | paired | -0.04450 | -0.00852 |
| 5 | forward_selection | 6 | paired | -0.04450 | -0.00852 |
| 5 | learned_weights | 6 | paired | -0.04240 | -0.01490 |
| 5 | stacking | 6 | paired | -0.01521 | -0.00852 |
| 5 | threshold | 6 | paired | -0.04450 | -0.00852 |
| 5 | top_k | 6 | paired | -0.04450 | -0.00852 |
| 8 | – | 6 | paired | -0.09522 | -0.04329 |
| 9 | backward_elimination | 7 | paired | -0.02838 | -0.01774 |
| 9 | best_party | 7 | paired | -0.02838 | -0.01774 |
| 9 | cost_aware | 7 | paired | -0.02838 | -0.01774 |
| 9 | diversity_selection | 7 | paired | -0.04396 | -0.01419 |
| 9 | dynamic_selection | 7 | paired | -0.15041 | -0.04471 |
| 9 | equal_weights | 7 | paired | -0.09647 | -0.03123 |
| 9 | exhaustive_selection | 7 | paired | -0.02838 | -0.01774 |
| 9 | forward_selection | 7 | paired | -0.02838 | -0.01774 |
| 9 | learned_weights | 7 | paired | -0.02522 | -0.01136 |
| 9 | stacking | 7 | paired | -0.01768 | -0.00852 |
| 9 | threshold | 7 | paired | -0.04396 | -0.01419 |
| 9 | top_k | 7 | paired | -0.02838 | -0.01774 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04046 | -0.01632 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03527 | -0.01751 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04237 | -0.02626 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07121 | -0.01964 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04237 | -0.02626 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03527 | -0.01751 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03236 | -0.01443 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11404 | -0.03075 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03527 | -0.01751 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01841 | -0.01112 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03527 | -0.01751 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05371 | -0.01396 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09202 | -0.04211 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0629 | 0.0123 | – | – | – |
| 2 | – | – | 0.0032 | 0.0092 | – | – | – |
| 3 | – | – | 0.1463 | – | backward_elimination 0.0069, best_party 0.0061, cost_aware 0.0060, diversity_selection 0.0055, dynamic_selection 0.0164, equal_weights 0.0159, exhaustive_selection 0.0057, forward_selection 0.0055, learned_weights 0.0155, stacking 0.0157, threshold 0.0157, top_k 0.0057 | – | – |
| 4 | – | – | 0.0024 | 0.0068 | – | – | – |
| 5 | – | – | 0.0758 | – | backward_elimination 0.0193, best_party 0.0063, cost_aware 0.0068, diversity_selection 0.0185, dynamic_selection 0.0187, equal_weights 0.0174, exhaustive_selection 0.0191, forward_selection 0.0196, learned_weights 0.0193, stacking 0.0187, threshold 0.0179, top_k 0.0180 | – | – |
| 6 | – | – | 0.0693 | 0.0135 | – | – | – |
| 7 | – | – | 0.0609 | 0.0122 | – | – | – |
| 8 | – | – | 0.0027 | 0.0085 | – | – | – |
| 9 | – | – | 0.0697 | – | backward_elimination 0.0053, best_party 0.0053, cost_aware 0.0050, diversity_selection 0.0100, dynamic_selection 0.0162, equal_weights 0.0185, exhaustive_selection 0.0053, forward_selection 0.0057, learned_weights 0.0161, stacking 0.0220, threshold 0.0152, top_k 0.0054 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
