# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70017 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69203 | 0.77999 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69203 | 0.77999 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70017 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58204 | 0.77005 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.62809 | 0.78424 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70017 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70017 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68273 | 0.78992 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71751 | 0.80057 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69268 | 0.79702 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70017 | 0.79205 |
| 3 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70176 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 5 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70553 | 0.79347 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55240 | 0.76366 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63499 | 0.78424 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68967 | 0.78921 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71404 | 0.79702 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69483 | 0.79844 |
| 8 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56047 | 0.76792 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64329 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69866 | 0.79702 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72274 | 0.80341 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68899 | 0.78850 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.00988 | -0.00213 |
| 2 | best_party | 5 | paired | -0.01801 | -0.01419 |
| 2 | cost_aware | 5 | paired | -0.01801 | -0.01419 |
| 2 | diversity_selection | 5 | paired | -0.00988 | -0.00213 |
| 2 | dynamic_selection | 5 | paired | -0.12800 | -0.02413 |
| 2 | equal_weights | 5 | paired | -0.08195 | -0.00994 |
| 2 | exhaustive_selection | 5 | paired | -0.00988 | -0.00213 |
| 2 | forward_selection | 5 | paired | -0.00988 | -0.00213 |
| 2 | learned_weights | 5 | paired | -0.02732 | -0.00426 |
| 2 | stacking | 5 | paired | +0.00747 | +0.00639 |
| 2 | threshold | 5 | paired | -0.01736 | +0.00284 |
| 2 | top_k | 5 | paired | -0.00988 | -0.00213 |
| 3 | – | 5 | paired | -0.00828 | -0.00994 |
| 4 | – | 6 | paired | -0.01269 | -0.00923 |
| 7 | – | 1 | paired | +0.00239 | -0.00426 |
| 8 | backward_elimination | 1 | paired | +0.00239 | -0.00426 |
| 8 | best_party | 1 | paired | +0.00239 | -0.00426 |
| 8 | cost_aware | 1 | paired | +0.00239 | -0.00426 |
| 8 | diversity_selection | 1 | paired | -0.00431 | +0.00142 |
| 8 | dynamic_selection | 1 | paired | -0.15744 | -0.02839 |
| 8 | equal_weights | 1 | paired | -0.07485 | -0.00781 |
| 8 | exhaustive_selection | 1 | paired | +0.00239 | -0.00426 |
| 8 | forward_selection | 1 | paired | +0.00239 | -0.00426 |
| 8 | learned_weights | 1 | paired | -0.02017 | -0.00284 |
| 8 | stacking | 1 | paired | +0.00420 | +0.00497 |
| 8 | threshold | 1 | paired | -0.01501 | +0.00639 |
| 8 | top_k | 1 | paired | +0.00239 | -0.00426 |
| 9 | backward_elimination | 6 | paired | -0.02974 | -0.01207 |
| 9 | best_party | 6 | paired | -0.01269 | -0.00923 |
| 9 | cost_aware | 6 | paired | -0.01269 | -0.00923 |
| 9 | diversity_selection | 6 | paired | -0.02974 | -0.01207 |
| 9 | dynamic_selection | 6 | paired | -0.15827 | -0.03265 |
| 9 | equal_weights | 6 | paired | -0.07545 | -0.01207 |
| 9 | exhaustive_selection | 6 | paired | -0.02974 | -0.01207 |
| 9 | forward_selection | 6 | paired | -0.02974 | -0.01207 |
| 9 | learned_weights | 6 | paired | -0.02008 | -0.00355 |
| 9 | stacking | 6 | paired | +0.00400 | +0.00284 |
| 9 | threshold | 6 | paired | -0.02974 | -0.01207 |
| 9 | top_k | 6 | paired | -0.02974 | -0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01464 | -0.00426 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00944 | -0.00923 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14790 | -0.02839 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01241 | -0.00615 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00619 | -0.00781 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01241 | -0.00615 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00523 | +0.00473 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.07742 | -0.00994 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01241 | -0.00615 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02071 | -0.00095 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00944 | -0.00923 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01241 | -0.00615 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02252 | -0.00355 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2334 | 0.0216 | – | – | – |
| 2 | – | – | 0.7575 | – | backward_elimination 0.0316, best_party 0.0160, cost_aware 0.0157, diversity_selection 0.0259, dynamic_selection 0.0592, equal_weights 0.0568, exhaustive_selection 0.0244, forward_selection 0.0243, learned_weights 0.0562, stacking 0.0570, threshold 0.0373, top_k 0.0239 | – | – |
| 3 | – | – | 0.0082 | 0.0110 | – | – | – |
| 4 | – | – | 0.0084 | 0.0104 | – | – | – |
| 5 | – | – | 0.2368 | 0.0223 | – | – | – |
| 6 | – | – | 0.2377 | 0.0235 | – | – | – |
| 7 | – | – | 0.0084 | 0.0115 | – | – | – |
| 8 | – | – | 0.6859 | – | backward_elimination 0.0100, best_party 0.0116, cost_aware 0.0103, diversity_selection 0.0248, dynamic_selection 0.0574, equal_weights 0.0587, exhaustive_selection 0.0098, forward_selection 0.0097, learned_weights 0.0545, stacking 0.0554, threshold 0.0373, top_k 0.0096 | – | – |
| 9 | – | – | 0.7961 | – | backward_elimination 0.0230, best_party 0.0102, cost_aware 0.0100, diversity_selection 0.0228, dynamic_selection 0.0631, equal_weights 0.0603, exhaustive_selection 0.0233, forward_selection 0.0238, learned_weights 0.0595, stacking 0.0593, threshold 0.0230, top_k 0.0243 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
