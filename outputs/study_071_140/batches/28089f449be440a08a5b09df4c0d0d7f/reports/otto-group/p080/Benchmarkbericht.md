# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53907 | 0.70079 |
| 2 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52441 | 0.69190 |
| 2 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52441 | 0.69190 |
| 2 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53907 | 0.70079 |
| 2 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56534 | 0.72237 |
| 2 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53205 | 0.71016 |
| 2 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53907 | 0.70079 |
| 2 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53907 | 0.70079 |
| 2 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52441 | 0.69190 |
| 2 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69710 | 0.76867 |
| 2 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52441 | 0.69190 |
| 2 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53205 | 0.71016 |
| 3 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52441 | 0.69190 |
| 4 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51143 | 0.68883 |
| 5 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52539 | 0.69093 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 7 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 8 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54482 | 0.71275 |
| 8 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52539 | 0.69093 |
| 8 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52539 | 0.69093 |
| 8 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54482 | 0.71275 |
| 8 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56028 | 0.71938 |
| 8 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52367 | 0.70257 |
| 8 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54482 | 0.71275 |
| 8 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54482 | 0.71275 |
| 8 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52539 | 0.69093 |
| 8 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70363 | 0.76988 |
| 8 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52539 | 0.69093 |
| 8 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54482 | 0.71275 |
| 9 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52836 | 0.70814 |
| 9 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51143 | 0.68883 |
| 9 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52836 | 0.70814 |
| 9 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52836 | 0.70814 |
| 9 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56255 | 0.71728 |
| 9 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52957 | 0.70499 |
| 9 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52836 | 0.70814 |
| 9 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52836 | 0.70814 |
| 9 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51143 | 0.68883 |
| 9 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.70519 | 0.77004 |
| 9 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51143 | 0.68883 |
| 9 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52957 | 0.70499 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03501 | -0.02965 |
| 2 | best_party | 1 | paired | -0.04967 | -0.03854 |
| 2 | cost_aware | 1 | paired | -0.04967 | -0.03854 |
| 2 | diversity_selection | 1 | paired | -0.03501 | -0.02965 |
| 2 | dynamic_selection | 1 | paired | -0.00874 | -0.00808 |
| 2 | equal_weights | 1 | paired | -0.04203 | -0.02028 |
| 2 | exhaustive_selection | 1 | paired | -0.03501 | -0.02965 |
| 2 | forward_selection | 1 | paired | -0.03501 | -0.02965 |
| 2 | learned_weights | 1 | paired | -0.04967 | -0.03854 |
| 2 | stacking | 1 | paired | +0.12302 | +0.03822 |
| 2 | threshold | 1 | paired | -0.04967 | -0.03854 |
| 2 | top_k | 1 | paired | -0.04203 | -0.02028 |
| 3 | – | 1 | paired | -0.04967 | -0.03854 |
| 4 | – | 7 | paired | -0.06835 | -0.04186 |
| 5 | – | 6 | paired | -0.05736 | -0.04274 |
| 8 | backward_elimination | 6 | paired | -0.03793 | -0.02093 |
| 8 | best_party | 6 | paired | -0.05736 | -0.04274 |
| 8 | cost_aware | 6 | paired | -0.05736 | -0.04274 |
| 8 | diversity_selection | 6 | paired | -0.03793 | -0.02093 |
| 8 | dynamic_selection | 6 | paired | -0.02247 | -0.01430 |
| 8 | equal_weights | 6 | paired | -0.05908 | -0.03111 |
| 8 | exhaustive_selection | 6 | paired | -0.03793 | -0.02093 |
| 8 | forward_selection | 6 | paired | -0.03793 | -0.02093 |
| 8 | learned_weights | 6 | paired | -0.05736 | -0.04274 |
| 8 | stacking | 6 | paired | +0.12088 | +0.03620 |
| 8 | threshold | 6 | paired | -0.05736 | -0.04274 |
| 8 | top_k | 6 | paired | -0.03793 | -0.02093 |
| 9 | backward_elimination | 7 | paired | -0.05143 | -0.02254 |
| 9 | best_party | 7 | paired | -0.06835 | -0.04186 |
| 9 | cost_aware | 7 | paired | -0.05143 | -0.02254 |
| 9 | diversity_selection | 7 | paired | -0.05143 | -0.02254 |
| 9 | dynamic_selection | 7 | paired | -0.01724 | -0.01341 |
| 9 | equal_weights | 7 | paired | -0.05021 | -0.02569 |
| 9 | exhaustive_selection | 7 | paired | -0.05143 | -0.02254 |
| 9 | forward_selection | 7 | paired | -0.05143 | -0.02254 |
| 9 | learned_weights | 7 | paired | -0.06835 | -0.04186 |
| 9 | stacking | 7 | paired | +0.12541 | +0.03935 |
| 9 | threshold | 7 | paired | -0.06835 | -0.04186 |
| 9 | top_k | 7 | paired | -0.05021 | -0.02569 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05282 | -0.03461 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05846 | -0.04105 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05846 | -0.04105 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04145 | -0.02438 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.12311 | +0.03792 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04339 | -0.02230 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05044 | -0.02569 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04145 | -0.02438 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04145 | -0.02438 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01615 | -0.01193 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04145 | -0.02438 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05846 | -0.04105 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.05846 | -0.04105 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2056 | 0.0879 | – | – | – |
| 2 | – | – | 4.4756 | – | backward_elimination 0.1329, best_party 0.0692, cost_aware 0.0719, diversity_selection 0.1297, dynamic_selection 0.1979, equal_weights 0.1928, exhaustive_selection 0.1307, forward_selection 0.1276, learned_weights 0.1904, stacking 0.1936, threshold 0.0696, top_k 0.1908 | – | – |
| 3 | – | – | 0.0369 | 0.0804 | – | – | – |
| 4 | – | – | 0.0361 | 0.0791 | – | – | – |
| 5 | – | – | 0.0365 | 0.0812 | – | – | – |
| 6 | – | – | 2.1954 | 0.0866 | – | – | – |
| 7 | – | – | 2.3112 | 0.0853 | – | – | – |
| 8 | – | – | 4.4394 | – | backward_elimination 0.1311, best_party 0.0711, cost_aware 0.0712, diversity_selection 0.1289, dynamic_selection 0.2094, equal_weights 0.1926, exhaustive_selection 0.1340, forward_selection 0.1298, learned_weights 0.1918, stacking 0.1941, threshold 0.0715, top_k 0.1287 | – | – |
| 9 | – | – | 4.4982 | – | backward_elimination 0.1314, best_party 0.0701, cost_aware 0.1386, diversity_selection 0.1303, dynamic_selection 0.1985, equal_weights 0.1992, exhaustive_selection 0.1359, forward_selection 0.1383, learned_weights 0.2036, stacking 0.2082, threshold 0.0752, top_k 0.2053 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
