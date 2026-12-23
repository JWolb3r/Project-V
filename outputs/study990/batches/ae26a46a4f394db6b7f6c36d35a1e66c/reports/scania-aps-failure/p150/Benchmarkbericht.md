# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84153 | 0.98794 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88931 | 0.99138 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87594 | 0.99013 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88673 | 0.99119 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88931 | 0.99138 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87625 | 0.99062 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89158 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88931 | 0.99138 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88931 | 0.99138 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88902 | 0.99131 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90225 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89158 | 0.99150 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88845 | 0.99119 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89479 | 0.99162 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88028 | 0.99031 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88028 | 0.99031 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89479 | 0.99162 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87562 | 0.99056 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89700 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89479 | 0.99162 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89479 | 0.99162 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90043 | 0.99206 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90583 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89700 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89700 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85414 | 0.98869 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87259 | 0.98981 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89070 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86478 | 0.98919 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89070 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89070 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88206 | 0.99094 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89352 | 0.99156 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89070 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89070 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89003 | 0.99131 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90541 | 0.99219 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89352 | 0.99156 |
| 8 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89032 | 0.99138 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.07630 | -0.00519 |
| 3 | backward_elimination | 2 | paired | -0.02852 | -0.00175 |
| 3 | best_party | 2 | paired | -0.04189 | -0.00300 |
| 3 | cost_aware | 2 | paired | -0.03111 | -0.00194 |
| 3 | diversity_selection | 2 | paired | -0.02852 | -0.00175 |
| 3 | dynamic_selection | 2 | paired | -0.04158 | -0.00250 |
| 3 | equal_weights | 2 | paired | -0.02625 | -0.00162 |
| 3 | exhaustive_selection | 2 | paired | -0.02852 | -0.00175 |
| 3 | forward_selection | 2 | paired | -0.02852 | -0.00175 |
| 3 | learned_weights | 2 | paired | -0.02881 | -0.00181 |
| 3 | stacking | 2 | paired | -0.01559 | -0.00100 |
| 3 | threshold | 2 | paired | -0.02625 | -0.00162 |
| 3 | top_k | 2 | paired | -0.02939 | -0.00194 |
| 4 | backward_elimination | 6 | paired | -0.02137 | -0.00150 |
| 4 | best_party | 6 | paired | -0.03587 | -0.00281 |
| 4 | cost_aware | 6 | paired | -0.03587 | -0.00281 |
| 4 | diversity_selection | 6 | paired | -0.02137 | -0.00150 |
| 4 | dynamic_selection | 6 | paired | -0.04053 | -0.00256 |
| 4 | equal_weights | 6 | paired | -0.01916 | -0.00125 |
| 4 | exhaustive_selection | 6 | paired | -0.02137 | -0.00150 |
| 4 | forward_selection | 6 | paired | -0.02137 | -0.00150 |
| 4 | learned_weights | 6 | paired | -0.01572 | -0.00106 |
| 4 | stacking | 6 | paired | -0.01032 | -0.00081 |
| 4 | threshold | 6 | paired | -0.01916 | -0.00125 |
| 4 | top_k | 6 | paired | -0.01916 | -0.00125 |
| 5 | – | 6 | paired | -0.06201 | -0.00444 |
| 7 | – | 9 | paired | -0.03720 | -0.00281 |
| 8 | backward_elimination | 9 | paired | -0.01910 | -0.00131 |
| 8 | best_party | 9 | paired | -0.04502 | -0.00344 |
| 8 | cost_aware | 9 | paired | -0.01910 | -0.00131 |
| 8 | diversity_selection | 9 | paired | -0.01910 | -0.00131 |
| 8 | dynamic_selection | 9 | paired | -0.02773 | -0.00169 |
| 8 | equal_weights | 9 | paired | -0.01627 | -0.00106 |
| 8 | exhaustive_selection | 9 | paired | -0.01910 | -0.00131 |
| 8 | forward_selection | 9 | paired | -0.01910 | -0.00131 |
| 8 | learned_weights | 9 | paired | -0.01976 | -0.00131 |
| 8 | stacking | 9 | paired | -0.00438 | -0.00044 |
| 8 | threshold | 9 | paired | -0.01627 | -0.00106 |
| 8 | top_k | 9 | paired | -0.01947 | -0.00125 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | -0.00131 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02143 | -0.00140 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05851 | -0.00415 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04093 | -0.00308 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02869 | -0.00202 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01010 | -0.00075 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03662 | -0.00225 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02267 | -0.00148 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02056 | -0.00131 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0448 | 0.1232 | – | 1503232 | – |
| 2 | – | – | 9.3886 | 0.4161 | – | – | – |
| 3 | – | – | 7.2597 | – | backward_elimination 0.2711, best_party 0.1255, cost_aware 0.3491, diversity_selection 0.3038, dynamic_selection 0.8237, equal_weights 0.5519, exhaustive_selection 0.3861, forward_selection 0.3766, learned_weights 0.4920, stacking 0.3601, threshold 0.4346, top_k 0.2740 | 22691840 | – |
| 4 | – | – | 7.3790 | – | backward_elimination 0.3722, best_party 0.1272, cost_aware 0.1842, diversity_selection 0.5182, dynamic_selection 0.5349, equal_weights 0.4101, exhaustive_selection 0.5766, forward_selection 0.6773, learned_weights 0.4306, stacking 0.6031, threshold 0.4284, top_k 0.5240 | 24522752 | – |
| 5 | – | – | 0.0379 | 0.1337 | – | 5320704 | – |
| 6 | – | – | 11.9512 | 0.2541 | – | – | – |
| 7 | – | – | 0.0457 | 0.1419 | – | 1122304 | – |
| 8 | – | – | 10.0658 | – | backward_elimination 0.1720, best_party 0.0737, cost_aware 0.2006, diversity_selection 0.2218, dynamic_selection 0.4982, equal_weights 0.4173, exhaustive_selection 0.1446, forward_selection 0.1635, learned_weights 0.4736, stacking 0.7080, threshold 0.4857, top_k 0.3382 | 20725760 | – |
| 9 | – | – | 9.7903 | 0.3699 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
