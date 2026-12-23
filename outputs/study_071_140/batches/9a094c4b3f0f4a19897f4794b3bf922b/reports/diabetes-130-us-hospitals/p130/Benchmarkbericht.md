# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31105 | 0.56819 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35281 | 0.58225 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38414 | 0.58664 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.40494 | 0.59138 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 3 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39087 | 0.58551 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.30856 | 0.56569 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.34654 | 0.57890 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38866 | 0.58801 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.40849 | 0.58954 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.39005 | 0.58826 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.31196 | 0.56655 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.35012 | 0.58162 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38102 | 0.58505 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.40688 | 0.58999 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.38817 | 0.58500 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00370 | -0.00404 |
| 2 | backward_elimination | 8 | paired | -0.00514 | -0.00469 |
| 2 | best_party | 8 | paired | -0.00514 | -0.00469 |
| 2 | cost_aware | 8 | paired | -0.00514 | -0.00469 |
| 2 | diversity_selection | 8 | paired | -0.00514 | -0.00469 |
| 2 | dynamic_selection | 8 | paired | -0.08496 | -0.02201 |
| 2 | equal_weights | 8 | paired | -0.04321 | -0.00795 |
| 2 | exhaustive_selection | 8 | paired | -0.00514 | -0.00469 |
| 2 | forward_selection | 8 | paired | -0.00514 | -0.00469 |
| 2 | learned_weights | 8 | paired | -0.01187 | -0.00355 |
| 2 | stacking | 8 | paired | +0.00893 | +0.00118 |
| 2 | threshold | 8 | paired | -0.00514 | -0.00469 |
| 2 | top_k | 8 | paired | -0.00514 | -0.00469 |
| 3 | – | 8 | paired | -0.00514 | -0.00469 |
| 6 | backward_elimination | 5 | paired | -0.00370 | -0.00404 |
| 6 | best_party | 5 | paired | -0.00370 | -0.00404 |
| 6 | cost_aware | 5 | paired | -0.00370 | -0.00404 |
| 6 | diversity_selection | 5 | paired | -0.00370 | -0.00404 |
| 6 | dynamic_selection | 5 | paired | -0.08519 | -0.02660 |
| 6 | equal_weights | 5 | paired | -0.04721 | -0.01340 |
| 6 | exhaustive_selection | 5 | paired | -0.00370 | -0.00404 |
| 6 | forward_selection | 5 | paired | -0.00370 | -0.00404 |
| 6 | learned_weights | 5 | paired | -0.00510 | -0.00429 |
| 6 | stacking | 5 | paired | +0.01474 | -0.00276 |
| 6 | threshold | 5 | paired | -0.00370 | -0.00404 |
| 6 | top_k | 5 | paired | -0.00370 | -0.00404 |
| 7 | – | 4 | paired | -0.00736 | -0.00377 |
| 9 | backward_elimination | 4 | paired | -0.00736 | -0.00377 |
| 9 | best_party | 4 | paired | -0.00736 | -0.00377 |
| 9 | cost_aware | 4 | paired | -0.00736 | -0.00377 |
| 9 | diversity_selection | 4 | paired | -0.00736 | -0.00377 |
| 9 | dynamic_selection | 4 | paired | -0.08357 | -0.02222 |
| 9 | equal_weights | 4 | paired | -0.04541 | -0.00714 |
| 9 | exhaustive_selection | 4 | paired | -0.00736 | -0.00377 |
| 9 | forward_selection | 4 | paired | -0.00736 | -0.00377 |
| 9 | learned_weights | 4 | paired | -0.01451 | -0.00372 |
| 9 | stacking | 4 | paired | +0.01135 | +0.00122 |
| 9 | threshold | 4 | paired | -0.00736 | -0.00377 |
| 9 | top_k | 4 | paired | -0.00736 | -0.00377 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04528 | -0.00950 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08457 | -0.02361 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01049 | -0.00385 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01167 | -0.00012 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00540 | -0.00417 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0184 | 0.2108 | – | – | – |
| 2 | – | – | 11.2029 | – | backward_elimination 0.1792, best_party 0.1661, cost_aware 0.1914, diversity_selection 0.1703, dynamic_selection 0.3132, equal_weights 0.3197, exhaustive_selection 0.1720, forward_selection 0.1648, learned_weights 0.3116, stacking 0.3344, threshold 0.1759, top_k 0.1736 | – | – |
| 3 | – | – | 0.0113 | 0.1886 | – | – | – |
| 4 | – | – | 12.1153 | 0.2691 | – | – | – |
| 5 | – | – | 12.8003 | 0.2994 | – | – | – |
| 6 | – | – | 11.5676 | – | backward_elimination 0.1625, best_party 0.1647, cost_aware 0.1595, diversity_selection 0.1598, dynamic_selection 0.3166, equal_weights 0.3044, exhaustive_selection 0.1605, forward_selection 0.1638, learned_weights 0.3007, stacking 0.3095, threshold 0.1582, top_k 0.1613 | – | – |
| 7 | – | – | 0.0138 | 0.1878 | – | – | – |
| 8 | – | – | 13.0696 | 0.3151 | – | – | – |
| 9 | – | – | 11.6914 | – | backward_elimination 0.1603, best_party 0.1613, cost_aware 0.1593, diversity_selection 0.1660, dynamic_selection 0.3261, equal_weights 0.3103, exhaustive_selection 0.1650, forward_selection 0.1672, learned_weights 0.3222, stacking 0.3215, threshold 0.1650, top_k 0.1650 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
