# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69713 | 0.72534 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71883 | 0.75727 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68871 | 0.77857 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70244 | 0.73740 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72904 | 0.78921 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68870 | 0.77999 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72354 | 0.77502 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44978 | 0.45138 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69713 | 0.72534 |
| 5 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66972 | 0.71540 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74549 | 0.78921 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69346 | 0.71611 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72051 | 0.75515 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72051 | 0.75515 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.73536 | 0.79773 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71823 | 0.74521 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74549 | 0.78921 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72051 | 0.75515 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74358 | 0.78992 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72889 | 0.79773 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74549 | 0.78921 |
| 7 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74549 | 0.78921 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66693 | 0.68843 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70437 | 0.73811 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69608 | 0.78637 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70241 | 0.73385 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72993 | 0.79063 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71628 | 0.79560 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |
| 9 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72005 | 0.77218 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.03366 | +0.06175 |
| 2 | best_party | 6 | paired | +0.00725 | +0.01207 |
| 2 | cost_aware | 6 | paired | +0.02896 | +0.04400 |
| 2 | diversity_selection | 6 | paired | +0.03366 | +0.06175 |
| 2 | dynamic_selection | 6 | paired | -0.00116 | +0.06529 |
| 2 | equal_weights | 6 | paired | +0.01256 | +0.02413 |
| 2 | exhaustive_selection | 6 | paired | +0.03366 | +0.06175 |
| 2 | forward_selection | 6 | paired | +0.03366 | +0.06175 |
| 2 | learned_weights | 6 | paired | +0.03916 | +0.07594 |
| 2 | stacking | 6 | paired | -0.00118 | +0.06671 |
| 2 | threshold | 6 | paired | +0.03366 | +0.06175 |
| 2 | top_k | 6 | paired | +0.03366 | +0.06175 |
| 3 | – | 8 | paired | -0.23893 | -0.25621 |
| 4 | – | 6 | paired | +0.00725 | +0.01207 |
| 5 | – | 1 | paired | -0.01924 | +0.00568 |
| 7 | backward_elimination | 8 | paired | +0.05677 | +0.08162 |
| 7 | best_party | 8 | paired | +0.00475 | +0.00852 |
| 7 | cost_aware | 8 | paired | +0.03180 | +0.04755 |
| 7 | diversity_selection | 8 | paired | +0.03180 | +0.04755 |
| 7 | dynamic_selection | 8 | paired | +0.04665 | +0.09013 |
| 7 | equal_weights | 8 | paired | +0.02951 | +0.03762 |
| 7 | exhaustive_selection | 8 | paired | +0.05677 | +0.08162 |
| 7 | forward_selection | 8 | paired | +0.03180 | +0.04755 |
| 7 | learned_weights | 8 | paired | +0.05486 | +0.08233 |
| 7 | stacking | 8 | paired | +0.04017 | +0.09013 |
| 7 | threshold | 8 | paired | +0.05677 | +0.08162 |
| 7 | top_k | 8 | paired | +0.05677 | +0.08162 |
| 9 | backward_elimination | 1 | paired | +0.03109 | +0.06246 |
| 9 | best_party | 1 | paired | -0.02204 | -0.02129 |
| 9 | cost_aware | 1 | paired | +0.01541 | +0.02839 |
| 9 | diversity_selection | 1 | paired | +0.03109 | +0.06246 |
| 9 | dynamic_selection | 1 | paired | +0.00711 | +0.07665 |
| 9 | equal_weights | 1 | paired | +0.01345 | +0.02413 |
| 9 | exhaustive_selection | 1 | paired | +0.03109 | +0.06246 |
| 9 | forward_selection | 1 | paired | +0.03109 | +0.06246 |
| 9 | learned_weights | 1 | paired | +0.04096 | +0.08091 |
| 9 | stacking | 1 | paired | +0.02732 | +0.08588 |
| 9 | threshold | 1 | paired | +0.03109 | +0.06246 |
| 9 | top_k | 1 | paired | +0.03109 | +0.06246 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04500 | +0.07973 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04051 | +0.06861 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03218 | +0.05725 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01753 | +0.07736 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02539 | +0.03998 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01851 | +0.02863 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02210 | +0.08091 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08364 | -0.07949 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03218 | +0.05725 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04051 | +0.06861 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04051 | +0.06861 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04051 | +0.06861 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00335 | -0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2666 | 0.0738 | – | – | – |
| 2 | – | – | 0.2967 | – | backward_elimination 0.1180, best_party 0.0227, cost_aware 0.0361, diversity_selection 0.0530, dynamic_selection 0.0828, equal_weights 0.1139, exhaustive_selection 0.1616, forward_selection 0.0925, learned_weights 0.1151, stacking 0.1858, threshold 0.0739, top_k 0.0641 | 6651904 | – |
| 3 | – | – | 0.0394 | 0.0264 | – | 20480 | – |
| 4 | – | – | 0.0178 | 0.0289 | – | 94208 | – |
| 5 | – | – | 0.0284 | 0.0264 | – | 20480 | – |
| 6 | – | – | 0.2007 | 0.0938 | – | – | – |
| 7 | – | – | 0.2663 | – | backward_elimination 0.0876, best_party 0.0278, cost_aware 0.0422, diversity_selection 0.0599, dynamic_selection 0.1029, equal_weights 0.0988, exhaustive_selection 0.0865, forward_selection 0.0486, learned_weights 0.0556, stacking 0.1051, threshold 0.0798, top_k 0.0584 | 6344704 | – |
| 8 | – | – | 0.2079 | 0.1150 | – | – | – |
| 9 | – | – | 0.2920 | – | backward_elimination 0.0629, best_party 0.0211, cost_aware 0.0232, diversity_selection 0.0431, dynamic_selection 0.0713, equal_weights 0.0772, exhaustive_selection 0.0905, forward_selection 0.0517, learned_weights 0.1538, stacking 0.0855, threshold 0.0674, top_k 0.0624 | 5308416 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
