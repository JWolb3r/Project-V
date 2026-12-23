# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67309 | 0.75940 |
| 2 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 3 | telco-customer-churn | knn | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68593 | 0.78921 |
| 3 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65915 | 0.78495 |
| 3 | telco-customer-churn | knn | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68593 | 0.78921 |
| 3 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69732 | 0.78353 |
| 3 | telco-customer-churn | knn | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68593 | 0.78921 |
| 3 | telco-customer-churn | knn | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68593 | 0.78921 |
| 3 | telco-customer-churn | knn | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69743 | 0.77644 |
| 4 | telco-customer-churn | knn | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 5 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62553 | 0.77360 |
| 7 | telco-customer-churn | knn | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66605 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69739 | 0.78566 |
| 7 | telco-customer-churn | knn | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66812 | 0.78495 |
| 7 | telco-customer-churn | knn | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66605 | 0.77999 |
| 7 | telco-customer-churn | knn | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70135 | 0.77999 |
| 8 | telco-customer-churn | knn | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59152 | 0.76153 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65270 | 0.77999 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68228 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65863 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68859 | 0.77218 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02887 | -0.01632 |
| 3 | backward_elimination | 5 | paired | -0.00453 | +0.00071 |
| 3 | best_party | 5 | paired | -0.00453 | +0.00071 |
| 3 | cost_aware | 5 | paired | -0.00453 | +0.00071 |
| 3 | diversity_selection | 5 | paired | -0.01603 | +0.01348 |
| 3 | dynamic_selection | 5 | paired | -0.04280 | +0.00923 |
| 3 | equal_weights | 5 | paired | -0.01603 | +0.01348 |
| 3 | exhaustive_selection | 5 | paired | -0.00453 | +0.00071 |
| 3 | forward_selection | 5 | paired | -0.00453 | +0.00071 |
| 3 | learned_weights | 5 | paired | -0.00464 | +0.00781 |
| 3 | stacking | 5 | paired | -0.01603 | +0.01348 |
| 3 | threshold | 5 | paired | -0.01603 | +0.01348 |
| 3 | top_k | 5 | paired | -0.00453 | +0.00071 |
| 4 | – | 6 | paired | -0.00709 | +0.00142 |
| 7 | backward_elimination | 6 | paired | -0.00709 | +0.00142 |
| 7 | best_party | 6 | paired | -0.00709 | +0.00142 |
| 7 | cost_aware | 6 | paired | -0.00709 | +0.00142 |
| 7 | diversity_selection | 6 | paired | -0.00709 | +0.00142 |
| 7 | dynamic_selection | 6 | paired | -0.08291 | -0.00497 |
| 7 | equal_weights | 6 | paired | -0.04239 | +0.00142 |
| 7 | exhaustive_selection | 6 | paired | -0.00709 | +0.00142 |
| 7 | forward_selection | 6 | paired | -0.00709 | +0.00142 |
| 7 | learned_weights | 6 | paired | -0.01105 | +0.00710 |
| 7 | stacking | 6 | paired | -0.04033 | +0.00639 |
| 7 | threshold | 6 | paired | -0.04239 | +0.00142 |
| 7 | top_k | 6 | paired | -0.00709 | +0.00142 |
| 8 | – | 2 | paired | -0.00720 | +0.00781 |
| 9 | backward_elimination | 2 | paired | -0.00720 | +0.00781 |
| 9 | best_party | 2 | paired | -0.00720 | +0.00781 |
| 9 | cost_aware | 2 | paired | -0.00720 | +0.00781 |
| 9 | diversity_selection | 2 | paired | -0.00720 | +0.00781 |
| 9 | dynamic_selection | 2 | paired | -0.10427 | -0.00284 |
| 9 | equal_weights | 2 | paired | -0.04309 | +0.01561 |
| 9 | exhaustive_selection | 2 | paired | -0.00720 | +0.00781 |
| 9 | forward_selection | 2 | paired | -0.00720 | +0.00781 |
| 9 | learned_weights | 2 | paired | -0.01351 | +0.01703 |
| 9 | stacking | 2 | paired | -0.03716 | +0.01703 |
| 9 | threshold | 2 | paired | -0.00720 | +0.00781 |
| 9 | top_k | 2 | paired | -0.00720 | +0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02187 | +0.00757 |
| knn | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07666 | +0.00047 |
| knn | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00973 | +0.01065 |
| knn | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01011 | +0.00757 |
| knn | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03117 | +0.01230 |
| knn | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01439 | -0.00237 |
| knn | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00627 | +0.00331 |
| knn | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03384 | +0.01017 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0188 | 0.0601 | – | 24576 | – |
| 2 | – | – | 0.0916 | 0.0839 | – | – | – |
| 3 | – | – | 0.0953 | – | backward_elimination 0.2919, best_party 0.0545, cost_aware 0.0497, diversity_selection 0.1966, dynamic_selection 0.2602, equal_weights 0.1106, exhaustive_selection 0.0411, forward_selection 0.0408, learned_weights 0.1357, stacking 0.1281, threshold 0.1343, top_k 0.0673 | 5775360 | – |
| 4 | – | – | 0.0189 | 0.0666 | – | 32768 | – |
| 5 | – | – | 0.0972 | 0.0812 | – | – | – |
| 6 | – | – | 0.1271 | 0.0854 | – | – | – |
| 7 | – | – | 0.1052 | – | backward_elimination 0.0615, best_party 0.0491, cost_aware 0.0439, diversity_selection 0.0434, dynamic_selection 0.0865, equal_weights 0.0857, exhaustive_selection 0.0408, forward_selection 0.0452, learned_weights 0.0878, stacking 0.1120, threshold 0.0817, top_k 0.0437 | 5685248 | – |
| 8 | – | – | 0.0360 | 0.0668 | – | 192512 | – |
| 9 | – | – | 0.1146 | – | backward_elimination 0.0587, best_party 0.0469, cost_aware 0.0425, diversity_selection 0.0405, dynamic_selection 0.0820, equal_weights 0.0799, exhaustive_selection 0.0421, forward_selection 0.0424, learned_weights 0.0831, stacking 0.0949, threshold 0.0610, top_k 0.0573 | 6610944 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
