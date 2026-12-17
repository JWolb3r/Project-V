# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39656 | 0.47374 |
| 3 | otto-group | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.48621 | 0.63098 |
| 3 | otto-group | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.44792 | 0.52642 |
| 3 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53659 | 0.67041 |
| 3 | otto-group | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 3 | otto-group | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46693 | 0.53806 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.38287 | 0.47253 |
| 6 | otto-group | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39656 | 0.47374 |
| 7 | otto-group | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39780 | 0.47972 |
| 7 | otto-group | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47880 | 0.63356 |
| 7 | otto-group | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 7 | otto-group | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42961 | 0.51794 |
| 7 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53908 | 0.67195 |
| 7 | otto-group | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.41624 | 0.47002 |
| 7 | otto-group | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45583 | 0.54307 |
| 8 | otto-group | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42334 | 0.52634 |
| 8 | otto-group | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47864 | 0.62702 |
| 8 | otto-group | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 8 | otto-group | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.45780 | 0.54000 |
| 8 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54935 | 0.67081 |
| 8 | otto-group | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42334 | 0.52634 |
| 8 | otto-group | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47878 | 0.55260 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.39780 | 0.47972 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 2 | paired | -0.06405 | -0.07547 |
| 3 | best_party | 2 | paired | -0.13442 | -0.13979 |
| 3 | cost_aware | 2 | paired | -0.06405 | -0.07547 |
| 3 | diversity_selection | 2 | paired | -0.06405 | -0.07547 |
| 3 | dynamic_selection | 2 | paired | -0.04477 | +0.01745 |
| 3 | equal_weights | 2 | paired | -0.06405 | -0.07547 |
| 3 | exhaustive_selection | 2 | paired | -0.06405 | -0.07547 |
| 3 | forward_selection | 2 | paired | -0.06405 | -0.07547 |
| 3 | learned_weights | 2 | paired | -0.08306 | -0.08710 |
| 3 | stacking | 2 | paired | +0.00561 | +0.05688 |
| 3 | threshold | 2 | paired | -0.06405 | -0.07547 |
| 3 | top_k | 2 | paired | -0.06405 | -0.07547 |
| 5 | – | 4 | paired | -0.15544 | -0.14463 |
| 6 | – | 2 | paired | -0.13442 | -0.13979 |
| 7 | backward_elimination | 1 | paired | -0.07647 | -0.06997 |
| 7 | best_party | 1 | paired | -0.13449 | -0.13332 |
| 7 | cost_aware | 1 | paired | -0.07647 | -0.06997 |
| 7 | diversity_selection | 1 | paired | -0.07647 | -0.06997 |
| 7 | dynamic_selection | 1 | paired | -0.05349 | +0.02052 |
| 7 | equal_weights | 1 | paired | -0.07647 | -0.06997 |
| 7 | exhaustive_selection | 1 | paired | -0.07647 | -0.06997 |
| 7 | forward_selection | 1 | paired | -0.07647 | -0.06997 |
| 7 | learned_weights | 1 | paired | -0.10268 | -0.09510 |
| 7 | stacking | 1 | paired | +0.00679 | +0.05890 |
| 7 | threshold | 1 | paired | -0.11605 | -0.14302 |
| 7 | top_k | 1 | paired | -0.07647 | -0.06997 |
| 8 | backward_elimination | 4 | paired | -0.05954 | -0.06456 |
| 8 | best_party | 4 | paired | -0.11497 | -0.09082 |
| 8 | cost_aware | 4 | paired | -0.05954 | -0.06456 |
| 8 | diversity_selection | 4 | paired | -0.05954 | -0.06456 |
| 8 | dynamic_selection | 4 | paired | -0.05967 | +0.00986 |
| 8 | equal_weights | 4 | paired | -0.05954 | -0.06456 |
| 8 | exhaustive_selection | 4 | paired | -0.05954 | -0.06456 |
| 8 | forward_selection | 4 | paired | -0.05954 | -0.06456 |
| 8 | learned_weights | 4 | paired | -0.08051 | -0.07717 |
| 8 | stacking | 4 | paired | +0.01103 | +0.05365 |
| 8 | threshold | 4 | paired | -0.11497 | -0.09082 |
| 8 | top_k | 4 | paired | -0.05954 | -0.06456 |
| 9 | – | 1 | paired | -0.13449 | -0.13332 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00781 | +0.05648 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12796 | -0.12131 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09836 | -0.10310 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14145 | -0.13925 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06669 | -0.07000 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08875 | -0.08646 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05265 | +0.01594 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6537 | 0.3055 | – | – | – |
| 2 | – | – | 0.5961 | 0.3506 | – | – | – |
| 3 | – | – | 0.5706 | – | backward_elimination 0.3326, best_party 0.1220, cost_aware 0.2752, diversity_selection 0.2800, dynamic_selection 0.3136, equal_weights 0.4123, exhaustive_selection 0.3570, forward_selection 0.3303, learned_weights 0.3681, stacking 0.4684, threshold 0.4118, top_k 0.3814 | 13242368 | – |
| 4 | – | – | 0.5158 | 0.4087 | – | – | – |
| 5 | – | – | 0.0382 | 0.1318 | – | 2076672 | – |
| 6 | – | – | 0.0356 | 0.1596 | – | 3690496 | – |
| 7 | – | – | 0.6035 | – | backward_elimination 0.2924, best_party 0.1038, cost_aware 0.2865, diversity_selection 0.3252, dynamic_selection 0.3460, equal_weights 0.3445, exhaustive_selection 0.2659, forward_selection 0.2690, learned_weights 0.2674, stacking 0.2944, threshold 0.2051, top_k 0.3065 | 12574720 | – |
| 8 | – | – | 0.5654 | – | backward_elimination 0.4511, best_party 0.1218, cost_aware 0.2764, diversity_selection 0.3867, dynamic_selection 0.4100, equal_weights 0.3763, exhaustive_selection 0.4000, forward_selection 0.3100, learned_weights 0.4916, stacking 0.3813, threshold 0.1217, top_k 0.3298 | 11665408 | – |
| 9 | – | – | 0.0339 | 0.1991 | – | 2719744 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
