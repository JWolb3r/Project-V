# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68236 | 0.70546 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69397 | 0.71611 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68729 | 0.70759 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68729 | 0.70759 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68729 | 0.70759 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72442 | 0.76224 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69006 | 0.71682 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71552 | 0.77644 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69954 | 0.72037 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69397 | 0.71611 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69397 | 0.71611 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70183 | 0.74876 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66508 | 0.69127 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69761 | 0.77289 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68236 | 0.70546 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68236 | 0.70546 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70997 | 0.76082 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66039 | 0.69411 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69710 | 0.76579 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00751 | -0.00781 |
| 2 | – | 3 | paired | +0.00500 | +0.00639 |
| 4 | – | 9 | paired | -0.00142 | +0.00000 |
| 6 | backward_elimination | 9 | paired | +0.01082 | +0.01278 |
| 6 | best_party | 9 | paired | -0.00142 | +0.00000 |
| 6 | cost_aware | 9 | paired | -0.00142 | +0.00000 |
| 6 | diversity_selection | 9 | paired | +0.01082 | +0.01278 |
| 6 | dynamic_selection | 9 | paired | +0.03570 | +0.05465 |
| 6 | equal_weights | 9 | paired | +0.01082 | +0.01278 |
| 6 | exhaustive_selection | 9 | paired | +0.01082 | +0.01278 |
| 6 | forward_selection | 9 | paired | +0.01082 | +0.01278 |
| 6 | learned_weights | 9 | paired | +0.00135 | +0.00923 |
| 6 | stacking | 9 | paired | +0.02681 | +0.06884 |
| 6 | threshold | 9 | paired | +0.01082 | +0.01278 |
| 6 | top_k | 9 | paired | +0.01082 | +0.01278 |
| 7 | backward_elimination | 3 | paired | +0.00692 | +0.00852 |
| 7 | best_party | 3 | paired | +0.00500 | +0.00639 |
| 7 | cost_aware | 3 | paired | +0.00500 | +0.00639 |
| 7 | diversity_selection | 3 | paired | +0.00692 | +0.00852 |
| 7 | dynamic_selection | 3 | paired | +0.01286 | +0.03903 |
| 7 | equal_weights | 3 | paired | +0.00692 | +0.00852 |
| 7 | exhaustive_selection | 3 | paired | +0.00692 | +0.00852 |
| 7 | forward_selection | 3 | paired | +0.00692 | +0.00852 |
| 7 | learned_weights | 3 | paired | -0.02388 | -0.01845 |
| 7 | stacking | 3 | paired | +0.00865 | +0.06317 |
| 7 | threshold | 3 | paired | +0.00692 | +0.00852 |
| 7 | top_k | 3 | paired | +0.00692 | +0.00852 |
| 8 | backward_elimination | 5 | paired | +0.00467 | +0.00639 |
| 8 | best_party | 5 | paired | -0.00751 | -0.00781 |
| 8 | cost_aware | 5 | paired | -0.00751 | -0.00781 |
| 8 | diversity_selection | 5 | paired | +0.00467 | +0.00639 |
| 8 | dynamic_selection | 5 | paired | +0.02009 | +0.04755 |
| 8 | equal_weights | 5 | paired | +0.00467 | +0.00639 |
| 8 | exhaustive_selection | 5 | paired | +0.00467 | +0.00639 |
| 8 | forward_selection | 5 | paired | +0.00467 | +0.00639 |
| 8 | learned_weights | 5 | paired | -0.02949 | -0.01916 |
| 8 | stacking | 5 | paired | +0.00722 | +0.05252 |
| 8 | threshold | 5 | paired | +0.00467 | +0.00639 |
| 8 | top_k | 5 | paired | +0.00467 | +0.00639 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00131 | -0.00047 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.02289 | +0.04708 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00131 | -0.00047 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01423 | +0.06151 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01734 | -0.00946 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00131 | -0.00047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0193 | 0.0305 | – | 155648 | – |
| 2 | – | – | 0.0191 | 0.0305 | – | 28672 | – |
| 3 | – | – | 0.1160 | 0.0936 | – | – | – |
| 4 | – | – | 0.0330 | 0.0289 | – | 0 | – |
| 5 | – | – | 0.1797 | 0.0244 | – | – | – |
| 6 | – | – | 0.1364 | – | backward_elimination 0.0433, best_party 0.0359, cost_aware 0.0248, diversity_selection 0.0457, dynamic_selection 0.1772, equal_weights 0.0532, exhaustive_selection 0.0448, forward_selection 0.0434, learned_weights 0.0520, stacking 0.0487, threshold 0.0596, top_k 0.0859 | 5873664 | – |
| 7 | – | – | 0.1212 | – | backward_elimination 0.0866, best_party 0.0297, cost_aware 0.0227, diversity_selection 0.0531, dynamic_selection 0.0396, equal_weights 0.0548, exhaustive_selection 0.0511, forward_selection 0.0323, learned_weights 0.0452, stacking 0.0607, threshold 0.0455, top_k 0.0446 | 6504448 | – |
| 8 | – | – | 0.1336 | – | backward_elimination 0.0548, best_party 0.0229, cost_aware 0.0325, diversity_selection 0.0325, dynamic_selection 0.0344, equal_weights 0.0350, exhaustive_selection 0.0514, forward_selection 0.1210, learned_weights 0.0834, stacking 0.0288, threshold 0.0340, top_k 0.0277 | 6680576 | – |
| 9 | – | – | 0.1531 | 0.0440 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
