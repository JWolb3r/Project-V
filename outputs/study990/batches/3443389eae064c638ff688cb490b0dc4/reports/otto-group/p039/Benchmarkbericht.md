# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52450 | 0.64665 |
| 2 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46392 | 0.51963 |
| 2 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49379 | 0.59058 |
| 2 | otto-group | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52209 | 0.66613 |
| 2 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 2 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |
| 3 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 4 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51020 | 0.63421 |
| 4 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47088 | 0.51761 |
| 4 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51295 | 0.59219 |
| 4 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52550 | 0.66411 |
| 4 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 4 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50784 | 0.58613 |
| 6 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 7 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 8 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47342 | 0.53757 |
| 8 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50723 | 0.63559 |
| 8 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47342 | 0.53757 |
| 8 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47203 | 0.57644 |
| 8 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53328 | 0.66290 |
| 8 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 8 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.46758 | 0.57272 |
| 9 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49138 | 0.58848 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.03960 | -0.02505 |
| 2 | best_party | 6 | paired | -0.03960 | -0.02505 |
| 2 | cost_aware | 6 | paired | -0.03960 | -0.02505 |
| 2 | diversity_selection | 6 | paired | -0.03960 | -0.02505 |
| 2 | dynamic_selection | 6 | paired | -0.00648 | +0.03313 |
| 2 | equal_weights | 6 | paired | -0.06706 | -0.09389 |
| 2 | exhaustive_selection | 6 | paired | -0.03960 | -0.02505 |
| 2 | forward_selection | 6 | paired | -0.03960 | -0.02505 |
| 2 | learned_weights | 6 | paired | -0.03719 | -0.02295 |
| 2 | stacking | 6 | paired | -0.00889 | +0.05260 |
| 2 | threshold | 6 | paired | -0.03960 | -0.02505 |
| 2 | top_k | 6 | paired | -0.03960 | -0.02505 |
| 3 | – | 1 | paired | -0.06471 | -0.04032 |
| 4 | backward_elimination | 7 | paired | -0.03047 | -0.03103 |
| 4 | best_party | 7 | paired | -0.03047 | -0.03103 |
| 4 | cost_aware | 7 | paired | -0.03047 | -0.03103 |
| 4 | diversity_selection | 7 | paired | -0.03047 | -0.03103 |
| 4 | dynamic_selection | 7 | paired | -0.02811 | +0.01705 |
| 4 | equal_weights | 7 | paired | -0.06743 | -0.09955 |
| 4 | exhaustive_selection | 7 | paired | -0.03047 | -0.03103 |
| 4 | forward_selection | 7 | paired | -0.03047 | -0.03103 |
| 4 | learned_weights | 7 | paired | -0.02536 | -0.02497 |
| 4 | stacking | 7 | paired | -0.01281 | +0.04695 |
| 4 | threshold | 7 | paired | -0.03047 | -0.03103 |
| 4 | top_k | 7 | paired | -0.03047 | -0.03103 |
| 5 | – | 7 | paired | -0.03047 | -0.03103 |
| 8 | backward_elimination | 1 | paired | -0.06471 | -0.04032 |
| 8 | best_party | 1 | paired | -0.06471 | -0.04032 |
| 8 | cost_aware | 1 | paired | -0.06471 | -0.04032 |
| 8 | diversity_selection | 1 | paired | -0.05887 | -0.07547 |
| 8 | dynamic_selection | 1 | paired | -0.02507 | +0.02254 |
| 8 | equal_weights | 1 | paired | -0.05887 | -0.07547 |
| 8 | exhaustive_selection | 1 | paired | -0.06471 | -0.04032 |
| 8 | forward_selection | 1 | paired | -0.06471 | -0.04032 |
| 8 | learned_weights | 1 | paired | -0.06027 | -0.03660 |
| 8 | stacking | 1 | paired | +0.00099 | +0.04985 |
| 8 | threshold | 1 | paired | -0.06471 | -0.04032 |
| 8 | top_k | 1 | paired | -0.06471 | -0.04032 |
| 9 | – | 6 | paired | -0.03960 | -0.02505 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01988 | +0.02424 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04094 | -0.02817 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06445 | -0.08964 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00691 | +0.04980 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04298 | -0.04385 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04493 | -0.03213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4388 | 0.3444 | – | – | – |
| 2 | – | – | 0.4751 | – | backward_elimination 0.1276, best_party 0.1496, cost_aware 0.1356, diversity_selection 0.1547, dynamic_selection 0.3970, equal_weights 0.4098, exhaustive_selection 0.1258, forward_selection 0.1148, learned_weights 0.4092, stacking 0.3918, threshold 0.1266, top_k 0.1200 | 13479936 | – |
| 3 | – | – | 0.0482 | 0.1472 | – | 1531904 | – |
| 4 | – | – | 0.4585 | – | backward_elimination 0.1918, best_party 0.1353, cost_aware 0.1482, diversity_selection 0.1868, dynamic_selection 0.3166, equal_weights 0.3615, exhaustive_selection 0.1729, forward_selection 0.1615, learned_weights 0.3630, stacking 0.3227, threshold 0.1365, top_k 0.1482 | 11022336 | – |
| 5 | – | – | 0.0302 | 0.2005 | – | 1867776 | – |
| 6 | – | – | 0.4524 | 0.3048 | – | – | – |
| 7 | – | – | 0.4515 | 0.3314 | – | – | – |
| 8 | – | – | 0.5216 | – | backward_elimination 0.1401, best_party 0.1471, cost_aware 0.1382, diversity_selection 0.2427, dynamic_selection 0.2738, equal_weights 0.2944, exhaustive_selection 0.1743, forward_selection 0.1785, learned_weights 0.2794, stacking 0.3051, threshold 0.1476, top_k 0.1652 | 12226560 | – |
| 9 | – | – | 0.0316 | 0.1737 | – | 3837952 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
