# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59915 | 0.88101 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62450 | 0.85702 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61398 | 0.86719 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65888 | 0.88123 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65888 | 0.88123 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48297 | 0.88378 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57671 | 0.88721 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65888 | 0.88123 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65888 | 0.88123 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55220 | 0.88621 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56599 | 0.88698 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59532 | 0.88311 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65888 | 0.88123 |
| 6 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54901 | 0.82141 |
| 7 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60310 | 0.88013 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57668 | 0.88201 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61064 | 0.86409 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48741 | 0.88378 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56915 | 0.88389 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56620 | 0.88146 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55235 | 0.88488 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64952 | 0.87349 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60638 | 0.86542 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48672 | 0.88422 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56991 | 0.88466 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54958 | 0.88477 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55831 | 0.88566 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.59014 | 0.88223 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64703 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.06363 | +0.03273 |
| 5 | backward_elimination | 4 | paired | -0.03828 | +0.00874 |
| 5 | best_party | 4 | paired | -0.04880 | +0.01891 |
| 5 | cost_aware | 4 | paired | -0.00390 | +0.03295 |
| 5 | diversity_selection | 4 | paired | -0.00390 | +0.03295 |
| 5 | dynamic_selection | 4 | paired | -0.17981 | +0.03550 |
| 5 | equal_weights | 4 | paired | -0.08607 | +0.03893 |
| 5 | exhaustive_selection | 4 | paired | -0.00390 | +0.03295 |
| 5 | forward_selection | 4 | paired | -0.00390 | +0.03295 |
| 5 | learned_weights | 4 | paired | -0.11058 | +0.03793 |
| 5 | stacking | 4 | paired | -0.09679 | +0.03870 |
| 5 | threshold | 4 | paired | -0.06746 | +0.03483 |
| 5 | top_k | 4 | paired | -0.00390 | +0.03295 |
| 6 | – | 1 | paired | -0.10792 | -0.02289 |
| 7 | – | 3 | paired | -0.04525 | +0.04224 |
| 8 | backward_elimination | 1 | paired | -0.08025 | +0.03771 |
| 8 | best_party | 1 | paired | -0.04628 | +0.01979 |
| 8 | cost_aware | 1 | paired | -0.00741 | +0.02919 |
| 8 | diversity_selection | 1 | paired | -0.00741 | +0.02919 |
| 8 | dynamic_selection | 1 | paired | -0.16952 | +0.03948 |
| 8 | equal_weights | 1 | paired | -0.08777 | +0.03959 |
| 8 | exhaustive_selection | 1 | paired | -0.00741 | +0.02919 |
| 8 | forward_selection | 1 | paired | -0.00741 | +0.02919 |
| 8 | learned_weights | 1 | paired | -0.09072 | +0.03716 |
| 8 | stacking | 1 | paired | -0.10458 | +0.04058 |
| 8 | threshold | 1 | paired | -0.00741 | +0.02919 |
| 8 | top_k | 1 | paired | -0.00741 | +0.02919 |
| 9 | backward_elimination | 3 | paired | -0.00132 | +0.03904 |
| 9 | best_party | 3 | paired | -0.04197 | +0.02754 |
| 9 | cost_aware | 3 | paired | -0.00132 | +0.03904 |
| 9 | diversity_selection | 3 | paired | -0.00132 | +0.03904 |
| 9 | dynamic_selection | 3 | paired | -0.16163 | +0.04633 |
| 9 | equal_weights | 3 | paired | -0.07844 | +0.04678 |
| 9 | exhaustive_selection | 3 | paired | -0.00132 | +0.03904 |
| 9 | forward_selection | 3 | paired | -0.00132 | +0.03904 |
| 9 | learned_weights | 3 | paired | -0.09877 | +0.04689 |
| 9 | stacking | 3 | paired | -0.09004 | +0.04777 |
| 9 | threshold | 3 | paired | -0.05821 | +0.04434 |
| 9 | top_k | 3 | paired | -0.00132 | +0.03904 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04436 | +0.03612 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00421 | +0.03373 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00421 | +0.03373 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07227 | +0.01736 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17032 | +0.04044 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09714 | +0.04235 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10002 | +0.04066 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00421 | +0.03373 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00421 | +0.03373 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03995 | +0.02849 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04569 | +0.02208 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08409 | +0.04176 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00421 | +0.03373 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3140 | 0.0886 | – | – | – |
| 2 | – | – | 0.0239 | 0.0300 | – | 151552 | – |
| 3 | – | – | 0.2590 | 0.1000 | – | – | – |
| 4 | – | – | 0.2540 | 0.1612 | – | – | – |
| 5 | – | – | 0.5763 | – | backward_elimination 0.0437, best_party 0.0191, cost_aware 0.0509, diversity_selection 0.0613, dynamic_selection 0.1279, equal_weights 0.1133, exhaustive_selection 0.0367, forward_selection 0.0582, learned_weights 0.1423, stacking 0.1244, threshold 0.0719, top_k 0.0591 | 5054464 | – |
| 6 | – | – | 0.0337 | 0.0762 | – | 110592 | – |
| 7 | – | – | 0.0273 | 0.0476 | – | 335872 | – |
| 8 | – | – | 0.4708 | – | backward_elimination 0.0745, best_party 0.0178, cost_aware 0.0543, diversity_selection 0.0443, dynamic_selection 0.1479, equal_weights 0.1032, exhaustive_selection 0.0485, forward_selection 0.0556, learned_weights 0.1352, stacking 0.1417, threshold 0.0607, top_k 0.0612 | 6053888 | – |
| 9 | – | – | 0.4827 | – | backward_elimination 0.0974, best_party 0.0290, cost_aware 0.0606, diversity_selection 0.0569, dynamic_selection 0.1524, equal_weights 0.1458, exhaustive_selection 0.0629, forward_selection 0.0703, learned_weights 0.0873, stacking 0.1004, threshold 0.1330, top_k 0.0480 | 5632000 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
