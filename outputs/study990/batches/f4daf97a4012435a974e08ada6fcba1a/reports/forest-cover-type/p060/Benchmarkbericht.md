# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16743 | 0.15268 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.21927 | 0.29480 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.07490 | 0.05612 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17180 | 0.16765 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41102 | 0.68135 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15247 | 0.14457 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.11231 | 0.06050 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15247 | 0.14457 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15247 | 0.14457 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17878 | 0.20630 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.06170 | 0.05718 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15247 | 0.14457 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15247 | 0.14457 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.11204 | 0.06038 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39838 | 0.64923 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.11231 | 0.06050 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.13598 | 0.13501 |
| 3 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 4 | forest-cover-type | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.11231 | 0.06050 |
| 5 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 6 | forest-cover-type | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 7 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 8 | forest-cover-type | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16991 | 0.16700 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.11892 | 0.07100 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20201 | 0.21758 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.07174 | 0.05393 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.05647 | 0.03589 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38276 | 0.62663 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |
| 9 | forest-cover-type | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19473 | 0.10858 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.04081 | +0.07736 |
| 1 | best_party | 7 | paired | +0.04081 | +0.07736 |
| 1 | cost_aware | 7 | paired | +0.04081 | +0.07736 |
| 1 | diversity_selection | 7 | paired | +0.03833 | +0.06304 |
| 1 | dynamic_selection | 7 | paired | +0.09017 | +0.20516 |
| 1 | equal_weights | 7 | paired | -0.05420 | -0.03353 |
| 1 | exhaustive_selection | 7 | paired | +0.04081 | +0.07736 |
| 1 | forward_selection | 7 | paired | +0.04081 | +0.07736 |
| 1 | learned_weights | 7 | paired | +0.04270 | +0.07800 |
| 1 | stacking | 7 | paired | +0.28192 | +0.59171 |
| 1 | threshold | 7 | paired | +0.04081 | +0.07736 |
| 1 | top_k | 7 | paired | +0.04081 | +0.07736 |
| 2 | backward_elimination | 3 | paired | +0.02767 | +0.05774 |
| 2 | best_party | 3 | paired | -0.01249 | -0.02633 |
| 2 | cost_aware | 3 | paired | +0.02767 | +0.05774 |
| 2 | diversity_selection | 3 | paired | +0.02767 | +0.05774 |
| 2 | dynamic_selection | 3 | paired | +0.05398 | +0.11947 |
| 2 | equal_weights | 3 | paired | -0.06310 | -0.02965 |
| 2 | exhaustive_selection | 3 | paired | +0.02767 | +0.05774 |
| 2 | forward_selection | 3 | paired | +0.02767 | +0.05774 |
| 2 | learned_weights | 3 | paired | -0.01276 | -0.02645 |
| 2 | stacking | 3 | paired | +0.27357 | +0.56240 |
| 2 | threshold | 3 | paired | -0.01249 | -0.02633 |
| 2 | top_k | 3 | paired | +0.01117 | +0.04817 |
| 4 | – | 3 | paired | -0.01249 | -0.02633 |
| 6 | – | 5 | paired | +0.06641 | +0.01978 |
| 8 | – | 7 | paired | +0.04081 | +0.07736 |
| 9 | backward_elimination | 5 | paired | -0.00939 | -0.01780 |
| 9 | best_party | 5 | paired | +0.06641 | +0.01978 |
| 9 | cost_aware | 5 | paired | +0.06641 | +0.01978 |
| 9 | diversity_selection | 5 | paired | +0.06641 | +0.01978 |
| 9 | dynamic_selection | 5 | paired | +0.07369 | +0.12878 |
| 9 | equal_weights | 5 | paired | -0.05658 | -0.03486 |
| 9 | exhaustive_selection | 5 | paired | +0.06641 | +0.01978 |
| 9 | forward_selection | 5 | paired | +0.06641 | +0.01978 |
| 9 | learned_weights | 5 | paired | -0.07184 | -0.05291 |
| 9 | stacking | 5 | paired | +0.25445 | +0.53783 |
| 9 | threshold | 5 | paired | +0.06641 | +0.01978 |
| 9 | top_k | 5 | paired | +0.06641 | +0.01978 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01397 | -0.00045 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04414 | +0.04685 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03947 | +0.04844 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05796 | -0.03268 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.26998 | +0.56398 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03158 | +0.02360 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07261 | +0.15114 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.04497 | +0.05163 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01970 | +0.03910 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.4515 | – | backward_elimination 0.8982, best_party 0.8329, cost_aware 0.9255, diversity_selection 1.5659, dynamic_selection 2.3702, equal_weights 2.3070, exhaustive_selection 0.4885, forward_selection 0.4193, learned_weights 3.0350, stacking 2.9030, threshold 0.4490, top_k 0.4593 | 19169280 | – |
| 2 | – | – | 6.6276 | – | backward_elimination 1.1859, best_party 0.4883, cost_aware 1.0106, diversity_selection 1.0388, dynamic_selection 2.7080, equal_weights 2.3175, exhaustive_selection 1.2648, forward_selection 1.4758, learned_weights 5.0197, stacking 4.4382, threshold 1.0243, top_k 2.0119 | 18944000 | – |
| 3 | – | – | 4.2056 | 1.9679 | – | – | – |
| 4 | – | – | 0.2162 | 0.8942 | – | 11247616 | – |
| 5 | – | – | 3.3318 | 2.0439 | – | – | – |
| 6 | – | – | 0.2339 | 0.9484 | – | 14372864 | – |
| 7 | – | – | 3.7242 | 2.0106 | – | – | – |
| 8 | – | – | 0.3450 | 1.5283 | – | 18579456 | – |
| 9 | – | – | 6.2488 | – | backward_elimination 3.5764, best_party 0.7908, cost_aware 1.5796, diversity_selection 1.1620, dynamic_selection 5.7967, equal_weights 5.3284, exhaustive_selection 1.2081, forward_selection 1.0562, learned_weights 5.5563, stacking 5.3178, threshold 1.0381, top_k 1.1688 | 20680704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
