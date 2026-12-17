# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71010 | 0.79489 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71665 | 0.79844 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69590 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71665 | 0.79844 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72907 | 0.80625 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71175 | 0.79986 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71665 | 0.79844 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72783 | 0.80270 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71010 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71010 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67260 | 0.79063 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71620 | 0.79986 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71697 | 0.80128 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71258 | 0.79489 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66995 | 0.79063 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73004 | 0.80837 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72525 | 0.80837 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71673 | 0.79915 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72894 | 0.80554 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.01669 | +0.00994 |
| 3 | – | 4 | paired | +0.00324 | +0.00071 |
| 5 | backward_elimination | 1 | paired | +0.01669 | +0.00994 |
| 5 | best_party | 1 | paired | +0.01669 | +0.00994 |
| 5 | cost_aware | 1 | paired | +0.01669 | +0.00994 |
| 5 | diversity_selection | 1 | paired | +0.00552 | +0.00568 |
| 5 | dynamic_selection | 1 | paired | -0.01523 | +0.00142 |
| 5 | equal_weights | 1 | paired | +0.00552 | +0.00568 |
| 5 | exhaustive_selection | 1 | paired | +0.01669 | +0.00994 |
| 5 | forward_selection | 1 | paired | +0.01669 | +0.00994 |
| 5 | learned_weights | 1 | paired | +0.01794 | +0.01348 |
| 5 | stacking | 1 | paired | +0.00062 | +0.00710 |
| 5 | threshold | 1 | paired | +0.00552 | +0.00568 |
| 5 | top_k | 1 | paired | +0.01669 | +0.00994 |
| 7 | – | 6 | paired | +0.01081 | +0.00497 |
| 8 | backward_elimination | 4 | paired | +0.00572 | +0.00071 |
| 8 | best_party | 4 | paired | +0.00324 | +0.00071 |
| 8 | cost_aware | 4 | paired | +0.00324 | +0.00071 |
| 8 | diversity_selection | 4 | paired | +0.00572 | +0.00071 |
| 8 | dynamic_selection | 4 | paired | -0.03426 | -0.00355 |
| 8 | equal_weights | 4 | paired | +0.00572 | +0.00071 |
| 8 | exhaustive_selection | 4 | paired | +0.00572 | +0.00071 |
| 8 | forward_selection | 4 | paired | +0.00572 | +0.00071 |
| 8 | learned_weights | 4 | paired | +0.00934 | +0.00568 |
| 8 | stacking | 4 | paired | +0.01011 | +0.00710 |
| 8 | threshold | 4 | paired | +0.00572 | +0.00071 |
| 8 | top_k | 4 | paired | +0.00572 | +0.00071 |
| 9 | backward_elimination | 6 | paired | +0.01081 | +0.00497 |
| 9 | best_party | 6 | paired | +0.01081 | +0.00497 |
| 9 | cost_aware | 6 | paired | +0.01081 | +0.00497 |
| 9 | diversity_selection | 6 | paired | +0.01081 | +0.00497 |
| 9 | dynamic_selection | 6 | paired | -0.04818 | -0.00994 |
| 9 | equal_weights | 6 | paired | -0.00139 | -0.00142 |
| 9 | exhaustive_selection | 6 | paired | +0.01081 | +0.00497 |
| 9 | forward_selection | 6 | paired | +0.01081 | +0.00497 |
| 9 | learned_weights | 6 | paired | +0.01191 | +0.00781 |
| 9 | stacking | 6 | paired | +0.00713 | +0.00781 |
| 9 | threshold | 6 | paired | -0.00139 | -0.00142 |
| 9 | top_k | 6 | paired | +0.01081 | +0.00497 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00328 | +0.00166 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00328 | +0.00166 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00735 | +0.00379 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03256 | -0.00402 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01108 | +0.00520 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00595 | +0.00733 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01025 | +0.00520 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01025 | +0.00520 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01025 | +0.00520 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01108 | +0.00520 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01108 | +0.00520 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01306 | +0.00899 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01108 | +0.00520 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7439 | 0.1618 | – | – | – |
| 2 | – | – | 0.0920 | 0.0556 | – | 151552 | – |
| 3 | – | – | 0.1408 | 0.0647 | – | 135168 | – |
| 4 | – | – | 0.6422 | 0.0603 | – | – | – |
| 5 | – | – | 1.1978 | – | backward_elimination 0.0490, best_party 0.0513, cost_aware 0.0489, diversity_selection 0.0889, dynamic_selection 0.0964, equal_weights 0.0991, exhaustive_selection 0.0493, forward_selection 0.0496, learned_weights 0.1128, stacking 0.1081, threshold 0.1046, top_k 0.0564 | 5476352 | – |
| 6 | – | – | 0.5946 | 0.0868 | – | – | – |
| 7 | – | – | 0.1421 | 0.1109 | – | 24576 | – |
| 8 | – | – | 1.5305 | – | backward_elimination 0.1006, best_party 0.0510, cost_aware 0.0474, diversity_selection 0.0929, dynamic_selection 0.1127, equal_weights 0.1089, exhaustive_selection 0.0959, forward_selection 0.0982, learned_weights 0.0904, stacking 0.0929, threshold 0.0893, top_k 0.0861 | 6639616 | – |
| 9 | – | – | 1.3212 | – | backward_elimination 0.0562, best_party 0.0417, cost_aware 0.0543, diversity_selection 0.0454, dynamic_selection 0.0963, equal_weights 0.0865, exhaustive_selection 0.0470, forward_selection 0.0574, learned_weights 0.0798, stacking 0.1246, threshold 0.1048, top_k 0.0453 | 5713920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
