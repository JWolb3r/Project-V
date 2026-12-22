# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84973 | 0.86235 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84973 | 0.86235 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87866 | 0.88991 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87479 | 0.88555 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87177 | 0.88239 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 1 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87470 | 0.88561 |
| 2 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.77911 | 0.79105 |
| 3 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86466 | 0.87670 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86466 | 0.87670 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87662 | 0.88777 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86856 | 0.87943 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87007 | 0.88064 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87011 | 0.88067 |
| 5 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82863 | 0.83848 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82863 | 0.83848 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.87269 | 0.88379 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86681 | 0.87731 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86977 | 0.88046 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 6 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.86943 | 0.87985 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84973 | 0.86235 |
| 9 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81048 | 0.82540 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00885 | +0.01047 |
| 1 | best_party | 7 | paired | -0.01611 | -0.01279 |
| 1 | cost_aware | 7 | paired | -0.01611 | -0.01279 |
| 1 | diversity_selection | 7 | paired | +0.00885 | +0.01047 |
| 1 | dynamic_selection | 7 | paired | +0.01282 | +0.01477 |
| 1 | equal_weights | 7 | paired | +0.00885 | +0.01047 |
| 1 | exhaustive_selection | 7 | paired | +0.00885 | +0.01047 |
| 1 | forward_selection | 7 | paired | +0.00885 | +0.01047 |
| 1 | learned_weights | 7 | paired | +0.00895 | +0.01041 |
| 1 | stacking | 7 | paired | +0.00593 | +0.00725 |
| 1 | threshold | 7 | paired | +0.00885 | +0.01047 |
| 1 | top_k | 7 | paired | +0.00885 | +0.01047 |
| 2 | – | 5 | paired | -0.08690 | -0.08414 |
| 4 | backward_elimination | 5 | paired | +0.00410 | +0.00548 |
| 4 | best_party | 5 | paired | -0.00135 | +0.00151 |
| 4 | cost_aware | 5 | paired | -0.00135 | +0.00151 |
| 4 | diversity_selection | 5 | paired | +0.00410 | +0.00548 |
| 4 | dynamic_selection | 5 | paired | +0.01061 | +0.01258 |
| 4 | equal_weights | 5 | paired | +0.00410 | +0.00548 |
| 4 | exhaustive_selection | 5 | paired | +0.00410 | +0.00548 |
| 4 | forward_selection | 5 | paired | +0.00410 | +0.00548 |
| 4 | learned_weights | 5 | paired | +0.00255 | +0.00424 |
| 4 | stacking | 5 | paired | +0.00406 | +0.00545 |
| 4 | threshold | 5 | paired | +0.00410 | +0.00548 |
| 4 | top_k | 5 | paired | +0.00410 | +0.00548 |
| 6 | backward_elimination | 3 | paired | +0.00325 | +0.00446 |
| 6 | best_party | 3 | paired | -0.03755 | -0.03691 |
| 6 | cost_aware | 3 | paired | -0.03755 | -0.03691 |
| 6 | diversity_selection | 3 | paired | +0.00325 | +0.00446 |
| 6 | dynamic_selection | 3 | paired | +0.00651 | +0.00840 |
| 6 | equal_weights | 3 | paired | +0.00325 | +0.00446 |
| 6 | exhaustive_selection | 3 | paired | +0.00325 | +0.00446 |
| 6 | forward_selection | 3 | paired | +0.00325 | +0.00446 |
| 6 | learned_weights | 3 | paired | +0.00063 | +0.00192 |
| 6 | stacking | 3 | paired | +0.00359 | +0.00506 |
| 6 | threshold | 3 | paired | +0.00325 | +0.00446 |
| 6 | top_k | 3 | paired | +0.00325 | +0.00446 |
| 8 | – | 7 | paired | -0.01611 | -0.01279 |
| 9 | – | 3 | paired | -0.05570 | -0.04999 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00453 | +0.00592 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05290 | -0.04898 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01834 | -0.01606 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01834 | -0.01606 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00998 | +0.01192 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00540 | +0.00680 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00404 | +0.00552 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2265 | – | backward_elimination 0.4749, best_party 0.1337, cost_aware 0.1428, diversity_selection 0.5105, dynamic_selection 0.4076, equal_weights 0.4385, exhaustive_selection 0.4773, forward_selection 0.4005, learned_weights 0.4338, stacking 0.4077, threshold 0.3829, top_k 0.3943 | – | – |
| 2 | – | – | 0.0089 | 0.4061 | – | – | – |
| 3 | – | – | 7.5099 | 0.4368 | – | – | – |
| 4 | – | – | 1.9258 | – | backward_elimination 0.3828, best_party 0.1274, cost_aware 0.1245, diversity_selection 0.4233, dynamic_selection 0.4166, equal_weights 0.4661, exhaustive_selection 0.4049, forward_selection 0.3695, learned_weights 0.3612, stacking 0.3635, threshold 0.3929, top_k 0.4177 | – | – |
| 5 | – | – | 6.3530 | 0.4788 | – | – | – |
| 6 | – | – | 1.9894 | – | backward_elimination 0.4395, best_party 0.3118, cost_aware 0.2429, diversity_selection 0.3765, dynamic_selection 0.3944, equal_weights 0.4136, exhaustive_selection 0.3675, forward_selection 0.3801, learned_weights 0.3854, stacking 0.3962, threshold 0.4038, top_k 0.3908 | – | – |
| 7 | – | – | 10.7171 | 0.4115 | – | – | – |
| 8 | – | – | 0.0092 | 0.2041 | – | – | – |
| 9 | – | – | 0.0111 | 0.2009 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
