# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 3 | telco-customer-churn | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 4 | telco-customer-churn | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68374 | 0.78141 |
| 7 | telco-customer-churn | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68870 | 0.77999 |
| 7 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 7 | telco-customer-churn | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70044 | 0.77715 |
| 7 | telco-customer-churn | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64023 | 0.77147 |
| 7 | telco-customer-churn | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68870 | 0.77999 |
| 7 | telco-customer-churn | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70713 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70304 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69537 | 0.78353 |
| 8 | telco-customer-churn | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70304 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 8 | telco-customer-churn | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71830 | 0.78566 |
| 8 | telco-customer-churn | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66329 | 0.78070 |
| 8 | telco-customer-churn | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70304 | 0.78495 |
| 8 | telco-customer-churn | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.71798 | 0.78424 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66682 | 0.77289 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68409 | 0.77360 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70206 | 0.77644 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65097 | 0.77005 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68409 | 0.77360 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69432 | 0.76934 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | +0.00953 | +0.00568 |
| 4 | – | 1 | paired | -0.00147 | +0.00497 |
| 6 | – | 2 | paired | +0.00518 | +0.00852 |
| 7 | backward_elimination | 2 | paired | +0.00518 | +0.00852 |
| 7 | best_party | 2 | paired | +0.00518 | +0.00852 |
| 7 | cost_aware | 2 | paired | +0.00518 | +0.00852 |
| 7 | diversity_selection | 2 | paired | +0.00518 | +0.00852 |
| 7 | dynamic_selection | 2 | paired | -0.01822 | +0.00568 |
| 7 | equal_weights | 2 | paired | -0.01326 | +0.00426 |
| 7 | exhaustive_selection | 2 | paired | +0.00518 | +0.00852 |
| 7 | forward_selection | 2 | paired | +0.00518 | +0.00852 |
| 7 | learned_weights | 2 | paired | -0.00152 | +0.00142 |
| 7 | stacking | 2 | paired | -0.06172 | -0.00426 |
| 7 | threshold | 2 | paired | -0.01326 | +0.00426 |
| 7 | top_k | 2 | paired | +0.00518 | +0.00852 |
| 8 | backward_elimination | 5 | paired | +0.00953 | +0.00568 |
| 8 | best_party | 5 | paired | +0.00953 | +0.00568 |
| 8 | cost_aware | 5 | paired | +0.00953 | +0.00568 |
| 8 | diversity_selection | 5 | paired | -0.00540 | +0.00639 |
| 8 | dynamic_selection | 5 | paired | -0.01307 | +0.00497 |
| 8 | equal_weights | 5 | paired | -0.00540 | +0.00639 |
| 8 | exhaustive_selection | 5 | paired | +0.00953 | +0.00568 |
| 8 | forward_selection | 5 | paired | +0.00953 | +0.00568 |
| 8 | learned_weights | 5 | paired | +0.00986 | +0.00710 |
| 8 | stacking | 5 | paired | -0.04515 | +0.00213 |
| 8 | threshold | 5 | paired | -0.00540 | +0.00639 |
| 8 | top_k | 5 | paired | +0.00953 | +0.00568 |
| 9 | backward_elimination | 1 | paired | -0.00147 | +0.00497 |
| 9 | best_party | 1 | paired | -0.00147 | +0.00497 |
| 9 | cost_aware | 1 | paired | -0.00147 | +0.00497 |
| 9 | diversity_selection | 1 | paired | -0.00147 | +0.00497 |
| 9 | dynamic_selection | 1 | paired | -0.02897 | +0.00852 |
| 9 | equal_weights | 1 | paired | -0.01170 | +0.00923 |
| 9 | exhaustive_selection | 1 | paired | -0.00147 | +0.00497 |
| 9 | forward_selection | 1 | paired | -0.00147 | +0.00497 |
| 9 | learned_weights | 1 | paired | +0.00627 | +0.01207 |
| 9 | stacking | 1 | paired | -0.04482 | +0.00568 |
| 9 | threshold | 1 | paired | -0.01170 | +0.00923 |
| 9 | top_k | 1 | paired | -0.00147 | +0.00497 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01012 | +0.00662 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02009 | +0.00639 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00056 | +0.00662 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01012 | +0.00662 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05057 | +0.00118 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00441 | +0.00639 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00487 | +0.00686 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1072 | 0.0859 | – | – | – |
| 2 | – | – | 0.1061 | 0.0813 | – | – | – |
| 3 | – | – | 0.0297 | 0.0793 | – | 98304 | – |
| 4 | – | – | 0.0321 | 0.0873 | – | 102400 | – |
| 5 | – | – | 0.1997 | 0.1565 | – | – | – |
| 6 | – | – | 0.0212 | 0.0689 | – | 61440 | – |
| 7 | – | – | 0.1102 | – | backward_elimination 0.1029, best_party 0.0431, cost_aware 0.0423, diversity_selection 0.0432, dynamic_selection 0.0828, equal_weights 0.0980, exhaustive_selection 0.0417, forward_selection 0.0415, learned_weights 0.0846, stacking 0.0842, threshold 0.0837, top_k 0.0430 | 5885952 | – |
| 8 | – | – | 0.1446 | – | backward_elimination 0.0459, best_party 0.0448, cost_aware 0.0423, diversity_selection 0.0854, dynamic_selection 0.0863, equal_weights 0.0816, exhaustive_selection 0.0436, forward_selection 0.0419, learned_weights 0.0851, stacking 0.0840, threshold 0.0844, top_k 0.0417 | 4988928 | – |
| 9 | – | – | 0.1115 | – | backward_elimination 0.0529, best_party 0.0448, cost_aware 0.0467, diversity_selection 0.0433, dynamic_selection 0.0830, equal_weights 0.0827, exhaustive_selection 0.0424, forward_selection 0.0448, learned_weights 0.0849, stacking 0.0858, threshold 0.0936, top_k 0.0551 | 6508544 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
