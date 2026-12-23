# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63674 | 0.65224 |
| 3 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 4 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68969 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69755 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69755 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.73329 | 0.76437 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69801 | 0.71895 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74834 | 0.79489 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 5 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69209 | 0.71753 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69209 | 0.71753 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72226 | 0.76366 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.67565 | 0.69766 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.71766 | 0.77573 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69455 | 0.71966 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69428 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69428 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.72404 | 0.75727 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69817 | 0.72250 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.74050 | 0.79205 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 8 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69589 | 0.71824 |
| 9 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.69209 | 0.71753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05222 | -0.05749 |
| 4 | – | 7 | paired | +0.00098 | +0.00213 |
| 5 | backward_elimination | 7 | paired | +0.01082 | +0.01278 |
| 5 | best_party | 7 | paired | +0.00884 | +0.01278 |
| 5 | cost_aware | 7 | paired | +0.00884 | +0.01278 |
| 5 | diversity_selection | 7 | paired | +0.01082 | +0.01278 |
| 5 | dynamic_selection | 7 | paired | +0.04458 | +0.05678 |
| 5 | equal_weights | 7 | paired | +0.01082 | +0.01278 |
| 5 | exhaustive_selection | 7 | paired | +0.01082 | +0.01278 |
| 5 | forward_selection | 7 | paired | +0.01082 | +0.01278 |
| 5 | learned_weights | 7 | paired | +0.00930 | +0.01136 |
| 5 | stacking | 7 | paired | +0.05962 | +0.08730 |
| 5 | threshold | 7 | paired | +0.01082 | +0.01278 |
| 5 | top_k | 7 | paired | +0.01082 | +0.01278 |
| 6 | backward_elimination | 3 | paired | +0.00467 | +0.00639 |
| 6 | best_party | 3 | paired | +0.00221 | +0.00426 |
| 6 | cost_aware | 3 | paired | +0.00221 | +0.00426 |
| 6 | diversity_selection | 3 | paired | +0.00467 | +0.00639 |
| 6 | dynamic_selection | 3 | paired | +0.03238 | +0.05039 |
| 6 | equal_weights | 3 | paired | +0.00467 | +0.00639 |
| 6 | exhaustive_selection | 3 | paired | +0.00467 | +0.00639 |
| 6 | forward_selection | 3 | paired | +0.00467 | +0.00639 |
| 6 | learned_weights | 3 | paired | -0.01422 | -0.01561 |
| 6 | stacking | 3 | paired | +0.02778 | +0.06246 |
| 6 | threshold | 3 | paired | +0.00467 | +0.00639 |
| 6 | top_k | 3 | paired | +0.00467 | +0.00639 |
| 8 | backward_elimination | 1 | paired | +0.00692 | +0.00852 |
| 8 | best_party | 1 | paired | +0.00531 | +0.00994 |
| 8 | cost_aware | 1 | paired | +0.00531 | +0.00994 |
| 8 | diversity_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | dynamic_selection | 1 | paired | +0.03507 | +0.04755 |
| 8 | equal_weights | 1 | paired | +0.00692 | +0.00852 |
| 8 | exhaustive_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | forward_selection | 1 | paired | +0.00692 | +0.00852 |
| 8 | learned_weights | 1 | paired | +0.00921 | +0.01278 |
| 8 | stacking | 1 | paired | +0.05154 | +0.08233 |
| 8 | threshold | 1 | paired | +0.00692 | +0.00852 |
| 8 | top_k | 1 | paired | +0.00692 | +0.00852 |
| 9 | – | 3 | paired | +0.00221 | +0.00426 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.03734 | +0.05157 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00545 | +0.00899 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00545 | +0.00899 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.04631 | +0.07736 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00143 | +0.00284 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01634 | -0.01703 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1206 | 0.0684 | – | – | – |
| 2 | – | – | 0.0152 | 0.0192 | – | 24576 | – |
| 3 | – | – | 0.1881 | 0.0519 | – | – | – |
| 4 | – | – | 0.0201 | 0.0184 | – | 20480 | – |
| 5 | – | – | 0.1194 | – | backward_elimination 0.0375, best_party 0.0291, cost_aware 0.0245, diversity_selection 0.0567, dynamic_selection 0.0411, equal_weights 0.0703, exhaustive_selection 0.0419, forward_selection 0.0451, learned_weights 0.0395, stacking 0.0453, threshold 0.0530, top_k 0.0434 | 6393856 | – |
| 6 | – | – | 0.1063 | – | backward_elimination 0.0668, best_party 0.0261, cost_aware 0.0346, diversity_selection 0.0537, dynamic_selection 0.0417, equal_weights 0.0659, exhaustive_selection 0.0447, forward_selection 0.0571, learned_weights 0.0564, stacking 0.0690, threshold 0.0421, top_k 0.0361 | 6574080 | – |
| 7 | – | – | 0.0887 | 0.0697 | – | – | – |
| 8 | – | – | 0.0825 | – | backward_elimination 0.0519, best_party 0.0216, cost_aware 0.0215, diversity_selection 0.0441, dynamic_selection 0.0466, equal_weights 0.0409, exhaustive_selection 0.0836, forward_selection 0.1284, learned_weights 0.0581, stacking 0.0432, threshold 0.0671, top_k 0.0834 | 6410240 | – |
| 9 | – | – | 0.0176 | 0.0185 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
