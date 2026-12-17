# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68728 | 0.79063 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71335 | 0.79631 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71396 | 0.79631 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71235 | 0.79915 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71335 | 0.79631 |
| 2 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71105 | 0.79205 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70340 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68397 | 0.79205 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73004 | 0.80837 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73035 | 0.80696 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71767 | 0.80199 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73004 | 0.80837 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70340 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70340 | 0.78992 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67165 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70347 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70429 | 0.79631 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69742 | 0.78708 |
| 9 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71174 | 0.79276 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00008 | -0.00071 |
| 2 | best_party | 1 | paired | -0.00008 | -0.00071 |
| 2 | cost_aware | 1 | paired | -0.00008 | -0.00071 |
| 2 | diversity_selection | 1 | paired | -0.00008 | -0.00071 |
| 2 | dynamic_selection | 1 | paired | -0.02385 | -0.00213 |
| 2 | equal_weights | 1 | paired | +0.00222 | +0.00355 |
| 2 | exhaustive_selection | 1 | paired | -0.00008 | -0.00071 |
| 2 | forward_selection | 1 | paired | -0.00008 | -0.00071 |
| 2 | learned_weights | 1 | paired | +0.00283 | +0.00355 |
| 2 | stacking | 1 | paired | +0.00121 | +0.00639 |
| 2 | threshold | 1 | paired | +0.00222 | +0.00355 |
| 2 | top_k | 1 | paired | -0.00008 | -0.00071 |
| 3 | – | 1 | paired | -0.00008 | -0.00071 |
| 5 | – | 4 | paired | -0.00346 | -0.00426 |
| 7 | backward_elimination | 6 | paired | -0.00639 | -0.00781 |
| 7 | best_party | 6 | paired | -0.00639 | -0.00781 |
| 7 | cost_aware | 6 | paired | -0.00639 | -0.00781 |
| 7 | diversity_selection | 6 | paired | -0.00639 | -0.00781 |
| 7 | dynamic_selection | 6 | paired | -0.03416 | -0.00852 |
| 7 | equal_weights | 6 | paired | +0.01191 | +0.00781 |
| 7 | exhaustive_selection | 6 | paired | -0.00639 | -0.00781 |
| 7 | forward_selection | 6 | paired | -0.00639 | -0.00781 |
| 7 | learned_weights | 6 | paired | +0.01222 | +0.00639 |
| 7 | stacking | 6 | paired | -0.00046 | +0.00142 |
| 7 | threshold | 6 | paired | +0.01191 | +0.00781 |
| 7 | top_k | 6 | paired | -0.00639 | -0.00781 |
| 8 | backward_elimination | 4 | paired | -0.00944 | -0.00710 |
| 8 | best_party | 4 | paired | -0.00346 | -0.00426 |
| 8 | cost_aware | 4 | paired | -0.00346 | -0.00426 |
| 8 | diversity_selection | 4 | paired | -0.00944 | -0.00710 |
| 8 | dynamic_selection | 4 | paired | -0.03522 | -0.00639 |
| 8 | equal_weights | 4 | paired | -0.00944 | -0.00710 |
| 8 | exhaustive_selection | 4 | paired | -0.00944 | -0.00710 |
| 8 | forward_selection | 4 | paired | -0.00944 | -0.00710 |
| 8 | learned_weights | 4 | paired | -0.00339 | -0.00284 |
| 8 | stacking | 4 | paired | -0.00258 | +0.00213 |
| 8 | threshold | 4 | paired | -0.00944 | -0.00710 |
| 8 | top_k | 4 | paired | -0.00944 | -0.00710 |
| 9 | – | 6 | paired | -0.00639 | -0.00781 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00530 | -0.00520 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03108 | -0.00568 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00530 | -0.00520 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00156 | +0.00142 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00061 | +0.00331 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00530 | -0.00520 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00530 | -0.00520 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00530 | -0.00520 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00389 | +0.00237 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00331 | -0.00426 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00331 | -0.00426 |
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00331 | -0.00426 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00156 | +0.00142 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7501 | 0.0670 | – | – | – |
| 2 | – | – | 1.3239 | – | backward_elimination 0.0693, best_party 0.0751, cost_aware 0.0599, diversity_selection 0.0551, dynamic_selection 0.2375, equal_weights 0.2047, exhaustive_selection 0.1794, forward_selection 0.0718, learned_weights 0.0899, stacking 0.0973, threshold 0.1111, top_k 0.0520 | 5025792 | – |
| 3 | – | – | 0.1095 | 0.0435 | – | 86016 | – |
| 4 | – | – | 0.6165 | 0.0812 | – | – | – |
| 5 | – | – | 0.1267 | 0.0468 | – | 32768 | – |
| 6 | – | – | 0.5393 | 0.0690 | – | – | – |
| 7 | – | – | 1.3754 | – | backward_elimination 0.0512, best_party 0.0421, cost_aware 0.0979, diversity_selection 0.0480, dynamic_selection 0.1624, equal_weights 0.1241, exhaustive_selection 0.0583, forward_selection 0.0611, learned_weights 0.0789, stacking 0.1170, threshold 0.1063, top_k 0.0493 | 4956160 | – |
| 8 | – | – | 1.4200 | – | backward_elimination 0.1121, best_party 0.0562, cost_aware 0.0611, diversity_selection 0.1077, dynamic_selection 0.1096, equal_weights 0.0946, exhaustive_selection 0.1342, forward_selection 0.1024, learned_weights 0.0969, stacking 0.1328, threshold 0.1289, top_k 0.1048 | 6119424 | – |
| 9 | – | – | 0.1615 | 0.0426 | – | 49152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
