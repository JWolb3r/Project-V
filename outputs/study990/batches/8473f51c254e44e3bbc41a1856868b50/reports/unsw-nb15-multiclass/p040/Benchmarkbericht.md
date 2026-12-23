# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21508 | 0.51802 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.22321 | 0.52409 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21508 | 0.51802 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21576 | 0.51982 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21334 | 0.62323 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21564 | 0.52038 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21564 | 0.52038 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21949 | 0.52206 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21564 | 0.52038 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21425 | 0.62422 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21564 | 0.52038 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21463 | 0.51948 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21577 | 0.51983 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21564 | 0.52038 |
| 6 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21018 | 0.50362 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.23649 | 0.53589 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21018 | 0.50362 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21368 | 0.50792 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.25514 | 0.63209 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.21366 | 0.50791 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00242 | -0.00590 |
| 1 | best_party | 4 | paired | +0.00242 | -0.00590 |
| 1 | cost_aware | 4 | paired | +0.00242 | -0.00590 |
| 1 | diversity_selection | 4 | paired | +0.00173 | -0.00771 |
| 1 | dynamic_selection | 4 | paired | +0.00985 | -0.00164 |
| 1 | equal_weights | 4 | paired | +0.00173 | -0.00771 |
| 1 | exhaustive_selection | 4 | paired | +0.00242 | -0.00590 |
| 1 | forward_selection | 4 | paired | +0.00242 | -0.00590 |
| 1 | learned_weights | 4 | paired | +0.00240 | -0.00591 |
| 1 | stacking | 4 | paired | -0.00002 | +0.09750 |
| 1 | threshold | 4 | paired | +0.00242 | -0.00590 |
| 1 | top_k | 4 | paired | +0.00242 | -0.00590 |
| 2 | backward_elimination | 7 | paired | +0.00273 | -0.00575 |
| 2 | best_party | 7 | paired | +0.00375 | -0.00485 |
| 2 | cost_aware | 7 | paired | +0.00375 | -0.00485 |
| 2 | diversity_selection | 7 | paired | +0.00273 | -0.00575 |
| 2 | dynamic_selection | 7 | paired | +0.00759 | -0.00317 |
| 2 | equal_weights | 7 | paired | +0.00273 | -0.00575 |
| 2 | exhaustive_selection | 7 | paired | +0.00273 | -0.00575 |
| 2 | forward_selection | 7 | paired | +0.00273 | -0.00575 |
| 2 | learned_weights | 7 | paired | +0.00374 | -0.00485 |
| 2 | stacking | 7 | paired | +0.00235 | +0.09898 |
| 2 | threshold | 7 | paired | +0.00375 | -0.00485 |
| 2 | top_k | 7 | paired | +0.00273 | -0.00575 |
| 3 | – | 4 | paired | +0.00242 | -0.00590 |
| 5 | – | 7 | paired | +0.00375 | -0.00485 |
| 6 | – | 9 | paired | +0.00237 | -0.02100 |
| 8 | backward_elimination | 9 | paired | +0.00237 | -0.02100 |
| 8 | best_party | 9 | paired | +0.00237 | -0.02100 |
| 8 | cost_aware | 9 | paired | +0.00237 | -0.02100 |
| 8 | diversity_selection | 9 | paired | -0.00111 | -0.02529 |
| 8 | dynamic_selection | 9 | paired | +0.02521 | +0.00698 |
| 8 | equal_weights | 9 | paired | -0.00111 | -0.02529 |
| 8 | exhaustive_selection | 9 | paired | +0.00237 | -0.02100 |
| 8 | forward_selection | 9 | paired | +0.00237 | -0.02100 |
| 8 | learned_weights | 9 | paired | +0.00239 | -0.02099 |
| 8 | stacking | 9 | paired | +0.04386 | +0.10318 |
| 8 | threshold | 9 | paired | +0.00237 | -0.02100 |
| 8 | top_k | 9 | paired | +0.00237 | -0.02100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00285 | -0.01059 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00251 | -0.01089 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01422 | +0.00072 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00285 | -0.01059 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00112 | -0.01292 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00285 | -0.01059 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00112 | -0.01292 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00285 | -0.01059 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.01540 | +0.09989 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00251 | -0.01089 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00285 | -0.01059 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00251 | -0.01089 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00251 | -0.01089 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2238 | – | backward_elimination 9.0214, best_party 8.5709, cost_aware 8.3923, diversity_selection 10.5163, dynamic_selection 9.8157, equal_weights 10.4546, exhaustive_selection 8.6606, forward_selection 9.1181, learned_weights 11.5623, stacking 10.0620, threshold 8.0939, top_k 8.6907 | 26177536 | – |
| 2 | – | – | 1.3061 | – | backward_elimination 10.2446, best_party 9.0856, cost_aware 7.3397, diversity_selection 9.1327, dynamic_selection 10.7672, equal_weights 9.4000, exhaustive_selection 10.4891, forward_selection 8.6242, learned_weights 9.6470, stacking 9.5505, threshold 8.5638, top_k 8.4236 | 25714688 | – |
| 3 | – | – | 0.1646 | 8.0097 | – | 3846144 | – |
| 4 | – | – | 1.7048 | 9.3853 | – | – | – |
| 5 | – | – | 0.1120 | 7.9861 | – | 3985408 | – |
| 6 | – | – | 0.1295 | 7.5414 | – | 5574656 | – |
| 7 | – | – | 1.0592 | 9.6273 | – | – | – |
| 8 | – | – | 1.2248 | – | backward_elimination 9.9810, best_party 6.9866, cost_aware 8.6692, diversity_selection 8.2936, dynamic_selection 8.7767, equal_weights 10.1966, exhaustive_selection 8.5449, forward_selection 7.7638, learned_weights 10.1480, stacking 8.5310, threshold 8.2812, top_k 6.7535 | 26030080 | – |
| 9 | – | – | 1.3263 | 9.3206 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
