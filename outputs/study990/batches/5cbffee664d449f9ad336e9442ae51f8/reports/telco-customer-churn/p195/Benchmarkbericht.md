# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 1 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68144 | 0.77218 |
| 1 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68144 | 0.77218 |
| 1 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 1 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68476 | 0.79205 |
| 1 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 1 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 1 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68144 | 0.77218 |
| 1 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71707 | 0.79702 |
| 1 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70291 | 0.79773 |
| 1 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 1 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72265 | 0.79915 |
| 2 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68970 | 0.77005 |
| 3 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 4 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66360 | 0.74663 |
| 5 | telco-customer-churn | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 5 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70194 | 0.77999 |
| 5 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70194 | 0.77999 |
| 5 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 5 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68565 | 0.79134 |
| 5 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 5 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 5 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70194 | 0.77999 |
| 5 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71412 | 0.79276 |
| 5 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70901 | 0.79773 |
| 5 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 5 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71666 | 0.79418 |
| 6 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66991 | 0.75515 |
| 8 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68738 | 0.77431 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68738 | 0.77431 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65602 | 0.77857 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69071 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68738 | 0.77431 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68738 | 0.77431 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69004 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68198 | 0.78424 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67493 | 0.77999 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68738 | 0.77431 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.02069 | +0.02342 |
| 1 | best_party | 6 | paired | -0.02052 | -0.00355 |
| 1 | cost_aware | 6 | paired | -0.02052 | -0.00355 |
| 1 | diversity_selection | 6 | paired | +0.02069 | +0.02342 |
| 1 | dynamic_selection | 6 | paired | -0.01719 | +0.01632 |
| 1 | equal_weights | 6 | paired | +0.02069 | +0.02342 |
| 1 | exhaustive_selection | 6 | paired | +0.02069 | +0.02342 |
| 1 | forward_selection | 6 | paired | -0.02052 | -0.00355 |
| 1 | learned_weights | 6 | paired | +0.01511 | +0.02129 |
| 1 | stacking | 6 | paired | +0.00096 | +0.02200 |
| 1 | threshold | 6 | paired | +0.02069 | +0.02342 |
| 1 | top_k | 6 | paired | +0.02069 | +0.02342 |
| 2 | – | 6 | paired | -0.01226 | -0.00568 |
| 4 | – | 8 | paired | -0.04484 | -0.03194 |
| 5 | backward_elimination | 8 | paired | +0.00821 | +0.01561 |
| 5 | best_party | 8 | paired | -0.00650 | +0.00142 |
| 5 | cost_aware | 8 | paired | -0.00650 | +0.00142 |
| 5 | diversity_selection | 8 | paired | +0.00821 | +0.01561 |
| 5 | dynamic_selection | 8 | paired | -0.02279 | +0.01278 |
| 5 | equal_weights | 8 | paired | +0.00821 | +0.01561 |
| 5 | exhaustive_selection | 8 | paired | +0.00821 | +0.01561 |
| 5 | forward_selection | 8 | paired | -0.00650 | +0.00142 |
| 5 | learned_weights | 8 | paired | +0.00568 | +0.01419 |
| 5 | stacking | 8 | paired | +0.00057 | +0.01916 |
| 5 | threshold | 8 | paired | +0.00821 | +0.01561 |
| 5 | top_k | 8 | paired | +0.00821 | +0.01561 |
| 7 | – | 3 | paired | -0.02589 | -0.00923 |
| 9 | backward_elimination | 3 | paired | -0.00508 | +0.01703 |
| 9 | best_party | 3 | paired | -0.00841 | +0.00994 |
| 9 | cost_aware | 3 | paired | -0.00841 | +0.00994 |
| 9 | diversity_selection | 3 | paired | -0.00508 | +0.01703 |
| 9 | dynamic_selection | 3 | paired | -0.03977 | +0.01419 |
| 9 | equal_weights | 3 | paired | -0.00508 | +0.01703 |
| 9 | exhaustive_selection | 3 | paired | -0.00841 | +0.00994 |
| 9 | forward_selection | 3 | paired | -0.00841 | +0.00994 |
| 9 | learned_weights | 3 | paired | -0.00575 | +0.01632 |
| 9 | stacking | 3 | paired | -0.01381 | +0.01987 |
| 9 | threshold | 3 | paired | -0.02086 | +0.01561 |
| 9 | top_k | 3 | paired | -0.00841 | +0.00994 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00501 | +0.01727 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00268 | +0.01822 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00794 | +0.01869 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00683 | +0.01632 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00683 | +0.01632 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02766 | -0.01561 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01181 | +0.00260 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02659 | +0.01443 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01181 | +0.00260 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00794 | +0.01869 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00794 | +0.01869 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01181 | +0.00260 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00410 | +0.02035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1819 | – | backward_elimination 0.5000, best_party 0.0896, cost_aware 0.0715, diversity_selection 0.1893, dynamic_selection 0.2808, equal_weights 0.3210, exhaustive_selection 0.2170, forward_selection 0.0914, learned_weights 0.1774, stacking 0.2305, threshold 0.2089, top_k 0.2283 | 6471680 | – |
| 2 | – | – | 0.0181 | 0.0883 | – | 102400 | – |
| 3 | – | – | 0.1382 | 0.1086 | – | – | – |
| 4 | – | – | 0.0248 | 0.0651 | – | 24576 | – |
| 5 | – | – | 0.2476 | – | backward_elimination 0.2201, best_party 0.0695, cost_aware 0.0696, diversity_selection 0.1589, dynamic_selection 0.2375, equal_weights 0.1889, exhaustive_selection 0.1515, forward_selection 0.0547, learned_weights 0.1522, stacking 0.1745, threshold 0.1543, top_k 0.1652 | 5259264 | – |
| 6 | – | – | 0.1478 | 0.1317 | – | – | – |
| 7 | – | – | 0.0264 | 0.0675 | – | 135168 | – |
| 8 | – | – | 0.0948 | 0.0840 | – | – | – |
| 9 | – | – | 0.2932 | – | backward_elimination 0.2712, best_party 0.0856, cost_aware 0.1192, diversity_selection 0.2592, dynamic_selection 0.3180, equal_weights 0.1762, exhaustive_selection 0.0670, forward_selection 0.0657, learned_weights 0.2170, stacking 0.2420, threshold 0.1633, top_k 0.0810 | 6807552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
