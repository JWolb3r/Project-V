# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74262 | 0.80908 |
| 2 | telco-customer-churn | linear_svm | 42 | central | identity / 1 | 0.72219 | 0.79986 |
| 3 | telco-customer-churn | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 4 | telco-customer-churn | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 5 | telco-customer-churn | linear_svm | 123 | central | identity / 1 | 0.74171 | 0.81334 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70736 | 0.79205 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69449 | 0.79347 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70736 | 0.79205 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71016 | 0.79560 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70736 | 0.79205 |
| 6 | telco-customer-churn | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 7 | telco-customer-churn | linear_svm | 456 | central | identity / 1 | 0.73918 | 0.80767 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.72981 | 0.81050 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73574 | 0.81121 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73314 | 0.81263 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73574 | 0.81121 |
| 8 | telco-customer-churn | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74405 | 0.81618 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74262 | 0.80908 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74262 | 0.80908 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73549 | 0.80767 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.74262 | 0.80908 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73189 | 0.80625 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |
| 9 | telco-customer-churn | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.73937 | 0.80837 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00344 | +0.00142 |
| 3 | – | 5 | paired | +0.00233 | +0.00284 |
| 4 | – | 2 | paired | -0.00823 | -0.00355 |
| 6 | backward_elimination | 2 | paired | -0.00823 | -0.00355 |
| 6 | best_party | 2 | paired | -0.00823 | -0.00355 |
| 6 | cost_aware | 2 | paired | -0.00823 | -0.00355 |
| 6 | diversity_selection | 2 | paired | -0.01483 | -0.00781 |
| 6 | dynamic_selection | 2 | paired | -0.02770 | -0.00639 |
| 6 | equal_weights | 2 | paired | -0.01483 | -0.00781 |
| 6 | exhaustive_selection | 2 | paired | -0.00823 | -0.00355 |
| 6 | forward_selection | 2 | paired | -0.00823 | -0.00355 |
| 6 | learned_weights | 2 | paired | -0.00823 | -0.00355 |
| 6 | stacking | 2 | paired | -0.01203 | -0.00426 |
| 6 | threshold | 2 | paired | -0.01483 | -0.00781 |
| 6 | top_k | 2 | paired | -0.00823 | -0.00355 |
| 8 | backward_elimination | 5 | paired | +0.00233 | +0.00284 |
| 8 | best_party | 5 | paired | +0.00233 | +0.00284 |
| 8 | cost_aware | 5 | paired | +0.00233 | +0.00284 |
| 8 | diversity_selection | 5 | paired | +0.00233 | +0.00284 |
| 8 | dynamic_selection | 5 | paired | -0.01190 | -0.00284 |
| 8 | equal_weights | 5 | paired | -0.00598 | -0.00213 |
| 8 | exhaustive_selection | 5 | paired | +0.00233 | +0.00284 |
| 8 | forward_selection | 5 | paired | +0.00233 | +0.00284 |
| 8 | learned_weights | 5 | paired | +0.00233 | +0.00284 |
| 8 | stacking | 5 | paired | -0.00857 | -0.00071 |
| 8 | threshold | 5 | paired | -0.00598 | -0.00213 |
| 8 | top_k | 5 | paired | +0.00233 | +0.00284 |
| 9 | backward_elimination | 7 | paired | +0.00019 | +0.00071 |
| 9 | best_party | 7 | paired | +0.00344 | +0.00142 |
| 9 | cost_aware | 7 | paired | +0.00344 | +0.00142 |
| 9 | diversity_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | dynamic_selection | 7 | paired | -0.00369 | +0.00000 |
| 9 | equal_weights | 7 | paired | +0.00019 | +0.00071 |
| 9 | exhaustive_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | forward_selection | 7 | paired | +0.00019 | +0.00071 |
| 9 | learned_weights | 7 | paired | +0.00344 | +0.00142 |
| 9 | stacking | 7 | paired | -0.00729 | -0.00142 |
| 9 | threshold | 7 | paired | +0.00019 | +0.00071 |
| 9 | top_k | 7 | paired | +0.00019 | +0.00071 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00190 | -0.00000 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00308 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00082 | +0.00024 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00410 | -0.00142 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00082 | +0.00024 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00082 | +0.00024 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00190 | -0.00000 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00687 | -0.00308 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00190 | -0.00000 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00082 | +0.00024 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00930 | -0.00213 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01443 | -0.00308 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00190 | -0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0033 | 0.0132 | – | – | – |
| 2 | – | – | 0.0562 | 0.0114 | – | – | – |
| 3 | – | – | 0.0034 | 0.0119 | – | – | – |
| 4 | – | – | 0.0035 | 0.0129 | – | – | – |
| 5 | – | – | 0.0659 | 0.0155 | – | – | – |
| 6 | – | – | 0.0550 | – | backward_elimination 0.0113, best_party 0.0102, cost_aware 0.0102, diversity_selection 0.0192, dynamic_selection 0.0195, equal_weights 0.0195, exhaustive_selection 0.0100, forward_selection 0.0097, learned_weights 0.0180, stacking 0.0180, threshold 0.0182, top_k 0.0093 | – | – |
| 7 | – | – | 0.0635 | 0.0127 | – | – | – |
| 8 | – | – | 0.0583 | – | backward_elimination 0.0095, best_party 0.0092, cost_aware 0.0096, diversity_selection 0.0091, dynamic_selection 0.0188, equal_weights 0.0190, exhaustive_selection 0.0089, forward_selection 0.0089, learned_weights 0.0186, stacking 0.0186, threshold 0.0180, top_k 0.0088 | – | – |
| 9 | – | – | 0.0582 | – | backward_elimination 0.0187, best_party 0.0092, cost_aware 0.0092, diversity_selection 0.0192, dynamic_selection 0.0179, equal_weights 0.0187, exhaustive_selection 0.0185, forward_selection 0.0178, learned_weights 0.0199, stacking 0.0204, threshold 0.0203, top_k 0.0214 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
