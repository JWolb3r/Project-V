# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56676 | 0.99038 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57315 | 0.98808 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56490 | 0.98773 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55217 | 0.98418 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 3 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50073 | 0.96947 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55377 | 0.98439 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57355 | 0.98815 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52300 | 0.99019 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54678 | 0.98190 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58655 | 0.98996 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.49967 | 0.99868 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 8 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58682 | 0.98999 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.03308 | +0.00906 |
| 1 | best_party | 5 | paired | +0.03308 | +0.00906 |
| 1 | cost_aware | 5 | paired | +0.03308 | +0.00906 |
| 1 | diversity_selection | 5 | paired | +0.03308 | +0.00906 |
| 1 | dynamic_selection | 5 | paired | +0.02629 | +0.01129 |
| 1 | equal_weights | 5 | paired | +0.00625 | +0.00279 |
| 1 | exhaustive_selection | 5 | paired | +0.03308 | +0.00906 |
| 1 | forward_selection | 5 | paired | +0.03308 | +0.00906 |
| 1 | learned_weights | 5 | paired | +0.03268 | +0.00899 |
| 1 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 5 | paired | +0.00625 | +0.00279 |
| 1 | top_k | 5 | paired | +0.03308 | +0.00906 |
| 2 | backward_elimination | 7 | paired | +0.01330 | +0.00530 |
| 2 | best_party | 7 | paired | +0.01330 | +0.00530 |
| 2 | cost_aware | 7 | paired | +0.01330 | +0.00530 |
| 2 | diversity_selection | 7 | paired | +0.01330 | +0.00530 |
| 2 | dynamic_selection | 7 | paired | +0.02442 | +0.00864 |
| 2 | equal_weights | 7 | paired | +0.00625 | +0.00279 |
| 2 | exhaustive_selection | 7 | paired | +0.01330 | +0.00530 |
| 2 | forward_selection | 7 | paired | +0.01330 | +0.00530 |
| 2 | learned_weights | 7 | paired | +0.01169 | +0.00509 |
| 2 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 7 | paired | +0.00625 | +0.00279 |
| 2 | top_k | 7 | paired | +0.01330 | +0.00530 |
| 3 | – | 9 | paired | -0.03975 | -0.00962 |
| 4 | – | 7 | paired | +0.01330 | +0.00530 |
| 6 | – | 5 | paired | +0.03308 | +0.00906 |
| 8 | backward_elimination | 9 | paired | +0.04634 | +0.01090 |
| 8 | best_party | 9 | paired | +0.04634 | +0.01090 |
| 8 | cost_aware | 9 | paired | +0.04634 | +0.01090 |
| 8 | diversity_selection | 9 | paired | +0.04634 | +0.01090 |
| 8 | dynamic_selection | 9 | paired | -0.01748 | +0.01110 |
| 8 | equal_weights | 9 | paired | +0.00630 | +0.00281 |
| 8 | exhaustive_selection | 9 | paired | +0.04634 | +0.01090 |
| 8 | forward_selection | 9 | paired | +0.04634 | +0.01090 |
| 8 | learned_weights | 9 | paired | +0.04608 | +0.01087 |
| 8 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 8 | threshold | 9 | paired | +0.04634 | +0.01090 |
| 8 | top_k | 9 | paired | +0.04634 | +0.01090 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01107 | +0.01034 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03015 | +0.00832 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00221 | +0.00158 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01961 | +0.00549 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00627 | +0.00280 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5588 | – | backward_elimination 0.1513, best_party 0.1292, cost_aware 0.1446, diversity_selection 0.1354, dynamic_selection 0.2626, equal_weights 0.2150, exhaustive_selection 0.1348, forward_selection 0.1125, learned_weights 0.2683, stacking 0.2481, threshold 0.2374, top_k 0.1273 | 10203136 | – |
| 2 | – | – | 0.5849 | – | backward_elimination 0.1280, best_party 0.1797, cost_aware 0.1274, diversity_selection 0.1163, dynamic_selection 0.3061, equal_weights 0.2266, exhaustive_selection 0.1355, forward_selection 0.1230, learned_weights 0.2325, stacking 0.2447, threshold 0.2418, top_k 0.1102 | 10448896 | – |
| 3 | – | – | 0.0374 | 0.2705 | – | 11857920 | – |
| 4 | – | – | 0.0328 | 0.1882 | – | 10854400 | – |
| 5 | – | – | 0.6313 | 0.2284 | – | – | – |
| 6 | – | – | 0.0382 | 0.2888 | – | 8228864 | – |
| 7 | – | – | 0.7428 | 0.2248 | – | – | – |
| 8 | – | – | 0.5793 | – | backward_elimination 0.1279, best_party 0.1522, cost_aware 0.1297, diversity_selection 0.1109, dynamic_selection 0.3490, equal_weights 0.2367, exhaustive_selection 0.1176, forward_selection 0.1281, learned_weights 0.2547, stacking 0.2515, threshold 0.1518, top_k 0.1312 | 11247616 | – |
| 9 | – | – | 0.6554 | 0.2318 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
