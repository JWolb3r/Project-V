# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32595 | 0.55417 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33440 | 0.56053 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30304 | 0.56589 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32672 | 0.57540 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33226 | 0.57239 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39937 | 0.58766 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32672 | 0.57540 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30114 | 0.56205 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31772 | 0.56890 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34638 | 0.57780 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40314 | 0.58896 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37186 | 0.57717 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29997 | 0.56374 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32074 | 0.57125 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34728 | 0.57899 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39606 | 0.58842 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 5 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36506 | 0.57243 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 7 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36318 | 0.57456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.07006 | -0.03603 |
| 2 | – | 6 | paired | -0.06113 | -0.02823 |
| 3 | backward_elimination | 7 | paired | -0.03058 | -0.01773 |
| 3 | best_party | 7 | paired | -0.03058 | -0.01773 |
| 3 | cost_aware | 7 | paired | -0.03058 | -0.01773 |
| 3 | diversity_selection | 7 | paired | -0.03058 | -0.01773 |
| 3 | dynamic_selection | 7 | paired | -0.09071 | -0.02641 |
| 3 | equal_weights | 7 | paired | -0.06703 | -0.01690 |
| 3 | exhaustive_selection | 7 | paired | -0.03058 | -0.01773 |
| 3 | forward_selection | 7 | paired | -0.03058 | -0.01773 |
| 3 | learned_weights | 7 | paired | -0.06150 | -0.01990 |
| 3 | stacking | 7 | paired | +0.00561 | -0.00463 |
| 3 | threshold | 7 | paired | -0.06703 | -0.01690 |
| 3 | top_k | 7 | paired | -0.03058 | -0.01773 |
| 4 | backward_elimination | 6 | paired | -0.02366 | -0.01160 |
| 4 | best_party | 6 | paired | -0.02366 | -0.01160 |
| 4 | cost_aware | 6 | paired | -0.02366 | -0.01160 |
| 4 | diversity_selection | 6 | paired | -0.02366 | -0.01160 |
| 4 | dynamic_selection | 6 | paired | -0.09439 | -0.02672 |
| 4 | equal_weights | 6 | paired | -0.07780 | -0.01987 |
| 4 | exhaustive_selection | 6 | paired | -0.02366 | -0.01160 |
| 4 | forward_selection | 6 | paired | -0.02366 | -0.01160 |
| 4 | learned_weights | 6 | paired | -0.04915 | -0.01096 |
| 4 | stacking | 6 | paired | +0.00762 | +0.00020 |
| 4 | threshold | 6 | paired | -0.02366 | -0.01160 |
| 4 | top_k | 6 | paired | -0.02366 | -0.01160 |
| 5 | backward_elimination | 8 | paired | -0.03096 | -0.01777 |
| 5 | best_party | 8 | paired | -0.03096 | -0.01777 |
| 5 | cost_aware | 8 | paired | -0.03096 | -0.01777 |
| 5 | diversity_selection | 8 | paired | -0.03096 | -0.01777 |
| 5 | dynamic_selection | 8 | paired | -0.09604 | -0.02645 |
| 5 | equal_weights | 8 | paired | -0.07527 | -0.01895 |
| 5 | exhaustive_selection | 8 | paired | -0.03096 | -0.01777 |
| 5 | forward_selection | 8 | paired | -0.03096 | -0.01777 |
| 5 | learned_weights | 8 | paired | -0.04873 | -0.01120 |
| 5 | stacking | 8 | paired | +0.00005 | -0.00178 |
| 5 | threshold | 8 | paired | -0.03096 | -0.01777 |
| 5 | top_k | 8 | paired | -0.03096 | -0.01777 |
| 9 | – | 7 | paired | -0.03058 | -0.01773 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07337 | -0.01857 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05313 | -0.01402 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05392 | -0.02733 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00442 | -0.00207 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09371 | -0.02653 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04055 | -0.01542 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02840 | -0.01570 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0125 | 0.1674 | – | – | – |
| 2 | – | – | 0.0115 | 0.1550 | – | – | – |
| 3 | – | – | 12.0796 | – | backward_elimination 0.1626, best_party 0.1523, cost_aware 0.1622, diversity_selection 0.1345, dynamic_selection 0.4007, equal_weights 0.3882, exhaustive_selection 0.1347, forward_selection 0.1303, learned_weights 0.4274, stacking 0.3785, threshold 0.4183, top_k 0.1614 | – | – |
| 4 | – | – | 11.6908 | – | backward_elimination 0.1602, best_party 0.1828, cost_aware 0.1538, diversity_selection 0.1537, dynamic_selection 0.4057, equal_weights 0.3815, exhaustive_selection 0.1261, forward_selection 0.1231, learned_weights 0.3724, stacking 0.3645, threshold 0.1149, top_k 0.1279 | – | – |
| 5 | – | – | 11.7529 | – | backward_elimination 0.1325, best_party 0.1365, cost_aware 0.1282, diversity_selection 0.1380, dynamic_selection 0.4359, equal_weights 0.3808, exhaustive_selection 0.1480, forward_selection 0.1391, learned_weights 0.3786, stacking 0.3998, threshold 0.1323, top_k 0.1364 | – | – |
| 6 | – | – | 12.6998 | 0.2715 | – | – | – |
| 7 | – | – | 13.1087 | 0.3279 | – | – | – |
| 8 | – | – | 12.9481 | 0.2897 | – | – | – |
| 9 | – | – | 0.0146 | 0.1746 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
