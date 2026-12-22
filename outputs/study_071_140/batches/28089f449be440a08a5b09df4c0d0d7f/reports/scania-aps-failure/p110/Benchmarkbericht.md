# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81450 | 0.98613 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81686 | 0.98687 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81450 | 0.98613 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81450 | 0.98613 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81686 | 0.98687 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.77854 | 0.98525 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80258 | 0.98638 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81686 | 0.98687 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81686 | 0.98687 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81937 | 0.98675 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83574 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80258 | 0.98638 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81686 | 0.98687 |
| 5 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.75748 | 0.98438 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78175 | 0.98544 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81585 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82562 | 0.98719 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78175 | 0.98544 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81622 | 0.98619 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.74246 | 0.98381 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79299 | 0.98594 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.81809 | 0.98687 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.83068 | 0.98744 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80575 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |
| 9 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82285 | 0.98675 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.03107 | -0.00225 |
| 3 | – | 7 | paired | -0.02457 | -0.00200 |
| 4 | backward_elimination | 5 | paired | -0.02871 | -0.00150 |
| 4 | best_party | 5 | paired | -0.03107 | -0.00225 |
| 4 | cost_aware | 5 | paired | -0.03107 | -0.00225 |
| 4 | diversity_selection | 5 | paired | -0.02871 | -0.00150 |
| 4 | dynamic_selection | 5 | paired | -0.06703 | -0.00313 |
| 4 | equal_weights | 5 | paired | -0.04299 | -0.00200 |
| 4 | exhaustive_selection | 5 | paired | -0.02871 | -0.00150 |
| 4 | forward_selection | 5 | paired | -0.02871 | -0.00150 |
| 4 | learned_weights | 5 | paired | -0.02620 | -0.00162 |
| 4 | stacking | 5 | paired | -0.00983 | -0.00056 |
| 4 | threshold | 5 | paired | -0.04299 | -0.00200 |
| 4 | top_k | 5 | paired | -0.02871 | -0.00150 |
| 6 | backward_elimination | 7 | paired | -0.02457 | -0.00200 |
| 6 | best_party | 7 | paired | -0.02457 | -0.00200 |
| 6 | cost_aware | 7 | paired | -0.02457 | -0.00200 |
| 6 | diversity_selection | 7 | paired | -0.02457 | -0.00200 |
| 6 | dynamic_selection | 7 | paired | -0.08331 | -0.00381 |
| 6 | equal_weights | 7 | paired | -0.05904 | -0.00275 |
| 6 | exhaustive_selection | 7 | paired | -0.02457 | -0.00200 |
| 6 | forward_selection | 7 | paired | -0.02457 | -0.00200 |
| 6 | learned_weights | 7 | paired | -0.02494 | -0.00156 |
| 6 | stacking | 7 | paired | -0.01517 | -0.00100 |
| 6 | threshold | 7 | paired | -0.05904 | -0.00275 |
| 6 | top_k | 7 | paired | -0.02457 | -0.00200 |
| 8 | backward_elimination | 2 | paired | -0.02517 | -0.00194 |
| 8 | best_party | 2 | paired | -0.02517 | -0.00194 |
| 8 | cost_aware | 2 | paired | -0.02517 | -0.00194 |
| 8 | diversity_selection | 2 | paired | -0.02517 | -0.00194 |
| 8 | dynamic_selection | 2 | paired | -0.10556 | -0.00488 |
| 8 | equal_weights | 2 | paired | -0.05504 | -0.00275 |
| 8 | exhaustive_selection | 2 | paired | -0.02517 | -0.00194 |
| 8 | forward_selection | 2 | paired | -0.02517 | -0.00194 |
| 8 | learned_weights | 2 | paired | -0.02994 | -0.00181 |
| 8 | stacking | 2 | paired | -0.01734 | -0.00125 |
| 8 | threshold | 2 | paired | -0.04227 | -0.00219 |
| 8 | top_k | 2 | paired | -0.02517 | -0.00194 |
| 9 | – | 2 | paired | -0.02517 | -0.00194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02615 | -0.00181 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02694 | -0.00206 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02694 | -0.00206 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02694 | -0.00206 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08530 | -0.00394 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04810 | -0.00231 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02615 | -0.00181 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02703 | -0.00167 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02615 | -0.00181 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02615 | -0.00181 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01412 | -0.00094 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02615 | -0.00181 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05236 | -0.00250 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0081 | 0.0329 | – | – | – |
| 2 | – | – | 47.5308 | 0.0752 | – | – | – |
| 3 | – | – | 0.0086 | 0.0378 | – | – | – |
| 4 | – | – | 19.2620 | – | backward_elimination 0.0798, best_party 0.0270, cost_aware 0.0260, diversity_selection 0.0526, dynamic_selection 0.0742, equal_weights 0.0689, exhaustive_selection 0.0464, forward_selection 0.0461, learned_weights 0.0684, stacking 0.0686, threshold 0.0691, top_k 0.0457 | – | – |
| 5 | – | – | 42.3898 | 0.0669 | – | – | – |
| 6 | – | – | 2.7985 | – | backward_elimination 0.0237, best_party 0.0231, cost_aware 0.0234, diversity_selection 0.0228, dynamic_selection 0.0710, equal_weights 0.0698, exhaustive_selection 0.0233, forward_selection 0.0249, learned_weights 0.0706, stacking 0.0719, threshold 0.0707, top_k 0.0242 | – | – |
| 7 | – | – | 45.3754 | 0.0780 | – | – | – |
| 8 | – | – | 6.9048 | – | backward_elimination 0.0240, best_party 0.0231, cost_aware 0.0243, diversity_selection 0.0230, dynamic_selection 0.0704, equal_weights 0.0801, exhaustive_selection 0.0235, forward_selection 0.0229, learned_weights 0.0714, stacking 0.0688, threshold 0.0455, top_k 0.0227 | – | – |
| 9 | – | – | 0.0089 | 0.0368 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
