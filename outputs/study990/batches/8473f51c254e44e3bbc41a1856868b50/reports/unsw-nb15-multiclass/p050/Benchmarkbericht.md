# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20250 | 0.43577 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20109 | 0.44222 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.22627 | 0.48423 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19514 | 0.37760 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20002 | 0.41780 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.24024 | 0.65079 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20300 | 0.44352 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20351 | 0.44046 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20204 | 0.43496 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20250 | 0.43577 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20250 | 0.43577 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20204 | 0.43496 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.23287 | 0.47907 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.17777 | 0.33867 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20204 | 0.43496 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20204 | 0.43496 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.18737 | 0.35333 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.24757 | 0.62298 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20250 | 0.43577 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20026 | 0.43273 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20327 | 0.43923 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20351 | 0.44046 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20351 | 0.44046 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20327 | 0.43923 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.21865 | 0.48334 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.19157 | 0.36854 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20327 | 0.43923 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20327 | 0.43923 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.21056 | 0.43920 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25705 | 0.62535 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20351 | 0.44046 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.20351 | 0.44046 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01036 | -0.08221 |
| 3 | – | 7 | paired | -0.00940 | -0.08947 |
| 4 | backward_elimination | 1 | paired | -0.01036 | -0.08221 |
| 4 | best_party | 1 | paired | -0.01036 | -0.08221 |
| 4 | cost_aware | 1 | paired | -0.01036 | -0.08221 |
| 4 | diversity_selection | 1 | paired | -0.01227 | -0.08351 |
| 4 | dynamic_selection | 1 | paired | +0.01292 | -0.04150 |
| 4 | equal_weights | 1 | paired | -0.01821 | -0.14813 |
| 4 | exhaustive_selection | 1 | paired | -0.01036 | -0.08221 |
| 4 | forward_selection | 1 | paired | -0.01036 | -0.08221 |
| 4 | learned_weights | 1 | paired | -0.01333 | -0.10793 |
| 4 | stacking | 1 | paired | +0.02688 | +0.12506 |
| 4 | threshold | 1 | paired | -0.01036 | -0.08221 |
| 4 | top_k | 1 | paired | -0.01036 | -0.08221 |
| 5 | – | 9 | paired | -0.00777 | -0.08846 |
| 6 | backward_elimination | 7 | paired | -0.00986 | -0.09028 |
| 6 | best_party | 7 | paired | -0.00940 | -0.08947 |
| 6 | cost_aware | 7 | paired | -0.00940 | -0.08947 |
| 6 | diversity_selection | 7 | paired | -0.00986 | -0.09028 |
| 6 | dynamic_selection | 7 | paired | +0.02098 | -0.04616 |
| 6 | equal_weights | 7 | paired | -0.03413 | -0.18656 |
| 6 | exhaustive_selection | 7 | paired | -0.00986 | -0.09028 |
| 6 | forward_selection | 7 | paired | -0.00986 | -0.09028 |
| 6 | learned_weights | 7 | paired | -0.02453 | -0.17190 |
| 6 | stacking | 7 | paired | +0.03567 | +0.09775 |
| 6 | threshold | 7 | paired | -0.00940 | -0.08947 |
| 6 | top_k | 7 | paired | -0.01164 | -0.09250 |
| 8 | backward_elimination | 9 | paired | -0.00802 | -0.08968 |
| 8 | best_party | 9 | paired | -0.00777 | -0.08846 |
| 8 | cost_aware | 9 | paired | -0.00777 | -0.08846 |
| 8 | diversity_selection | 9 | paired | -0.00802 | -0.08968 |
| 8 | dynamic_selection | 9 | paired | +0.00736 | -0.04557 |
| 8 | equal_weights | 9 | paired | -0.01972 | -0.16037 |
| 8 | exhaustive_selection | 9 | paired | -0.00802 | -0.08968 |
| 8 | forward_selection | 9 | paired | -0.00802 | -0.08968 |
| 8 | learned_weights | 9 | paired | -0.00072 | -0.08972 |
| 8 | stacking | 9 | paired | +0.04576 | +0.09643 |
| 8 | threshold | 9 | paired | -0.00777 | -0.08846 |
| 8 | top_k | 9 | paired | -0.00777 | -0.08846 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.03611 | +0.10642 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00941 | -0.08739 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01375 | -0.04441 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00992 | -0.08772 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00918 | -0.08671 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00941 | -0.08739 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00941 | -0.08739 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01005 | -0.08782 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00918 | -0.08671 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01286 | -0.12318 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.02402 | -0.16502 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00918 | -0.08671 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00918 | -0.08671 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0881 | 9.6848 | – | – | – |
| 2 | – | – | 0.1545 | 8.3354 | – | 3555328 | – |
| 3 | – | – | 0.1491 | 8.9842 | – | 4857856 | – |
| 4 | – | – | 1.1593 | – | backward_elimination 8.2213, best_party 7.0242, cost_aware 7.0028, diversity_selection 7.2830, dynamic_selection 8.9284, equal_weights 8.4661, exhaustive_selection 7.6564, forward_selection 6.2482, learned_weights 9.5722, stacking 9.9191, threshold 7.7637, top_k 6.4754 | 21778432 | – |
| 5 | – | – | 0.0557 | 7.3413 | – | 4296704 | – |
| 6 | – | – | 1.5763 | – | backward_elimination 9.3601, best_party 8.8002, cost_aware 8.1567, diversity_selection 8.9920, dynamic_selection 9.8664, equal_weights 9.0338, exhaustive_selection 8.6924, forward_selection 9.4505, learned_weights 10.5561, stacking 9.0450, threshold 6.1567, top_k 7.7095 | 24264704 | – |
| 7 | – | – | 1.0663 | 8.9996 | – | – | – |
| 8 | – | – | 1.5050 | – | backward_elimination 8.0582, best_party 6.1802, cost_aware 7.6471, diversity_selection 7.8893, dynamic_selection 8.0603, equal_weights 9.7966, exhaustive_selection 8.2793, forward_selection 9.0393, learned_weights 10.3030, stacking 10.0234, threshold 7.3907, top_k 8.3459 | 26730496 | – |
| 9 | – | – | 1.2262 | 9.8942 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
