# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.62117 | 0.89484 |
| 2 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53174 | 0.88433 |
| 3 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.53364 | 0.88776 |
| 3 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56862 | 0.89030 |
| 3 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 3 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56775 | 0.89008 |
| 3 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61558 | 0.88997 |
| 3 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56862 | 0.89030 |
| 3 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59866 | 0.89085 |
| 4 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60668 | 0.89207 |
| 5 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60304 | 0.89130 |
| 6 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51125 | 0.88577 |
| 6 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57373 | 0.89152 |
| 6 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 6 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.52593 | 0.88654 |
| 6 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62261 | 0.89163 |
| 6 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57373 | 0.89152 |
| 6 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.59823 | 0.89097 |
| 7 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.51852 | 0.88709 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57489 | 0.89141 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.54479 | 0.88886 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63067 | 0.89229 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57489 | 0.89141 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60027 | 0.88986 |
| 9 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56815 | 0.88599 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.08943 | -0.01051 |
| 3 | backward_elimination | 4 | paired | -0.00802 | -0.00122 |
| 3 | best_party | 4 | paired | -0.00802 | -0.00122 |
| 3 | cost_aware | 4 | paired | -0.00802 | -0.00122 |
| 3 | diversity_selection | 4 | paired | -0.00802 | -0.00122 |
| 3 | dynamic_selection | 4 | paired | -0.07304 | -0.00431 |
| 3 | equal_weights | 4 | paired | -0.03806 | -0.00177 |
| 3 | exhaustive_selection | 4 | paired | -0.00802 | -0.00122 |
| 3 | forward_selection | 4 | paired | -0.00802 | -0.00122 |
| 3 | learned_weights | 4 | paired | -0.03893 | -0.00199 |
| 3 | stacking | 4 | paired | +0.00890 | -0.00210 |
| 3 | threshold | 4 | paired | -0.03806 | -0.00177 |
| 3 | top_k | 4 | paired | -0.00802 | -0.00122 |
| 6 | backward_elimination | 1 | paired | -0.02294 | -0.00387 |
| 6 | best_party | 1 | paired | -0.02294 | -0.00387 |
| 6 | cost_aware | 1 | paired | -0.02294 | -0.00387 |
| 6 | diversity_selection | 1 | paired | -0.02294 | -0.00387 |
| 6 | dynamic_selection | 1 | paired | -0.10992 | -0.00907 |
| 6 | equal_weights | 1 | paired | -0.04745 | -0.00332 |
| 6 | exhaustive_selection | 1 | paired | -0.02294 | -0.00387 |
| 6 | forward_selection | 1 | paired | -0.02294 | -0.00387 |
| 6 | learned_weights | 1 | paired | -0.09524 | -0.00829 |
| 6 | stacking | 1 | paired | +0.00144 | -0.00321 |
| 6 | threshold | 1 | paired | -0.04745 | -0.00332 |
| 6 | top_k | 1 | paired | -0.02294 | -0.00387 |
| 7 | – | 5 | paired | -0.00278 | -0.00144 |
| 8 | backward_elimination | 5 | paired | -0.00278 | -0.00144 |
| 8 | best_party | 5 | paired | -0.00278 | -0.00144 |
| 8 | cost_aware | 5 | paired | -0.00278 | -0.00144 |
| 8 | diversity_selection | 5 | paired | -0.00278 | -0.00144 |
| 8 | dynamic_selection | 5 | paired | -0.08452 | -0.00420 |
| 8 | equal_weights | 5 | paired | -0.02816 | +0.00011 |
| 8 | exhaustive_selection | 5 | paired | -0.00278 | -0.00144 |
| 8 | forward_selection | 5 | paired | -0.00278 | -0.00144 |
| 8 | learned_weights | 5 | paired | -0.05825 | -0.00243 |
| 8 | stacking | 5 | paired | +0.02763 | +0.00100 |
| 8 | threshold | 5 | paired | -0.02816 | +0.00011 |
| 8 | top_k | 5 | paired | -0.00278 | -0.00144 |
| 9 | – | 4 | paired | -0.03853 | -0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.06414 | -0.00424 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03789 | -0.00166 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04358 | -0.00601 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.01266 | -0.00144 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08916 | -0.00586 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01124 | -0.00217 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03789 | -0.00166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2353 | 0.1567 | – | – | – |
| 2 | – | – | 0.0925 | 0.1304 | – | 1552384 | – |
| 3 | – | – | 3.7022 | – | backward_elimination 0.1326, best_party 0.1331, cost_aware 0.1230, diversity_selection 0.1500, dynamic_selection 0.4033, equal_weights 0.2583, exhaustive_selection 0.1282, forward_selection 0.1254, learned_weights 0.2103, stacking 0.2629, threshold 0.2608, top_k 0.1447 | 5750784 | – |
| 4 | – | – | 2.7911 | 0.2310 | – | – | – |
| 5 | – | – | 2.2739 | 0.1607 | – | – | – |
| 6 | – | – | 3.0397 | – | backward_elimination 0.1401, best_party 0.1149, cost_aware 0.1134, diversity_selection 0.1143, dynamic_selection 0.2135, equal_weights 0.2527, exhaustive_selection 0.1307, forward_selection 0.1151, learned_weights 0.2289, stacking 0.2633, threshold 0.2234, top_k 0.1138 | 6909952 | – |
| 7 | – | – | 0.1096 | 0.1573 | – | 385024 | – |
| 8 | – | – | 3.2809 | – | backward_elimination 0.1487, best_party 0.1487, cost_aware 0.1685, diversity_selection 0.1346, dynamic_selection 0.2589, equal_weights 0.2529, exhaustive_selection 0.1366, forward_selection 0.1394, learned_weights 0.2337, stacking 0.2132, threshold 0.2290, top_k 0.1345 | 6443008 | – |
| 9 | – | – | 0.0823 | 0.1385 | – | 966656 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
