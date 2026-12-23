# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69880 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63579 | 0.77786 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69880 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69405 | 0.78637 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69331 | 0.78850 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69880 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68871 | 0.77644 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71041 | 0.78708 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71041 | 0.78708 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.67722 | 0.79276 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71197 | 0.79489 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70633 | 0.79702 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 5 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71716 | 0.79773 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.78708 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.78708 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63384 | 0.77928 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69403 | 0.78779 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68865 | 0.79205 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.68718 | 0.78353 |
| 7 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.69136 | 0.76863 |
| 8 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 9 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.70629 | 0.78708 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01816 | -0.01774 |
| 3 | backward_elimination | 4 | paired | -0.01816 | -0.01774 |
| 3 | best_party | 4 | paired | -0.01816 | -0.01774 |
| 3 | cost_aware | 4 | paired | -0.01816 | -0.01774 |
| 3 | diversity_selection | 4 | paired | -0.00807 | -0.00213 |
| 3 | dynamic_selection | 4 | paired | -0.07107 | -0.01632 |
| 3 | equal_weights | 4 | paired | -0.00807 | -0.00213 |
| 3 | exhaustive_selection | 4 | paired | -0.01816 | -0.01774 |
| 3 | forward_selection | 4 | paired | -0.01816 | -0.01774 |
| 3 | learned_weights | 4 | paired | -0.01281 | -0.00781 |
| 3 | stacking | 4 | paired | -0.01356 | -0.00568 |
| 3 | threshold | 4 | paired | -0.00807 | -0.00213 |
| 3 | top_k | 4 | paired | -0.01816 | -0.01774 |
| 5 | backward_elimination | 8 | paired | -0.00096 | -0.00284 |
| 5 | best_party | 8 | paired | -0.00772 | -0.01348 |
| 5 | cost_aware | 8 | paired | -0.00772 | -0.01348 |
| 5 | diversity_selection | 8 | paired | -0.00096 | -0.00284 |
| 5 | dynamic_selection | 8 | paired | -0.04091 | -0.00781 |
| 5 | equal_weights | 8 | paired | -0.00096 | -0.00284 |
| 5 | exhaustive_selection | 8 | paired | -0.00096 | -0.00284 |
| 5 | forward_selection | 8 | paired | -0.00096 | -0.00284 |
| 5 | learned_weights | 8 | paired | -0.00616 | -0.00568 |
| 5 | stacking | 8 | paired | -0.01180 | -0.00355 |
| 5 | threshold | 8 | paired | -0.00096 | -0.00284 |
| 5 | top_k | 8 | paired | -0.00096 | -0.00284 |
| 6 | backward_elimination | 1 | paired | -0.02396 | -0.00923 |
| 6 | best_party | 1 | paired | -0.00485 | -0.00568 |
| 6 | cost_aware | 1 | paired | -0.00485 | -0.00568 |
| 6 | diversity_selection | 1 | paired | -0.02396 | -0.00923 |
| 6 | dynamic_selection | 1 | paired | -0.07729 | -0.01348 |
| 6 | equal_weights | 1 | paired | -0.02396 | -0.00923 |
| 6 | exhaustive_selection | 1 | paired | -0.02396 | -0.00923 |
| 6 | forward_selection | 1 | paired | -0.02396 | -0.00923 |
| 6 | learned_weights | 1 | paired | -0.01711 | -0.00497 |
| 6 | stacking | 1 | paired | -0.02249 | -0.00071 |
| 6 | threshold | 1 | paired | -0.02396 | -0.00923 |
| 6 | top_k | 1 | paired | -0.02396 | -0.00923 |
| 7 | – | 8 | paired | -0.02677 | -0.03194 |
| 9 | – | 1 | paired | -0.00485 | -0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01595 | -0.00331 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01100 | -0.00473 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01436 | -0.00994 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01436 | -0.00994 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01203 | -0.00615 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06309 | -0.01254 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01659 | -0.01845 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01436 | -0.00994 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01024 | -0.01230 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01024 | -0.01230 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01100 | -0.00473 |
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01436 | -0.00994 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01100 | -0.00473 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6061 | 0.0670 | – | – | – |
| 2 | – | – | 0.0833 | 0.0566 | – | 204800 | – |
| 3 | – | – | 1.3011 | – | backward_elimination 0.0557, best_party 0.0365, cost_aware 0.0572, diversity_selection 0.0783, dynamic_selection 0.1126, equal_weights 0.0844, exhaustive_selection 0.0609, forward_selection 0.0733, learned_weights 0.0839, stacking 0.0982, threshold 0.1108, top_k 0.0689 | 6656000 | – |
| 4 | – | – | 0.6480 | 0.1060 | – | – | – |
| 5 | – | – | 1.3610 | – | backward_elimination 0.1178, best_party 0.0397, cost_aware 0.1042, diversity_selection 0.0908, dynamic_selection 0.0994, equal_weights 0.1373, exhaustive_selection 0.1035, forward_selection 0.1117, learned_weights 0.1105, stacking 0.1003, threshold 0.0903, top_k 0.0720 | 5156864 | – |
| 6 | – | – | 1.2325 | – | backward_elimination 0.0924, best_party 0.0593, cost_aware 0.0655, diversity_selection 0.0975, dynamic_selection 0.1035, equal_weights 0.1241, exhaustive_selection 0.1140, forward_selection 0.1011, learned_weights 0.1084, stacking 0.0933, threshold 0.0991, top_k 0.0748 | 5603328 | – |
| 7 | – | – | 0.1184 | 0.0416 | – | 49152 | – |
| 8 | – | – | 0.6762 | 0.0799 | – | – | – |
| 9 | – | – | 0.0857 | 0.0387 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
