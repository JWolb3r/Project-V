# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.75915 | 0.98425 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.79155 | 0.98544 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82452 | 0.98687 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82954 | 0.98725 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80400 | 0.98600 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81116 | 0.98638 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77393 | 0.98413 |
| 5 | scania-aps-failure | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76569 | 0.98369 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74294 | 0.98362 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78843 | 0.98550 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80915 | 0.98644 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.81989 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78843 | 0.98550 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.82345 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78260 | 0.98481 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77144 | 0.98381 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77144 | 0.98381 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78439 | 0.98494 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74535 | 0.98356 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77929 | 0.98469 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78439 | 0.98494 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78439 | 0.98494 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78109 | 0.98481 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.80285 | 0.98556 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.77929 | 0.98469 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.78439 | 0.98494 |
| 9 | scania-aps-failure | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.76908 | 0.98381 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.01744 | -0.00119 |
| 2 | best_party | 7 | paired | -0.01074 | -0.00106 |
| 2 | cost_aware | 7 | paired | -0.01744 | -0.00119 |
| 2 | diversity_selection | 7 | paired | -0.01744 | -0.00119 |
| 2 | dynamic_selection | 7 | paired | -0.08164 | -0.00394 |
| 2 | equal_weights | 7 | paired | -0.04924 | -0.00275 |
| 2 | exhaustive_selection | 7 | paired | -0.01744 | -0.00119 |
| 2 | forward_selection | 7 | paired | -0.01744 | -0.00119 |
| 2 | learned_weights | 7 | paired | -0.01627 | -0.00131 |
| 2 | stacking | 7 | paired | -0.01125 | -0.00094 |
| 2 | threshold | 7 | paired | -0.03680 | -0.00219 |
| 2 | top_k | 7 | paired | -0.02964 | -0.00181 |
| 4 | – | 7 | paired | -0.06686 | -0.00406 |
| 5 | – | 3 | paired | -0.07988 | -0.00469 |
| 6 | backward_elimination | 1 | paired | -0.02457 | -0.00206 |
| 6 | best_party | 1 | paired | -0.02457 | -0.00206 |
| 6 | cost_aware | 1 | paired | -0.02457 | -0.00206 |
| 6 | diversity_selection | 1 | paired | -0.02457 | -0.00206 |
| 6 | dynamic_selection | 1 | paired | -0.10508 | -0.00506 |
| 6 | equal_weights | 1 | paired | -0.05960 | -0.00319 |
| 6 | exhaustive_selection | 1 | paired | -0.02457 | -0.00206 |
| 6 | forward_selection | 1 | paired | -0.02457 | -0.00206 |
| 6 | learned_weights | 1 | paired | -0.03887 | -0.00225 |
| 6 | stacking | 1 | paired | -0.02813 | -0.00181 |
| 6 | threshold | 1 | paired | -0.05960 | -0.00319 |
| 6 | top_k | 1 | paired | -0.02457 | -0.00206 |
| 8 | backward_elimination | 3 | paired | -0.06297 | -0.00356 |
| 8 | best_party | 3 | paired | -0.07413 | -0.00456 |
| 8 | cost_aware | 3 | paired | -0.07413 | -0.00456 |
| 8 | diversity_selection | 3 | paired | -0.06118 | -0.00344 |
| 8 | dynamic_selection | 3 | paired | -0.10023 | -0.00481 |
| 8 | equal_weights | 3 | paired | -0.06628 | -0.00369 |
| 8 | exhaustive_selection | 3 | paired | -0.06118 | -0.00344 |
| 8 | forward_selection | 3 | paired | -0.06118 | -0.00344 |
| 8 | learned_weights | 3 | paired | -0.06448 | -0.00356 |
| 8 | stacking | 3 | paired | -0.04272 | -0.00281 |
| 8 | threshold | 3 | paired | -0.06628 | -0.00369 |
| 8 | top_k | 3 | paired | -0.06118 | -0.00344 |
| 9 | – | 1 | paired | -0.07894 | -0.00488 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03648 | -0.00256 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03987 | -0.00238 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02737 | -0.00185 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03871 | -0.00260 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05837 | -0.00321 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03846 | -0.00244 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09565 | -0.00460 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07523 | -0.00454 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03440 | -0.00223 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03499 | -0.00227 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05423 | -0.00302 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 44.9044 | 0.0701 | – | – | – |
| 2 | – | – | 2.6329 | – | backward_elimination 0.0343, best_party 0.0171, cost_aware 0.0338, diversity_selection 0.0315, dynamic_selection 0.0803, equal_weights 0.0804, exhaustive_selection 0.0334, forward_selection 0.0332, learned_weights 0.0820, stacking 0.0781, threshold 0.0650, top_k 0.0474 | – | – |
| 3 | – | – | 45.7293 | 0.0701 | – | – | – |
| 4 | – | – | 0.0069 | 0.0273 | – | – | – |
| 5 | – | – | 0.0073 | 0.0296 | – | – | – |
| 6 | – | – | 2.2124 | – | backward_elimination 0.0167, best_party 0.0165, cost_aware 0.0168, diversity_selection 0.0159, dynamic_selection 0.0944, equal_weights 0.0776, exhaustive_selection 0.0166, forward_selection 0.0156, learned_weights 0.0777, stacking 0.0783, threshold 0.0822, top_k 0.0168 | – | – |
| 7 | – | – | 41.0637 | 0.0646 | – | – | – |
| 8 | – | – | 2.3067 | – | backward_elimination 0.0512, best_party 0.0164, cost_aware 0.0169, diversity_selection 0.0313, dynamic_selection 0.0792, equal_weights 0.0775, exhaustive_selection 0.0307, forward_selection 0.0319, learned_weights 0.0776, stacking 0.0774, threshold 0.0771, top_k 0.0314 | – | – |
| 9 | – | – | 0.0068 | 0.0268 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
