# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 2 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 3 | scania-aps-failure | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76569 | 0.98369 |
| 4 | scania-aps-failure | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76908 | 0.98381 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75915 | 0.98425 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79155 | 0.98544 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82452 | 0.98687 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82954 | 0.98725 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80400 | 0.98600 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81116 | 0.98638 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74294 | 0.98362 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78843 | 0.98550 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80915 | 0.98644 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81989 | 0.98687 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78843 | 0.98550 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82345 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77393 | 0.98413 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78260 | 0.98481 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77144 | 0.98381 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77144 | 0.98381 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78439 | 0.98494 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74535 | 0.98356 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77929 | 0.98469 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78439 | 0.98494 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78439 | 0.98494 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78109 | 0.98481 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.80285 | 0.98556 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.77929 | 0.98469 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78439 | 0.98494 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.07988 | -0.00469 |
| 4 | – | 1 | paired | -0.07894 | -0.00488 |
| 5 | backward_elimination | 6 | paired | -0.01744 | -0.00119 |
| 5 | best_party | 6 | paired | -0.01074 | -0.00106 |
| 5 | cost_aware | 6 | paired | -0.01744 | -0.00119 |
| 5 | diversity_selection | 6 | paired | -0.01744 | -0.00119 |
| 5 | dynamic_selection | 6 | paired | -0.08164 | -0.00394 |
| 5 | equal_weights | 6 | paired | -0.04924 | -0.00275 |
| 5 | exhaustive_selection | 6 | paired | -0.01744 | -0.00119 |
| 5 | forward_selection | 6 | paired | -0.01744 | -0.00119 |
| 5 | learned_weights | 6 | paired | -0.01627 | -0.00131 |
| 5 | stacking | 6 | paired | -0.01125 | -0.00094 |
| 5 | threshold | 6 | paired | -0.03680 | -0.00219 |
| 5 | top_k | 6 | paired | -0.02964 | -0.00181 |
| 7 | backward_elimination | 1 | paired | -0.02457 | -0.00206 |
| 7 | best_party | 1 | paired | -0.02457 | -0.00206 |
| 7 | cost_aware | 1 | paired | -0.02457 | -0.00206 |
| 7 | diversity_selection | 1 | paired | -0.02457 | -0.00206 |
| 7 | dynamic_selection | 1 | paired | -0.10508 | -0.00506 |
| 7 | equal_weights | 1 | paired | -0.05960 | -0.00319 |
| 7 | exhaustive_selection | 1 | paired | -0.02457 | -0.00206 |
| 7 | forward_selection | 1 | paired | -0.02457 | -0.00206 |
| 7 | learned_weights | 1 | paired | -0.03887 | -0.00225 |
| 7 | stacking | 1 | paired | -0.02813 | -0.00181 |
| 7 | threshold | 1 | paired | -0.05960 | -0.00319 |
| 7 | top_k | 1 | paired | -0.02457 | -0.00206 |
| 8 | – | 6 | paired | -0.06686 | -0.00406 |
| 9 | backward_elimination | 2 | paired | -0.06297 | -0.00356 |
| 9 | best_party | 2 | paired | -0.07413 | -0.00456 |
| 9 | cost_aware | 2 | paired | -0.07413 | -0.00456 |
| 9 | diversity_selection | 2 | paired | -0.06118 | -0.00344 |
| 9 | dynamic_selection | 2 | paired | -0.10023 | -0.00481 |
| 9 | equal_weights | 2 | paired | -0.06628 | -0.00369 |
| 9 | exhaustive_selection | 2 | paired | -0.06118 | -0.00344 |
| 9 | forward_selection | 2 | paired | -0.06118 | -0.00344 |
| 9 | learned_weights | 2 | paired | -0.06448 | -0.00356 |
| 9 | stacking | 2 | paired | -0.04272 | -0.00281 |
| 9 | threshold | 2 | paired | -0.06628 | -0.00369 |
| 9 | top_k | 2 | paired | -0.06118 | -0.00344 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05837 | -0.00321 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05423 | -0.00302 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03987 | -0.00238 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03648 | -0.00256 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02737 | -0.00185 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03499 | -0.00227 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07523 | -0.00454 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03846 | -0.00244 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03871 | -0.00260 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09565 | -0.00460 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 45.0307 | 0.0701 | – | – | – |
| 2 | – | – | 45.8652 | 0.0680 | – | – | – |
| 3 | – | – | 0.0072 | 0.0297 | – | – | – |
| 4 | – | – | 0.0079 | 0.0303 | – | – | – |
| 5 | – | – | 2.6768 | – | backward_elimination 0.0348, best_party 0.0172, cost_aware 0.0497, diversity_selection 0.0332, dynamic_selection 0.0816, equal_weights 0.0822, exhaustive_selection 0.0320, forward_selection 0.0341, learned_weights 0.0788, stacking 0.0785, threshold 0.0619, top_k 0.0468 | – | – |
| 6 | – | – | 41.1937 | 0.0623 | – | – | – |
| 7 | – | – | 2.2887 | – | backward_elimination 0.0164, best_party 0.0165, cost_aware 0.0164, diversity_selection 0.0161, dynamic_selection 0.0812, equal_weights 0.0800, exhaustive_selection 0.0176, forward_selection 0.0174, learned_weights 0.0845, stacking 0.0829, threshold 0.0783, top_k 0.0158 | – | – |
| 8 | – | – | 0.0069 | 0.0285 | – | – | – |
| 9 | – | – | 2.3524 | – | backward_elimination 0.0470, best_party 0.0166, cost_aware 0.0166, diversity_selection 0.0476, dynamic_selection 0.0801, equal_weights 0.0776, exhaustive_selection 0.0315, forward_selection 0.0315, learned_weights 0.0794, stacking 0.0815, threshold 0.0770, top_k 0.0317 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
