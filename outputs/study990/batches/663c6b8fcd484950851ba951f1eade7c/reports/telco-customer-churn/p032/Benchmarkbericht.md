# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64245 | 0.65791 |
| 4 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71273 | 0.74876 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70094 | 0.72676 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73195 | 0.78708 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69589 | 0.71824 |
| 6 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69939 | 0.72818 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72482 | 0.76721 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67614 | 0.70121 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72363 | 0.78353 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69954 | 0.72037 |
| 8 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69890 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72065 | 0.76153 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66697 | 0.69056 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.72727 | 0.78495 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69811 | 0.72392 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00823 | +0.01065 |
| 3 | – | 2 | paired | -0.04651 | -0.05181 |
| 5 | – | 7 | paired | +0.01018 | +0.01207 |
| 6 | backward_elimination | 2 | paired | +0.01043 | +0.01845 |
| 6 | best_party | 2 | paired | +0.01043 | +0.01845 |
| 6 | cost_aware | 2 | paired | +0.01043 | +0.01845 |
| 6 | diversity_selection | 2 | paired | +0.00692 | +0.00852 |
| 6 | dynamic_selection | 2 | paired | +0.02376 | +0.03903 |
| 6 | equal_weights | 2 | paired | +0.00692 | +0.00852 |
| 6 | exhaustive_selection | 2 | paired | +0.01043 | +0.01845 |
| 6 | forward_selection | 2 | paired | +0.01043 | +0.01845 |
| 6 | learned_weights | 2 | paired | +0.01197 | +0.01703 |
| 6 | stacking | 2 | paired | +0.04299 | +0.07736 |
| 6 | threshold | 2 | paired | +0.00692 | +0.00852 |
| 6 | top_k | 2 | paired | +0.01043 | +0.01845 |
| 8 | backward_elimination | 7 | paired | +0.01018 | +0.01207 |
| 8 | best_party | 7 | paired | +0.01018 | +0.01207 |
| 8 | cost_aware | 7 | paired | +0.01018 | +0.01207 |
| 8 | diversity_selection | 7 | paired | +0.01082 | +0.01278 |
| 8 | dynamic_selection | 7 | paired | +0.03611 | +0.05962 |
| 8 | equal_weights | 7 | paired | +0.01082 | +0.01278 |
| 8 | exhaustive_selection | 7 | paired | +0.01018 | +0.01207 |
| 8 | forward_selection | 7 | paired | +0.01018 | +0.01207 |
| 8 | learned_weights | 7 | paired | -0.01258 | -0.00639 |
| 8 | stacking | 7 | paired | +0.03491 | +0.07594 |
| 8 | threshold | 7 | paired | +0.01082 | +0.01278 |
| 8 | top_k | 7 | paired | +0.01018 | +0.01207 |
| 9 | backward_elimination | 4 | paired | +0.00823 | +0.01065 |
| 9 | best_party | 4 | paired | +0.00823 | +0.01065 |
| 9 | cost_aware | 4 | paired | +0.00823 | +0.01065 |
| 9 | diversity_selection | 4 | paired | +0.00467 | +0.00639 |
| 9 | dynamic_selection | 4 | paired | +0.03078 | +0.04826 |
| 9 | equal_weights | 4 | paired | +0.00467 | +0.00639 |
| 9 | exhaustive_selection | 4 | paired | +0.00823 | +0.01065 |
| 9 | forward_selection | 4 | paired | +0.00823 | +0.01065 |
| 9 | learned_weights | 4 | paired | -0.02291 | -0.02271 |
| 9 | stacking | 4 | paired | +0.03739 | +0.07168 |
| 9 | threshold | 4 | paired | +0.00467 | +0.00639 |
| 9 | top_k | 4 | paired | +0.00823 | +0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03843 | +0.07499 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00784 | -0.00402 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03022 | +0.04897 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00937 | -0.00970 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00961 | +0.01372 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0215 | 0.0282 | – | 90112 | – |
| 2 | – | – | 0.2106 | 0.0477 | – | – | – |
| 3 | – | – | 0.0188 | 0.0315 | – | 24576 | – |
| 4 | – | – | 0.1882 | 0.0475 | – | – | – |
| 5 | – | – | 0.0345 | 0.0278 | – | 28672 | – |
| 6 | – | – | 0.1793 | – | backward_elimination 0.0308, best_party 0.0245, cost_aware 0.0205, diversity_selection 0.0669, dynamic_selection 0.0850, equal_weights 0.0466, exhaustive_selection 0.0242, forward_selection 0.0254, learned_weights 0.0544, stacking 0.0666, threshold 0.0482, top_k 0.0260 | 5287936 | – |
| 7 | – | – | 0.1592 | 0.0416 | – | – | – |
| 8 | – | – | 0.1951 | – | backward_elimination 0.0272, best_party 0.0531, cost_aware 0.0267, diversity_selection 0.0550, dynamic_selection 0.0459, equal_weights 0.0467, exhaustive_selection 0.0247, forward_selection 0.0267, learned_weights 0.0471, stacking 0.0508, threshold 0.0557, top_k 0.0293 | 4829184 | – |
| 9 | – | – | 0.1408 | – | backward_elimination 0.0234, best_party 0.0234, cost_aware 0.0604, diversity_selection 0.0511, dynamic_selection 0.0528, equal_weights 0.0496, exhaustive_selection 0.0294, forward_selection 0.0322, learned_weights 0.0447, stacking 0.0570, threshold 0.1222, top_k 0.0218 | 6656000 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
