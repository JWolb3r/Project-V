# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41145 | 0.74210 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29945 | 0.67125 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31183 | 0.68203 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38647 | 0.73187 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41598 | 0.74875 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41145 | 0.74210 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35842 | 0.71326 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.41145 | 0.74210 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35899 | 0.72303 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.38396 | 0.72932 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34428 | 0.71150 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34428 | 0.71150 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.31915 | 0.68335 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34779 | 0.72155 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35899 | 0.72303 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34428 | 0.71150 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37970 | 0.74625 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.43884 | 0.75615 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37267 | 0.73542 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34428 | 0.71150 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30319 | 0.67171 |
| 5 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.40709 | 0.74105 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32268 | 0.68217 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34657 | 0.71245 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37784 | 0.72701 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.42656 | 0.75801 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 6 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.71525 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30496 | 0.67214 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.01701 | -0.03146 |
| 1 | best_party | 8 | paired | +0.03602 | -0.00262 |
| 1 | cost_aware | 8 | paired | -0.01701 | -0.03146 |
| 1 | diversity_selection | 8 | paired | -0.01701 | -0.03146 |
| 1 | dynamic_selection | 8 | paired | -0.07598 | -0.07347 |
| 1 | equal_weights | 8 | paired | -0.06360 | -0.06269 |
| 1 | exhaustive_selection | 8 | paired | -0.01701 | -0.03146 |
| 1 | forward_selection | 8 | paired | -0.01701 | -0.03146 |
| 1 | learned_weights | 8 | paired | +0.01104 | -0.01285 |
| 1 | stacking | 8 | paired | +0.04055 | +0.00403 |
| 1 | threshold | 8 | paired | +0.03602 | -0.00262 |
| 1 | top_k | 8 | paired | -0.01701 | -0.03146 |
| 2 | – | 8 | paired | +0.03602 | -0.00262 |
| 3 | backward_elimination | 5 | paired | -0.03133 | -0.02257 |
| 3 | best_party | 5 | paired | -0.00636 | -0.01628 |
| 3 | cost_aware | 5 | paired | -0.04604 | -0.03410 |
| 3 | diversity_selection | 5 | paired | -0.04604 | -0.03410 |
| 3 | dynamic_selection | 5 | paired | -0.07118 | -0.06224 |
| 3 | equal_weights | 5 | paired | -0.04253 | -0.02404 |
| 3 | exhaustive_selection | 5 | paired | -0.03133 | -0.02257 |
| 3 | forward_selection | 5 | paired | -0.04604 | -0.03410 |
| 3 | learned_weights | 5 | paired | -0.01062 | +0.00066 |
| 3 | stacking | 5 | paired | +0.04852 | +0.01055 |
| 3 | threshold | 5 | paired | -0.01765 | -0.01017 |
| 3 | top_k | 5 | paired | -0.04604 | -0.03410 |
| 4 | – | 9 | paired | -0.08287 | -0.07204 |
| 6 | backward_elimination | 9 | paired | -0.02998 | -0.02850 |
| 6 | best_party | 9 | paired | +0.02104 | -0.00269 |
| 6 | cost_aware | 9 | paired | -0.02998 | -0.02850 |
| 6 | diversity_selection | 9 | paired | -0.02998 | -0.02850 |
| 6 | dynamic_selection | 9 | paired | -0.06338 | -0.06157 |
| 6 | equal_weights | 9 | paired | -0.03948 | -0.03129 |
| 6 | exhaustive_selection | 9 | paired | -0.02998 | -0.02850 |
| 6 | forward_selection | 9 | paired | -0.02998 | -0.02850 |
| 6 | learned_weights | 9 | paired | -0.00822 | -0.01673 |
| 6 | stacking | 9 | paired | +0.04051 | +0.01427 |
| 6 | threshold | 9 | paired | -0.02998 | -0.02850 |
| 6 | top_k | 9 | paired | -0.02998 | -0.02850 |
| 7 | – | 5 | paired | -0.08536 | -0.07346 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04407 | -0.04937 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04854 | -0.03934 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00387 | -0.01376 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03101 | -0.03135 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00260 | -0.00964 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04319 | +0.00962 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03101 | -0.03135 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07018 | -0.06576 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03101 | -0.03135 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02611 | -0.02751 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01690 | -0.00720 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03101 | -0.03135 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02611 | -0.02751 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.4902 | – | backward_elimination 1.8421, best_party 0.8580, cost_aware 1.8247, diversity_selection 1.7663, dynamic_selection 4.1913, equal_weights 4.1935, exhaustive_selection 1.8388, forward_selection 1.8257, learned_weights 4.3638, stacking 4.2587, threshold 0.8667, top_k 1.7698 | – | – |
| 2 | – | – | 0.0473 | 0.9486 | – | – | – |
| 3 | – | – | 19.9635 | – | backward_elimination 1.5932, best_party 0.8475, cost_aware 1.7310, diversity_selection 1.7577, dynamic_selection 4.3036, equal_weights 4.2951, exhaustive_selection 1.7172, forward_selection 1.7630, learned_weights 4.2581, stacking 4.0969, threshold 2.4285, top_k 1.7114 | – | – |
| 4 | – | – | 0.0589 | 1.0178 | – | – | – |
| 5 | – | – | 5.9126 | 1.4167 | – | – | – |
| 6 | – | – | 19.2890 | – | backward_elimination 1.8284, best_party 0.9261, cost_aware 1.8549, diversity_selection 1.8830, dynamic_selection 4.0990, equal_weights 4.0923, exhaustive_selection 1.8537, forward_selection 1.8004, learned_weights 4.2484, stacking 4.3286, threshold 1.8819, top_k 1.8140 | – | – |
| 7 | – | – | 0.0575 | 0.9105 | – | – | – |
| 8 | – | – | 5.4891 | 1.2238 | – | – | – |
| 9 | – | – | 5.9495 | 1.2416 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
