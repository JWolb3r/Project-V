# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.53204 | 0.53584 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73227 | 0.76721 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70665 | 0.76437 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72997 | 0.76934 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73227 | 0.76721 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73610 | 0.79418 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72110 | 0.74805 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73227 | 0.76721 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73227 | 0.76721 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72975 | 0.78708 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72972 | 0.80128 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72211 | 0.75160 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.73227 | 0.76721 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72213 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68606 | 0.70759 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71762 | 0.75940 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72213 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71020 | 0.78566 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70574 | 0.73456 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72213 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71762 | 0.75940 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72673 | 0.77005 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72143 | 0.79276 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.68606 | 0.70759 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70574 | 0.73456 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.50301 | 0.68133 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.64214 | 0.66359 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.66869 | 0.76508 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70264 | 0.73243 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71457 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71412 | 0.76579 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.71528 | 0.77928 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.69606 | 0.72818 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70437 | 0.73740 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.15784 | -0.17743 |
| 3 | backward_elimination | 9 | paired | +0.04356 | +0.05962 |
| 3 | best_party | 9 | paired | +0.01794 | +0.05678 |
| 3 | cost_aware | 9 | paired | +0.04126 | +0.06175 |
| 3 | diversity_selection | 9 | paired | +0.04356 | +0.05962 |
| 3 | dynamic_selection | 9 | paired | +0.04739 | +0.08659 |
| 3 | equal_weights | 9 | paired | +0.03238 | +0.04045 |
| 3 | exhaustive_selection | 9 | paired | +0.04356 | +0.05962 |
| 3 | forward_selection | 9 | paired | +0.04356 | +0.05962 |
| 3 | learned_weights | 9 | paired | +0.04103 | +0.07949 |
| 3 | stacking | 9 | paired | +0.04100 | +0.09368 |
| 3 | threshold | 9 | paired | +0.03339 | +0.04400 |
| 3 | top_k | 9 | paired | +0.04356 | +0.05962 |
| 4 | backward_elimination | 2 | paired | +0.03317 | +0.04684 |
| 4 | best_party | 2 | paired | -0.00290 | -0.00213 |
| 4 | cost_aware | 2 | paired | +0.02865 | +0.04968 |
| 4 | diversity_selection | 2 | paired | +0.03317 | +0.04684 |
| 4 | dynamic_selection | 2 | paired | +0.02124 | +0.07594 |
| 4 | equal_weights | 2 | paired | +0.01677 | +0.02484 |
| 4 | exhaustive_selection | 2 | paired | +0.03317 | +0.04684 |
| 4 | forward_selection | 2 | paired | +0.02865 | +0.04968 |
| 4 | learned_weights | 2 | paired | +0.03776 | +0.06033 |
| 4 | stacking | 2 | paired | +0.03246 | +0.08304 |
| 4 | threshold | 2 | paired | -0.00290 | -0.00213 |
| 4 | top_k | 2 | paired | +0.01677 | +0.02484 |
| 5 | – | 9 | paired | -0.18570 | -0.02626 |
| 7 | – | 2 | paired | -0.26548 | +0.02484 |
| 8 | backward_elimination | 6 | paired | +0.02469 | +0.04400 |
| 8 | best_party | 6 | paired | -0.04774 | -0.04968 |
| 8 | cost_aware | 6 | paired | +0.02469 | +0.04400 |
| 8 | diversity_selection | 6 | paired | +0.02469 | +0.04400 |
| 8 | dynamic_selection | 6 | paired | -0.02119 | +0.05181 |
| 8 | equal_weights | 6 | paired | +0.01276 | +0.01916 |
| 8 | exhaustive_selection | 6 | paired | +0.02469 | +0.04400 |
| 8 | forward_selection | 6 | paired | +0.02469 | +0.04400 |
| 8 | learned_weights | 6 | paired | +0.02425 | +0.05252 |
| 8 | stacking | 6 | paired | +0.02540 | +0.06600 |
| 8 | threshold | 6 | paired | +0.00619 | +0.01490 |
| 8 | top_k | 6 | paired | +0.01449 | +0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01223 | +0.01893 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02064 | +0.02815 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03381 | +0.05015 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03381 | +0.05015 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03381 | +0.05015 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01581 | +0.07145 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01090 | +0.00166 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02494 | +0.03620 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03435 | +0.06411 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03154 | +0.05181 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03230 | +0.05110 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03296 | +0.08091 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20301 | -0.05962 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0314 | 0.0203 | – | 147456 | – |
| 2 | – | – | 0.2757 | 0.1155 | – | – | – |
| 3 | – | – | 0.2992 | – | backward_elimination 0.0852, best_party 0.0383, cost_aware 0.0290, diversity_selection 0.0632, dynamic_selection 0.0634, equal_weights 0.0577, exhaustive_selection 0.0536, forward_selection 0.1319, learned_weights 0.0751, stacking 0.0770, threshold 0.0395, top_k 0.0505 | 6119424 | – |
| 4 | – | – | 0.2908 | – | backward_elimination 0.0469, best_party 0.0075, cost_aware 0.0154, diversity_selection 0.0463, dynamic_selection 0.0987, equal_weights 0.0664, exhaustive_selection 0.0467, forward_selection 0.0490, learned_weights 0.0453, stacking 0.0850, threshold 0.0132, top_k 0.0438 | 5971968 | – |
| 5 | – | – | 0.0215 | 0.0172 | – | 217088 | – |
| 6 | – | – | 0.4714 | 0.0888 | – | – | – |
| 7 | – | – | 0.0197 | 0.0201 | – | 286720 | – |
| 8 | – | – | 0.2947 | – | backward_elimination 0.0286, best_party 0.0123, cost_aware 0.0335, diversity_selection 0.0301, dynamic_selection 0.0448, equal_weights 0.0633, exhaustive_selection 0.0562, forward_selection 0.0343, learned_weights 0.0651, stacking 0.0741, threshold 0.0563, top_k 0.0269 | 6336512 | – |
| 9 | – | – | 0.1545 | 0.0775 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
