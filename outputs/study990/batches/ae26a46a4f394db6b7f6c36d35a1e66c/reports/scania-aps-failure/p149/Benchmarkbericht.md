# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88028 | 0.99031 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88028 | 0.99031 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87562 | 0.99056 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89700 | 0.99187 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89479 | 0.99162 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90043 | 0.99206 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90583 | 0.99231 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89700 | 0.99187 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89700 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87259 | 0.98981 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86478 | 0.98919 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88206 | 0.99094 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89352 | 0.99156 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89070 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89003 | 0.99131 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90541 | 0.99219 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89352 | 0.99156 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89032 | 0.99138 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88931 | 0.99138 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87594 | 0.99013 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88673 | 0.99119 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88931 | 0.99138 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87625 | 0.99062 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89158 | 0.99150 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88931 | 0.99138 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88931 | 0.99138 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88902 | 0.99131 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90225 | 0.99213 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89158 | 0.99150 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88845 | 0.99119 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84153 | 0.98794 |
| 8 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85414 | 0.98869 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.02137 | -0.00150 |
| 2 | best_party | 6 | paired | -0.03587 | -0.00281 |
| 2 | cost_aware | 6 | paired | -0.03587 | -0.00281 |
| 2 | diversity_selection | 6 | paired | -0.02137 | -0.00150 |
| 2 | dynamic_selection | 6 | paired | -0.04053 | -0.00256 |
| 2 | equal_weights | 6 | paired | -0.01916 | -0.00125 |
| 2 | exhaustive_selection | 6 | paired | -0.02137 | -0.00150 |
| 2 | forward_selection | 6 | paired | -0.02137 | -0.00150 |
| 2 | learned_weights | 6 | paired | -0.01572 | -0.00106 |
| 2 | stacking | 6 | paired | -0.01032 | -0.00081 |
| 2 | threshold | 6 | paired | -0.01916 | -0.00125 |
| 2 | top_k | 6 | paired | -0.01916 | -0.00125 |
| 3 | – | 9 | paired | -0.03720 | -0.00281 |
| 4 | backward_elimination | 9 | paired | -0.01910 | -0.00131 |
| 4 | best_party | 9 | paired | -0.04502 | -0.00344 |
| 4 | cost_aware | 9 | paired | -0.01910 | -0.00131 |
| 4 | diversity_selection | 9 | paired | -0.01910 | -0.00131 |
| 4 | dynamic_selection | 9 | paired | -0.02773 | -0.00169 |
| 4 | equal_weights | 9 | paired | -0.01627 | -0.00106 |
| 4 | exhaustive_selection | 9 | paired | -0.01910 | -0.00131 |
| 4 | forward_selection | 9 | paired | -0.01910 | -0.00131 |
| 4 | learned_weights | 9 | paired | -0.01976 | -0.00131 |
| 4 | stacking | 9 | paired | -0.00438 | -0.00044 |
| 4 | threshold | 9 | paired | -0.01627 | -0.00106 |
| 4 | top_k | 9 | paired | -0.01947 | -0.00125 |
| 5 | backward_elimination | 1 | paired | -0.02852 | -0.00175 |
| 5 | best_party | 1 | paired | -0.04189 | -0.00300 |
| 5 | cost_aware | 1 | paired | -0.03111 | -0.00194 |
| 5 | diversity_selection | 1 | paired | -0.02852 | -0.00175 |
| 5 | dynamic_selection | 1 | paired | -0.04158 | -0.00250 |
| 5 | equal_weights | 1 | paired | -0.02625 | -0.00162 |
| 5 | exhaustive_selection | 1 | paired | -0.02852 | -0.00175 |
| 5 | forward_selection | 1 | paired | -0.02852 | -0.00175 |
| 5 | learned_weights | 1 | paired | -0.02881 | -0.00181 |
| 5 | stacking | 1 | paired | -0.01559 | -0.00100 |
| 5 | threshold | 1 | paired | -0.02625 | -0.00162 |
| 5 | top_k | 1 | paired | -0.02939 | -0.00194 |
| 7 | – | 1 | paired | -0.07630 | -0.00519 |
| 8 | – | 6 | paired | -0.06201 | -0.00444 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | -0.00131 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03662 | -0.00225 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02869 | -0.00202 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05851 | -0.00415 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04093 | -0.00308 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02300 | -0.00152 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01010 | -0.00075 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02143 | -0.00140 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02056 | -0.00131 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02267 | -0.00148 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.8907 | 0.5226 | – | – | – |
| 2 | – | – | 9.8043 | – | backward_elimination 0.5367, best_party 0.1549, cost_aware 0.1675, diversity_selection 0.3880, dynamic_selection 0.3860, equal_weights 0.3463, exhaustive_selection 0.2677, forward_selection 0.3782, learned_weights 0.3816, stacking 0.4589, threshold 0.3201, top_k 0.3734 | 23707648 | – |
| 3 | – | – | 0.0940 | 0.2247 | – | 3850240 | – |
| 4 | – | – | 10.4302 | – | backward_elimination 0.1600, best_party 0.1578, cost_aware 0.1826, diversity_selection 0.1733, dynamic_selection 0.3807, equal_weights 0.2964, exhaustive_selection 0.3078, forward_selection 0.3044, learned_weights 0.3128, stacking 0.5220, threshold 0.3015, top_k 0.2927 | 20058112 | – |
| 5 | – | – | 9.3878 | – | backward_elimination 0.2035, best_party 0.1531, cost_aware 0.3376, diversity_selection 0.4150, dynamic_selection 0.4285, equal_weights 0.4271, exhaustive_selection 0.2736, forward_selection 0.2563, learned_weights 0.4477, stacking 0.3798, threshold 0.3768, top_k 0.1865 | 23105536 | – |
| 6 | – | – | 15.6041 | 0.5493 | – | – | – |
| 7 | – | – | 0.0549 | 0.1599 | – | 5152768 | – |
| 8 | – | – | 0.0799 | 0.2315 | – | 4689920 | – |
| 9 | – | – | 11.9920 | 0.3576 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
