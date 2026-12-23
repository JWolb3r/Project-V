# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70190 | 0.72605 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70190 | 0.72605 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72344 | 0.75798 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69244 | 0.71469 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73724 | 0.78779 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 1 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73005 | 0.75869 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69185 | 0.71185 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.74065 | 0.78566 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69614 | 0.71824 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 7 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.66238 | 0.68417 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.71462 | 0.75231 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.67976 | 0.70405 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.72013 | 0.77502 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69464 | 0.72037 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00692 | +0.00852 |
| 1 | best_party | 3 | paired | +0.01294 | +0.01632 |
| 1 | cost_aware | 3 | paired | +0.01294 | +0.01632 |
| 1 | diversity_selection | 3 | paired | +0.00692 | +0.00852 |
| 1 | dynamic_selection | 3 | paired | +0.03447 | +0.04826 |
| 1 | equal_weights | 3 | paired | +0.00692 | +0.00852 |
| 1 | exhaustive_selection | 3 | paired | +0.00692 | +0.00852 |
| 1 | forward_selection | 3 | paired | +0.00692 | +0.00852 |
| 1 | learned_weights | 3 | paired | +0.00347 | +0.00497 |
| 1 | stacking | 3 | paired | +0.04828 | +0.07807 |
| 1 | threshold | 3 | paired | +0.00692 | +0.00852 |
| 1 | top_k | 3 | paired | +0.00692 | +0.00852 |
| 2 | – | 8 | paired | +0.00742 | +0.01065 |
| 4 | backward_elimination | 8 | paired | +0.00742 | +0.01065 |
| 4 | best_party | 8 | paired | +0.00742 | +0.01065 |
| 4 | cost_aware | 8 | paired | +0.00742 | +0.01065 |
| 4 | diversity_selection | 8 | paired | +0.00742 | +0.01065 |
| 4 | dynamic_selection | 8 | paired | +0.04133 | +0.05110 |
| 4 | equal_weights | 8 | paired | +0.01082 | +0.01278 |
| 4 | exhaustive_selection | 8 | paired | +0.00742 | +0.01065 |
| 4 | forward_selection | 8 | paired | +0.00742 | +0.01065 |
| 4 | learned_weights | 8 | paired | +0.00313 | +0.00426 |
| 4 | stacking | 8 | paired | +0.05194 | +0.07807 |
| 4 | threshold | 8 | paired | +0.01082 | +0.01278 |
| 4 | top_k | 8 | paired | +0.00742 | +0.01065 |
| 6 | – | 5 | paired | +0.00476 | +0.00710 |
| 7 | – | 3 | paired | -0.02659 | -0.02555 |
| 9 | backward_elimination | 5 | paired | +0.00476 | +0.00710 |
| 9 | best_party | 5 | paired | +0.00476 | +0.00710 |
| 9 | cost_aware | 5 | paired | +0.00476 | +0.00710 |
| 9 | diversity_selection | 5 | paired | +0.00467 | +0.00639 |
| 9 | dynamic_selection | 5 | paired | +0.02475 | +0.03903 |
| 9 | equal_weights | 5 | paired | +0.00467 | +0.00639 |
| 9 | exhaustive_selection | 5 | paired | +0.00476 | +0.00710 |
| 9 | forward_selection | 5 | paired | +0.00476 | +0.00710 |
| 9 | learned_weights | 5 | paired | -0.01011 | -0.00923 |
| 9 | stacking | 5 | paired | +0.03025 | +0.06175 |
| 9 | threshold | 5 | paired | +0.00467 | +0.00639 |
| 9 | top_k | 5 | paired | +0.00476 | +0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04349 | +0.07263 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00837 | +0.01136 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03352 | +0.04613 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00637 | +0.00875 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00117 | +0.00000 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00634 | +0.00852 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00637 | +0.00875 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00480 | -0.00260 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00837 | +0.01136 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00637 | +0.00875 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00637 | +0.00875 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0762 | – | backward_elimination 0.0636, best_party 0.0228, cost_aware 0.0274, diversity_selection 0.0558, dynamic_selection 0.0628, equal_weights 0.0832, exhaustive_selection 0.0429, forward_selection 0.0701, learned_weights 0.0478, stacking 0.0706, threshold 0.0691, top_k 0.0339 | 6258688 | – |
| 2 | – | – | 0.0246 | 0.0183 | – | 49152 | – |
| 3 | – | – | 0.1707 | 0.0758 | – | – | – |
| 4 | – | – | 0.1103 | – | backward_elimination 0.1298, best_party 0.0248, cost_aware 0.0247, diversity_selection 0.0303, dynamic_selection 0.0518, equal_weights 0.0476, exhaustive_selection 0.0202, forward_selection 0.0208, learned_weights 0.0525, stacking 0.0422, threshold 0.0480, top_k 0.0260 | 6316032 | – |
| 5 | – | – | 0.1600 | 0.0623 | – | – | – |
| 6 | – | – | 0.0172 | 0.0176 | – | 155648 | – |
| 7 | – | – | 0.0297 | 0.0194 | – | 159744 | – |
| 8 | – | – | 0.1795 | 0.0467 | – | – | – |
| 9 | – | – | 0.1094 | – | backward_elimination 0.0252, best_party 0.0277, cost_aware 0.0236, diversity_selection 0.0538, dynamic_selection 0.1140, equal_weights 0.0404, exhaustive_selection 0.0267, forward_selection 0.0368, learned_weights 0.0515, stacking 0.0524, threshold 0.0476, top_k 0.0261 | 6643712 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
