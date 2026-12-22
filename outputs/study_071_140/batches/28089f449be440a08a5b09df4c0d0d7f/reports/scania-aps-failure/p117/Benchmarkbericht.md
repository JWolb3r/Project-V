# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78785 | 0.98500 |
| 2 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79468 | 0.98506 |
| 3 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78756 | 0.98531 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79468 | 0.98506 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79468 | 0.98506 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80063 | 0.98569 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.75915 | 0.98425 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98562 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80063 | 0.98569 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80063 | 0.98569 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79439 | 0.98544 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82453 | 0.98681 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98562 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79468 | 0.98506 |
| 7 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78474 | 0.98462 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80695 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81336 | 0.98606 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81146 | 0.98613 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81146 | 0.98613 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76643 | 0.98450 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80254 | 0.98606 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80695 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81146 | 0.98613 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81344 | 0.98656 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.83061 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80254 | 0.98606 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.81146 | 0.98613 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98538 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80279 | 0.98594 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80279 | 0.98594 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98538 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.75953 | 0.98419 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78937 | 0.98544 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98538 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98538 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79368 | 0.98544 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.82060 | 0.98662 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78937 | 0.98544 |
| 9 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79244 | 0.98538 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.05772 | -0.00338 |
| 2 | – | 3 | paired | -0.05335 | -0.00363 |
| 6 | backward_elimination | 3 | paired | -0.06046 | -0.00338 |
| 6 | best_party | 3 | paired | -0.05335 | -0.00363 |
| 6 | cost_aware | 3 | paired | -0.05335 | -0.00363 |
| 6 | diversity_selection | 3 | paired | -0.04739 | -0.00300 |
| 6 | dynamic_selection | 3 | paired | -0.08887 | -0.00444 |
| 6 | equal_weights | 3 | paired | -0.05558 | -0.00306 |
| 6 | exhaustive_selection | 3 | paired | -0.04739 | -0.00300 |
| 6 | forward_selection | 3 | paired | -0.04739 | -0.00300 |
| 6 | learned_weights | 3 | paired | -0.05364 | -0.00325 |
| 6 | stacking | 3 | paired | -0.02349 | -0.00188 |
| 6 | threshold | 3 | paired | -0.05558 | -0.00306 |
| 6 | top_k | 3 | paired | -0.05335 | -0.00363 |
| 7 | – | 5 | paired | -0.05605 | -0.00356 |
| 8 | backward_elimination | 4 | paired | -0.03863 | -0.00219 |
| 8 | best_party | 4 | paired | -0.03221 | -0.00231 |
| 8 | cost_aware | 4 | paired | -0.03411 | -0.00225 |
| 8 | diversity_selection | 4 | paired | -0.03411 | -0.00225 |
| 8 | dynamic_selection | 4 | paired | -0.07914 | -0.00387 |
| 8 | equal_weights | 4 | paired | -0.04303 | -0.00231 |
| 8 | exhaustive_selection | 4 | paired | -0.03863 | -0.00219 |
| 8 | forward_selection | 4 | paired | -0.03411 | -0.00225 |
| 8 | learned_weights | 4 | paired | -0.03213 | -0.00181 |
| 8 | stacking | 4 | paired | -0.01496 | -0.00119 |
| 8 | threshold | 4 | paired | -0.04303 | -0.00231 |
| 8 | top_k | 4 | paired | -0.03411 | -0.00225 |
| 9 | backward_elimination | 5 | paired | -0.04835 | -0.00281 |
| 9 | best_party | 5 | paired | -0.03800 | -0.00225 |
| 9 | cost_aware | 5 | paired | -0.03800 | -0.00225 |
| 9 | diversity_selection | 5 | paired | -0.04835 | -0.00281 |
| 9 | dynamic_selection | 5 | paired | -0.08126 | -0.00400 |
| 9 | equal_weights | 5 | paired | -0.05142 | -0.00275 |
| 9 | exhaustive_selection | 5 | paired | -0.04835 | -0.00281 |
| 9 | forward_selection | 5 | paired | -0.04835 | -0.00281 |
| 9 | learned_weights | 5 | paired | -0.04711 | -0.00275 |
| 9 | stacking | 5 | paired | -0.02019 | -0.00156 |
| 9 | threshold | 5 | paired | -0.05142 | -0.00275 |
| 9 | top_k | 5 | paired | -0.04835 | -0.00281 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01955 | -0.00154 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04527 | -0.00290 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04119 | -0.00273 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05001 | -0.00271 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04182 | -0.00271 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04328 | -0.00269 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05001 | -0.00271 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04479 | -0.00267 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04429 | -0.00260 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04915 | -0.00279 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05571 | -0.00352 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04328 | -0.00269 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.08309 | -0.00410 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0068 | 0.0260 | – | – | – |
| 2 | – | – | 0.0066 | 0.0268 | – | – | – |
| 3 | – | – | 39.5564 | 0.0667 | – | – | – |
| 4 | – | – | 40.3173 | 0.0665 | – | – | – |
| 5 | – | – | 43.4165 | 0.0712 | – | – | – |
| 6 | – | – | 2.7805 | – | backward_elimination 0.0795, best_party 0.0171, cost_aware 0.0175, diversity_selection 0.0316, dynamic_selection 0.0803, equal_weights 0.0767, exhaustive_selection 0.0315, forward_selection 0.0306, learned_weights 0.0764, stacking 0.0756, threshold 0.0754, top_k 0.0158 | – | – |
| 7 | – | – | 0.0067 | 0.0276 | – | – | – |
| 8 | – | – | 2.0501 | – | backward_elimination 0.0616, best_party 0.0170, cost_aware 0.0314, diversity_selection 0.0313, dynamic_selection 0.0834, equal_weights 0.0767, exhaustive_selection 0.0611, forward_selection 0.0311, learned_weights 0.0746, stacking 0.0766, threshold 0.0750, top_k 0.0314 | – | – |
| 9 | – | – | 1.9880 | – | backward_elimination 0.0317, best_party 0.0173, cost_aware 0.0161, diversity_selection 0.0345, dynamic_selection 0.0780, equal_weights 0.0752, exhaustive_selection 0.0305, forward_selection 0.0305, learned_weights 0.0748, stacking 0.0839, threshold 0.0947, top_k 0.0315 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
