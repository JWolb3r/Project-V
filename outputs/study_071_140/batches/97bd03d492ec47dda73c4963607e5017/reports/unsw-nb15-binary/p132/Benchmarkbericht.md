# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89520 | 0.90315 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89030 | 0.89834 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89030 | 0.89834 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89520 | 0.90315 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89723 | 0.90559 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89749 | 0.90569 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89520 | 0.90315 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89520 | 0.90315 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89096 | 0.89897 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89807 | 0.90609 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89749 | 0.90569 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89520 | 0.90315 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89340 | 0.90167 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88633 | 0.89471 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88633 | 0.89471 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89340 | 0.90167 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89825 | 0.90673 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90044 | 0.90873 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89340 | 0.90167 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89340 | 0.90167 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88641 | 0.89478 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89666 | 0.90499 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90044 | 0.90873 |
| 3 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89340 | 0.90167 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86158 | 0.87042 |
| 6 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 7 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89696 | 0.90565 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89584 | 0.90402 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86158 | 0.87042 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.86158 | 0.87042 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89584 | 0.90402 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89772 | 0.90595 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90045 | 0.90845 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89584 | 0.90402 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89584 | 0.90402 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89610 | 0.90434 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90391 | 0.91205 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.90045 | 0.90845 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89604 | 0.90432 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88633 | 0.89471 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00438 | +0.00419 |
| 2 | best_party | 1 | paired | -0.00052 | -0.00063 |
| 2 | cost_aware | 1 | paired | -0.00052 | -0.00063 |
| 2 | diversity_selection | 1 | paired | +0.00438 | +0.00419 |
| 2 | dynamic_selection | 1 | paired | +0.00642 | +0.00663 |
| 2 | equal_weights | 1 | paired | +0.00667 | +0.00672 |
| 2 | exhaustive_selection | 1 | paired | +0.00438 | +0.00419 |
| 2 | forward_selection | 1 | paired | +0.00438 | +0.00419 |
| 2 | learned_weights | 1 | paired | +0.00014 | +0.00001 |
| 2 | stacking | 1 | paired | +0.00725 | +0.00712 |
| 2 | threshold | 1 | paired | +0.00667 | +0.00672 |
| 2 | top_k | 1 | paired | +0.00438 | +0.00419 |
| 3 | backward_elimination | 6 | paired | +0.00345 | +0.00350 |
| 3 | best_party | 6 | paired | -0.00361 | -0.00346 |
| 3 | cost_aware | 6 | paired | -0.00361 | -0.00346 |
| 3 | diversity_selection | 6 | paired | +0.00345 | +0.00350 |
| 3 | dynamic_selection | 6 | paired | +0.00830 | +0.00857 |
| 3 | equal_weights | 6 | paired | +0.01050 | +0.01056 |
| 3 | exhaustive_selection | 6 | paired | +0.00345 | +0.00350 |
| 3 | forward_selection | 6 | paired | +0.00345 | +0.00350 |
| 3 | learned_weights | 6 | paired | -0.00353 | -0.00338 |
| 3 | stacking | 6 | paired | +0.00672 | +0.00682 |
| 3 | threshold | 6 | paired | +0.01050 | +0.01056 |
| 3 | top_k | 6 | paired | +0.00345 | +0.00350 |
| 5 | – | 4 | paired | -0.02870 | -0.02808 |
| 7 | – | 1 | paired | +0.00615 | +0.00668 |
| 8 | backward_elimination | 4 | paired | +0.00555 | +0.00552 |
| 8 | best_party | 4 | paired | -0.02870 | -0.02808 |
| 8 | cost_aware | 4 | paired | -0.02870 | -0.02808 |
| 8 | diversity_selection | 4 | paired | +0.00555 | +0.00552 |
| 8 | dynamic_selection | 4 | paired | +0.00744 | +0.00746 |
| 8 | equal_weights | 4 | paired | +0.01016 | +0.00996 |
| 8 | exhaustive_selection | 4 | paired | +0.00555 | +0.00552 |
| 8 | forward_selection | 4 | paired | +0.00555 | +0.00552 |
| 8 | learned_weights | 4 | paired | +0.00581 | +0.00585 |
| 8 | stacking | 4 | paired | +0.01363 | +0.01356 |
| 8 | threshold | 4 | paired | +0.01016 | +0.00996 |
| 8 | top_k | 4 | paired | +0.00576 | +0.00582 |
| 9 | – | 6 | paired | -0.00361 | -0.00346 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00920 | +0.00917 |
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00872 | -0.00828 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00081 | +0.00083 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01094 | -0.01072 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00446 | +0.00440 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00738 | +0.00755 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00911 | +0.00908 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00446 | +0.00440 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00446 | +0.00440 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00446 | +0.00440 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00911 | +0.00908 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01094 | -0.01072 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00453 | +0.00451 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4779 | 0.5277 | – | – | – |
| 2 | – | – | 2.2951 | – | backward_elimination 0.5040, best_party 0.2395, cost_aware 0.2335, diversity_selection 0.4956, dynamic_selection 0.9239, equal_weights 0.8765, exhaustive_selection 0.4903, forward_selection 0.5042, learned_weights 0.8961, stacking 0.9330, threshold 0.8991, top_k 0.4855 | – | – |
| 3 | – | – | 2.4761 | – | backward_elimination 0.5223, best_party 0.2306, cost_aware 0.2282, diversity_selection 0.4795, dynamic_selection 0.9182, equal_weights 0.9211, exhaustive_selection 0.4994, forward_selection 0.4798, learned_weights 0.8986, stacking 0.9955, threshold 0.9377, top_k 0.4970 | – | – |
| 4 | – | – | 2.4442 | 0.5575 | – | – | – |
| 5 | – | – | 0.0151 | 0.2775 | – | – | – |
| 6 | – | – | 2.5595 | 0.5911 | – | – | – |
| 7 | – | – | 0.0083 | 0.2962 | – | – | – |
| 8 | – | – | 2.2952 | – | backward_elimination 0.6066, best_party 0.2346, cost_aware 0.2418, diversity_selection 0.6247, dynamic_selection 0.8898, equal_weights 0.9139, exhaustive_selection 0.5976, forward_selection 0.6119, learned_weights 0.9049, stacking 0.8967, threshold 0.8921, top_k 0.5239 | – | – |
| 9 | – | – | 0.0083 | 0.2838 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
