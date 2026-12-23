# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71333 | 0.73953 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70940 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70940 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71333 | 0.73953 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72846 | 0.75727 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70612 | 0.72818 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71333 | 0.73953 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71333 | 0.73953 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71010 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74347 | 0.79773 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70612 | 0.72818 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70940 | 0.74024 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70053 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70146 | 0.73314 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70146 | 0.73314 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70053 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71274 | 0.74805 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70211 | 0.72960 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70053 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70053 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69701 | 0.73101 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71512 | 0.78070 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70211 | 0.72960 |
| 4 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70053 | 0.73456 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67575 | 0.69553 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70146 | 0.73314 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71207 | 0.74521 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72084 | 0.75586 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70111 | 0.72818 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72019 | 0.75515 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72490 | 0.78992 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70111 | 0.72818 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72574 | 0.76295 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.02461 | +0.03194 |
| 1 | best_party | 7 | paired | +0.02069 | +0.03265 |
| 1 | cost_aware | 7 | paired | +0.02069 | +0.03265 |
| 1 | diversity_selection | 7 | paired | +0.02461 | +0.03194 |
| 1 | dynamic_selection | 7 | paired | +0.03974 | +0.04968 |
| 1 | equal_weights | 7 | paired | +0.01741 | +0.02058 |
| 1 | exhaustive_selection | 7 | paired | +0.02461 | +0.03194 |
| 1 | forward_selection | 7 | paired | +0.02461 | +0.03194 |
| 1 | learned_weights | 7 | paired | +0.02138 | +0.03052 |
| 1 | stacking | 7 | paired | +0.05476 | +0.09013 |
| 1 | threshold | 7 | paired | +0.01741 | +0.02058 |
| 1 | top_k | 7 | paired | +0.02069 | +0.03265 |
| 3 | – | 2 | paired | +0.03678 | +0.05323 |
| 4 | backward_elimination | 6 | paired | +0.01065 | +0.02129 |
| 4 | best_party | 6 | paired | +0.01159 | +0.01987 |
| 4 | cost_aware | 6 | paired | +0.01159 | +0.01987 |
| 4 | diversity_selection | 6 | paired | +0.01065 | +0.02129 |
| 4 | dynamic_selection | 6 | paired | +0.02286 | +0.03478 |
| 4 | equal_weights | 6 | paired | +0.01223 | +0.01632 |
| 4 | exhaustive_selection | 6 | paired | +0.01065 | +0.02129 |
| 4 | forward_selection | 6 | paired | +0.01065 | +0.02129 |
| 4 | learned_weights | 6 | paired | +0.00714 | +0.01774 |
| 4 | stacking | 6 | paired | +0.02525 | +0.06742 |
| 4 | threshold | 6 | paired | +0.01223 | +0.01632 |
| 4 | top_k | 6 | paired | +0.01065 | +0.02129 |
| 5 | – | 7 | paired | -0.01297 | -0.01207 |
| 8 | – | 6 | paired | +0.01159 | +0.01987 |
| 9 | backward_elimination | 2 | paired | +0.03678 | +0.05323 |
| 9 | best_party | 2 | paired | +0.03678 | +0.05323 |
| 9 | cost_aware | 2 | paired | +0.03678 | +0.05323 |
| 9 | diversity_selection | 2 | paired | +0.02311 | +0.03549 |
| 9 | dynamic_selection | 2 | paired | +0.03188 | +0.04613 |
| 9 | equal_weights | 2 | paired | +0.01215 | +0.01845 |
| 9 | exhaustive_selection | 2 | paired | +0.03678 | +0.05323 |
| 9 | forward_selection | 2 | paired | +0.03678 | +0.05323 |
| 9 | learned_weights | 2 | paired | +0.03123 | +0.04542 |
| 9 | stacking | 2 | paired | +0.03594 | +0.08020 |
| 9 | threshold | 2 | paired | +0.01215 | +0.01845 |
| 9 | top_k | 2 | paired | +0.03678 | +0.05323 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02271 | +0.03572 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03865 | +0.07925 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02302 | +0.03525 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02302 | +0.03525 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01180 | +0.02035 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01946 | +0.02957 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02401 | +0.03549 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02401 | +0.03549 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02401 | +0.03549 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01992 | +0.03123 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01393 | +0.01845 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01393 | +0.01845 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03149 | +0.04353 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1414 | – | backward_elimination 0.0705, best_party 0.0431, cost_aware 0.0293, diversity_selection 0.0698, dynamic_selection 0.1079, equal_weights 0.1125, exhaustive_selection 0.1048, forward_selection 0.0523, learned_weights 0.0932, stacking 0.1031, threshold 0.2885, top_k 0.0230 | 6307840 | – |
| 2 | – | – | 0.6270 | 0.2405 | – | – | – |
| 3 | – | – | 0.0207 | 0.0376 | – | 16384 | – |
| 4 | – | – | 0.1564 | – | backward_elimination 0.0348, best_party 0.0238, cost_aware 0.0273, diversity_selection 0.0615, dynamic_selection 0.1377, equal_weights 0.1599, exhaustive_selection 0.0674, forward_selection 0.0687, learned_weights 0.1095, stacking 0.0922, threshold 0.0924, top_k 0.0407 | 6680576 | – |
| 5 | – | – | 0.0222 | 0.0394 | – | 16384 | – |
| 6 | – | – | 0.1604 | 0.0466 | – | – | – |
| 7 | – | – | 0.1245 | 0.0526 | – | – | – |
| 8 | – | – | 0.0305 | 0.0420 | – | 192512 | – |
| 9 | – | – | 0.2209 | – | backward_elimination 0.0329, best_party 0.0449, cost_aware 0.0359, diversity_selection 0.0599, dynamic_selection 0.1285, equal_weights 0.1132, exhaustive_selection 0.0439, forward_selection 0.0519, learned_weights 0.0840, stacking 0.0860, threshold 0.0749, top_k 0.0501 | 5492736 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
