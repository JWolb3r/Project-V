# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49229 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51613 | 0.88588 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51613 | 0.88588 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.54724 | 0.88599 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52629 | 0.88599 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |
| 3 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56825 | 0.86420 |
| 4 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52484 | 0.88610 |
| 6 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56994 | 0.88842 |
| 6 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 6 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57340 | 0.88875 |
| 6 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.57363 | 0.88776 |
| 6 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.56994 | 0.88842 |
| 6 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59389 | 0.87338 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.49039 | 0.88455 |
| 8 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.51397 | 0.88499 |
| 8 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 8 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.52331 | 0.88610 |
| 8 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.55046 | 0.88654 |
| 8 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.53013 | 0.88610 |
| 8 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.60739 | 0.88477 |
| 9 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.59829 | 0.88345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01655 | -0.00144 |
| 2 | best_party | 1 | paired | -0.01655 | -0.00144 |
| 2 | cost_aware | 1 | paired | -0.01655 | -0.00144 |
| 2 | diversity_selection | 1 | paired | -0.01655 | -0.00144 |
| 2 | dynamic_selection | 1 | paired | -0.12254 | +0.00000 |
| 2 | equal_weights | 1 | paired | -0.09871 | +0.00100 |
| 2 | exhaustive_selection | 1 | paired | -0.01655 | -0.00144 |
| 2 | forward_selection | 1 | paired | -0.01655 | -0.00144 |
| 2 | learned_weights | 1 | paired | -0.09871 | +0.00100 |
| 2 | stacking | 1 | paired | -0.06759 | +0.00111 |
| 2 | threshold | 1 | paired | -0.08854 | +0.00111 |
| 2 | top_k | 1 | paired | -0.01655 | -0.00144 |
| 3 | – | 5 | paired | -0.05814 | -0.02289 |
| 4 | – | 7 | paired | -0.00652 | -0.00177 |
| 6 | backward_elimination | 5 | paired | -0.03251 | -0.01371 |
| 6 | best_party | 5 | paired | -0.03251 | -0.01371 |
| 6 | cost_aware | 5 | paired | -0.03251 | -0.01371 |
| 6 | diversity_selection | 5 | paired | -0.03251 | -0.01371 |
| 6 | dynamic_selection | 5 | paired | -0.10155 | -0.00100 |
| 6 | equal_weights | 5 | paired | -0.05646 | +0.00133 |
| 6 | exhaustive_selection | 5 | paired | -0.03251 | -0.01371 |
| 6 | forward_selection | 5 | paired | -0.03251 | -0.01371 |
| 6 | learned_weights | 5 | paired | -0.05299 | +0.00166 |
| 6 | stacking | 5 | paired | -0.05277 | +0.00066 |
| 6 | threshold | 5 | paired | -0.05646 | +0.00133 |
| 6 | top_k | 5 | paired | -0.03251 | -0.01371 |
| 8 | backward_elimination | 7 | paired | -0.00652 | -0.00177 |
| 8 | best_party | 7 | paired | -0.00652 | -0.00177 |
| 8 | cost_aware | 7 | paired | -0.00652 | -0.00177 |
| 8 | diversity_selection | 7 | paired | -0.00652 | -0.00177 |
| 8 | dynamic_selection | 7 | paired | -0.12352 | -0.00199 |
| 8 | equal_weights | 7 | paired | -0.09994 | -0.00155 |
| 8 | exhaustive_selection | 7 | paired | -0.00652 | -0.00177 |
| 8 | forward_selection | 7 | paired | -0.00652 | -0.00177 |
| 8 | learned_weights | 7 | paired | -0.09060 | -0.00044 |
| 8 | stacking | 7 | paired | -0.06345 | +0.00000 |
| 8 | threshold | 7 | paired | -0.08378 | -0.00044 |
| 8 | top_k | 7 | paired | -0.00652 | -0.00177 |
| 9 | – | 1 | paired | -0.01655 | -0.00144 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.07626 | +0.00066 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.11587 | -0.00100 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08077 | +0.00074 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08504 | +0.00026 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02707 | -0.00870 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06127 | +0.00059 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01852 | -0.00564 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1721 | 1.3946 | – | – | – |
| 2 | – | – | 0.3507 | – | backward_elimination 0.1220, best_party 0.1215, cost_aware 0.1134, diversity_selection 0.1094, dynamic_selection 1.9637, equal_weights 1.9071, exhaustive_selection 0.1317, forward_selection 0.1464, learned_weights 1.9534, stacking 1.8213, threshold 1.3294, top_k 0.1285 | 6680576 | – |
| 3 | – | – | 0.0280 | 1.0656 | – | 548864 | – |
| 4 | – | – | 0.0360 | 0.1380 | – | 417792 | – |
| 5 | – | – | 0.1871 | 1.7227 | – | – | – |
| 6 | – | – | 0.2773 | – | backward_elimination 0.8033, best_party 0.9287, cost_aware 0.9468, diversity_selection 1.0608, dynamic_selection 2.1213, equal_weights 1.9907, exhaustive_selection 0.9081, forward_selection 0.9896, learned_weights 2.2195, stacking 2.1651, threshold 2.5438, top_k 0.7545 | 6545408 | – |
| 7 | – | – | 0.1507 | 1.7133 | – | – | – |
| 8 | – | – | 0.2585 | – | backward_elimination 0.1089, best_party 0.1260, cost_aware 0.1286, diversity_selection 0.1289, dynamic_selection 1.8292, equal_weights 2.1767, exhaustive_selection 0.1404, forward_selection 0.1552, learned_weights 1.8649, stacking 1.6421, threshold 0.9420, top_k 0.1012 | 5615616 | – |
| 9 | – | – | 0.0274 | 0.1086 | – | 413696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
