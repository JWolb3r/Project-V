# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79468 | 0.98506 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78474 | 0.98462 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98538 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80279 | 0.98594 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80279 | 0.98594 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98538 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75953 | 0.98419 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78937 | 0.98544 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98538 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98538 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79368 | 0.98544 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82060 | 0.98662 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78937 | 0.98544 |
| 5 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98538 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78756 | 0.98531 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79468 | 0.98506 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79468 | 0.98506 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80063 | 0.98569 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75915 | 0.98425 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98562 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80063 | 0.98569 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80063 | 0.98569 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79439 | 0.98544 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82453 | 0.98681 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98562 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79468 | 0.98506 |
| 8 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78785 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80695 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81336 | 0.98606 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81146 | 0.98613 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81146 | 0.98613 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.76643 | 0.98450 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80254 | 0.98606 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80695 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81146 | 0.98613 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81344 | 0.98656 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83061 | 0.98719 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80254 | 0.98606 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81146 | 0.98613 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.05335 | -0.00363 |
| 3 | – | 6 | paired | -0.05605 | -0.00356 |
| 5 | backward_elimination | 6 | paired | -0.04835 | -0.00281 |
| 5 | best_party | 6 | paired | -0.03800 | -0.00225 |
| 5 | cost_aware | 6 | paired | -0.03800 | -0.00225 |
| 5 | diversity_selection | 6 | paired | -0.04835 | -0.00281 |
| 5 | dynamic_selection | 6 | paired | -0.08126 | -0.00400 |
| 5 | equal_weights | 6 | paired | -0.05142 | -0.00275 |
| 5 | exhaustive_selection | 6 | paired | -0.04835 | -0.00281 |
| 5 | forward_selection | 6 | paired | -0.04835 | -0.00281 |
| 5 | learned_weights | 6 | paired | -0.04711 | -0.00275 |
| 5 | stacking | 6 | paired | -0.02019 | -0.00156 |
| 5 | threshold | 6 | paired | -0.05142 | -0.00275 |
| 5 | top_k | 6 | paired | -0.04835 | -0.00281 |
| 7 | backward_elimination | 2 | paired | -0.06046 | -0.00338 |
| 7 | best_party | 2 | paired | -0.05335 | -0.00363 |
| 7 | cost_aware | 2 | paired | -0.05335 | -0.00363 |
| 7 | diversity_selection | 2 | paired | -0.04739 | -0.00300 |
| 7 | dynamic_selection | 2 | paired | -0.08887 | -0.00444 |
| 7 | equal_weights | 2 | paired | -0.05558 | -0.00306 |
| 7 | exhaustive_selection | 2 | paired | -0.04739 | -0.00300 |
| 7 | forward_selection | 2 | paired | -0.04739 | -0.00300 |
| 7 | learned_weights | 2 | paired | -0.05364 | -0.00325 |
| 7 | stacking | 2 | paired | -0.02349 | -0.00188 |
| 7 | threshold | 2 | paired | -0.05558 | -0.00306 |
| 7 | top_k | 2 | paired | -0.05335 | -0.00363 |
| 8 | – | 4 | paired | -0.05772 | -0.00338 |
| 9 | backward_elimination | 4 | paired | -0.03863 | -0.00219 |
| 9 | best_party | 4 | paired | -0.03221 | -0.00231 |
| 9 | cost_aware | 4 | paired | -0.03411 | -0.00225 |
| 9 | diversity_selection | 4 | paired | -0.03411 | -0.00225 |
| 9 | dynamic_selection | 4 | paired | -0.07914 | -0.00387 |
| 9 | equal_weights | 4 | paired | -0.04303 | -0.00231 |
| 9 | exhaustive_selection | 4 | paired | -0.03863 | -0.00219 |
| 9 | forward_selection | 4 | paired | -0.03411 | -0.00225 |
| 9 | learned_weights | 4 | paired | -0.03213 | -0.00181 |
| 9 | stacking | 4 | paired | -0.01496 | -0.00119 |
| 9 | threshold | 4 | paired | -0.04303 | -0.00231 |
| 9 | top_k | 4 | paired | -0.03411 | -0.00225 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04915 | -0.00279 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05001 | -0.00271 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05001 | -0.00271 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04429 | -0.00260 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04328 | -0.00269 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04328 | -0.00269 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04527 | -0.00290 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01955 | -0.00154 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04119 | -0.00273 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05571 | -0.00352 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08309 | -0.00410 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04182 | -0.00271 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04479 | -0.00267 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0065 | 0.0265 | – | – | – |
| 2 | – | – | 39.6041 | 0.0669 | – | – | – |
| 3 | – | – | 0.0065 | 0.0286 | – | – | – |
| 4 | – | – | 40.3757 | 0.0688 | – | – | – |
| 5 | – | – | 2.0406 | – | backward_elimination 0.0325, best_party 0.0170, cost_aware 0.0168, diversity_selection 0.0336, dynamic_selection 0.0943, equal_weights 0.0770, exhaustive_selection 0.0322, forward_selection 0.0312, learned_weights 0.0767, stacking 0.0758, threshold 0.0762, top_k 0.0312 | – | – |
| 6 | – | – | 43.5086 | 0.0715 | – | – | – |
| 7 | – | – | 2.8369 | – | backward_elimination 0.0641, best_party 0.0178, cost_aware 0.0167, diversity_selection 0.0311, dynamic_selection 0.0782, equal_weights 0.0774, exhaustive_selection 0.0318, forward_selection 0.0310, learned_weights 0.0758, stacking 0.0755, threshold 0.0766, top_k 0.0161 | – | – |
| 8 | – | – | 0.0063 | 0.0262 | – | – | – |
| 9 | – | – | 2.1344 | – | backward_elimination 0.0615, best_party 0.0159, cost_aware 0.0304, diversity_selection 0.0338, dynamic_selection 0.0934, equal_weights 0.0752, exhaustive_selection 0.0597, forward_selection 0.0315, learned_weights 0.0756, stacking 0.0804, threshold 0.0792, top_k 0.0321 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
