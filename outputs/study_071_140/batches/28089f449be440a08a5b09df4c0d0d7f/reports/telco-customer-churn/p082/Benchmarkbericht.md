# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56461 | 0.76295 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62538 | 0.77857 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65822 | 0.77999 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69321 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65076 | 0.77786 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69194 | 0.76863 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68014 | 0.78637 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.58003 | 0.76934 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63529 | 0.78211 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69296 | 0.79418 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71627 | 0.80057 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68482 | 0.79631 |
| 3 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69762 | 0.77857 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51560 | 0.73953 |
| 6 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68463 | 0.76721 |
| 7 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 8 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.62632 | 0.74379 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72000 | 0.80625 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.57839 | 0.77289 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.59731 | 0.77502 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69724 | 0.79631 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74045 | 0.81050 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68359 | 0.79418 |
| 9 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71002 | 0.78850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.01810 | -0.02555 |
| 2 | best_party | 4 | paired | -0.01810 | -0.02555 |
| 2 | cost_aware | 4 | paired | -0.01810 | -0.02555 |
| 2 | diversity_selection | 4 | paired | -0.01810 | -0.02555 |
| 2 | dynamic_selection | 4 | paired | -0.14543 | -0.03123 |
| 2 | equal_weights | 4 | paired | -0.08466 | -0.01561 |
| 2 | exhaustive_selection | 4 | paired | -0.01810 | -0.02555 |
| 2 | forward_selection | 4 | paired | -0.01810 | -0.02555 |
| 2 | learned_weights | 4 | paired | -0.05182 | -0.01419 |
| 2 | stacking | 4 | paired | -0.01683 | -0.00355 |
| 2 | threshold | 4 | paired | -0.05928 | -0.01632 |
| 2 | top_k | 4 | paired | -0.01810 | -0.02555 |
| 3 | backward_elimination | 7 | paired | -0.02111 | -0.02200 |
| 3 | best_party | 7 | paired | -0.02111 | -0.02200 |
| 3 | cost_aware | 7 | paired | -0.02111 | -0.02200 |
| 3 | diversity_selection | 7 | paired | -0.03859 | -0.01419 |
| 3 | dynamic_selection | 7 | paired | -0.13871 | -0.03123 |
| 3 | equal_weights | 7 | paired | -0.08345 | -0.01845 |
| 3 | exhaustive_selection | 7 | paired | -0.02111 | -0.02200 |
| 3 | forward_selection | 7 | paired | -0.02111 | -0.02200 |
| 3 | learned_weights | 7 | paired | -0.02578 | -0.00639 |
| 3 | stacking | 7 | paired | -0.00246 | +0.00000 |
| 3 | threshold | 7 | paired | -0.03391 | -0.00426 |
| 3 | top_k | 7 | paired | -0.02111 | -0.02200 |
| 5 | – | 7 | paired | -0.20313 | -0.06104 |
| 6 | – | 1 | paired | -0.02521 | -0.02484 |
| 8 | – | 4 | paired | -0.08372 | -0.05039 |
| 9 | backward_elimination | 1 | paired | +0.00019 | -0.00355 |
| 9 | best_party | 1 | paired | +0.00019 | -0.00355 |
| 9 | cost_aware | 1 | paired | +0.00019 | -0.00355 |
| 9 | diversity_selection | 1 | paired | +0.01016 | +0.01419 |
| 9 | dynamic_selection | 1 | paired | -0.13144 | -0.01916 |
| 9 | equal_weights | 1 | paired | -0.11252 | -0.01703 |
| 9 | exhaustive_selection | 1 | paired | +0.00019 | -0.00355 |
| 9 | forward_selection | 1 | paired | +0.00019 | -0.00355 |
| 9 | learned_weights | 1 | paired | -0.01260 | +0.00426 |
| 9 | stacking | 1 | paired | +0.03061 | +0.01845 |
| 9 | threshold | 1 | paired | -0.02625 | +0.00213 |
| 9 | top_k | 1 | paired | +0.00019 | -0.00355 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03982 | -0.00615 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01551 | -0.00852 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09354 | -0.01703 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10402 | -0.04542 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03007 | -0.00544 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01301 | -0.01703 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13853 | -0.02721 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00377 | +0.00497 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3336 | 0.0300 | – | – | – |
| 2 | – | – | 0.7859 | – | backward_elimination 0.0159, best_party 0.0156, cost_aware 0.0146, diversity_selection 0.0153, dynamic_selection 0.0626, equal_weights 0.0623, exhaustive_selection 0.0149, forward_selection 0.0144, learned_weights 0.0605, stacking 0.0592, threshold 0.0380, top_k 0.0142 | – | – |
| 3 | – | – | 0.8058 | – | backward_elimination 0.0142, best_party 0.0140, cost_aware 0.0141, diversity_selection 0.0225, dynamic_selection 0.0589, equal_weights 0.0667, exhaustive_selection 0.0164, forward_selection 0.0155, learned_weights 0.0648, stacking 0.0659, threshold 0.0392, top_k 0.0157 | – | – |
| 4 | – | – | 0.2383 | 0.0223 | – | – | – |
| 5 | – | – | 0.0090 | 0.0128 | – | – | – |
| 6 | – | – | 0.0101 | 0.0129 | – | – | – |
| 7 | – | – | 0.2322 | 0.0216 | – | – | – |
| 8 | – | – | 0.0090 | 0.0134 | – | – | – |
| 9 | – | – | 0.7100 | – | backward_elimination 0.0148, best_party 0.0149, cost_aware 0.0146, diversity_selection 0.0240, dynamic_selection 0.0515, equal_weights 0.0496, exhaustive_selection 0.0136, forward_selection 0.0138, learned_weights 0.0504, stacking 0.0504, threshold 0.0336, top_k 0.0138 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
