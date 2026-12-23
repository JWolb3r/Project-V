# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46560 | 0.74237 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60668 | 0.75940 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.68870 | 0.77999 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65592 | 0.77076 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.70318 | 0.77644 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.31781 | -0.07523 |
| 1 | best_party | 8 | paired | -0.31781 | -0.07523 |
| 1 | cost_aware | 8 | paired | -0.31781 | -0.07523 |
| 1 | diversity_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 1 | exhaustive_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | forward_selection | 8 | paired | -0.31781 | -0.07523 |
| 1 | learned_weights | 8 | paired | -0.31781 | -0.07523 |
| 1 | stacking | 8 | paired | -0.31781 | -0.07523 |
| 1 | threshold | 8 | paired | -0.31781 | -0.07523 |
| 1 | top_k | 8 | paired | -0.31781 | -0.07523 |
| 2 | backward_elimination | 9 | paired | +0.02558 | +0.01278 |
| 2 | best_party | 9 | paired | +0.02558 | +0.01278 |
| 2 | cost_aware | 9 | paired | +0.02558 | +0.01278 |
| 2 | diversity_selection | 9 | paired | +0.02558 | +0.01278 |
| 2 | dynamic_selection | 9 | paired | -0.21199 | -0.02129 |
| 2 | equal_weights | 9 | paired | -0.07092 | -0.00426 |
| 2 | exhaustive_selection | 9 | paired | +0.02558 | +0.01278 |
| 2 | forward_selection | 9 | paired | +0.02558 | +0.01278 |
| 2 | learned_weights | 9 | paired | +0.01111 | +0.01632 |
| 2 | stacking | 9 | paired | -0.02167 | +0.00710 |
| 2 | threshold | 9 | paired | +0.02558 | +0.01278 |
| 2 | top_k | 9 | paired | +0.02558 | +0.01278 |
| 4 | – | 8 | paired | -0.31781 | -0.07523 |
| 5 | backward_elimination | 3 | paired | -0.26887 | -0.01065 |
| 5 | best_party | 3 | paired | -0.26887 | -0.01065 |
| 5 | cost_aware | 3 | paired | -0.26887 | -0.01065 |
| 5 | diversity_selection | 3 | paired | -0.26887 | -0.01065 |
| 5 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 5 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 5 | exhaustive_selection | 3 | paired | -0.26887 | -0.01065 |
| 5 | forward_selection | 3 | paired | -0.26887 | -0.01065 |
| 5 | learned_weights | 3 | paired | -0.26887 | -0.01065 |
| 5 | stacking | 3 | paired | -0.26887 | -0.01065 |
| 5 | threshold | 3 | paired | -0.26887 | -0.01065 |
| 5 | top_k | 3 | paired | -0.26887 | -0.01065 |
| 6 | – | 9 | paired | -0.25411 | -0.02910 |
| 7 | – | 3 | paired | -0.26887 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.21920 | -0.03004 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.26623 | -0.03572 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.19186 | -0.02318 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.20279 | -0.02626 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.28027 | -0.03833 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.18703 | -0.02437 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4257 | – | backward_elimination 0.0336, best_party 0.0269, cost_aware 0.0316, diversity_selection 0.0399, dynamic_selection 0.0930, equal_weights 0.1235, exhaustive_selection 0.0369, forward_selection 0.0429, learned_weights 0.1093, stacking 0.0848, threshold 0.0793, top_k 0.0511 | 6070272 | – |
| 2 | – | – | 4.0315 | – | backward_elimination 0.0763, best_party 0.0543, cost_aware 0.0394, diversity_selection 0.0544, dynamic_selection 0.0824, equal_weights 0.0752, exhaustive_selection 0.0237, forward_selection 0.0574, learned_weights 0.0951, stacking 0.1159, threshold 0.0579, top_k 0.0485 | 5271552 | – |
| 3 | – | – | 4.7650 | 0.0346 | – | – | – |
| 4 | – | – | 0.0270 | 0.0225 | – | 16384 | – |
| 5 | – | – | 0.5322 | – | backward_elimination 0.0283, best_party 0.0488, cost_aware 0.0574, diversity_selection 0.0413, dynamic_selection 0.0926, equal_weights 0.1173, exhaustive_selection 0.0521, forward_selection 0.0416, learned_weights 0.0742, stacking 0.0399, threshold 0.0359, top_k 0.0148 | 6602752 | – |
| 6 | – | – | 0.0572 | 0.0265 | – | 20480 | – |
| 7 | – | – | 0.0579 | 0.0241 | – | 98304 | – |
| 8 | – | – | 5.8754 | 0.0798 | – | – | – |
| 9 | – | – | 6.0610 | 0.0498 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
