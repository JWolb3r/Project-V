# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 2 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61345 | 0.70297 |
| 2 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64327 | 0.73190 |
| 2 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 2 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62228 | 0.73465 |
| 2 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 2 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 2 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 2 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64283 | 0.72818 |
| 2 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.68940 | 0.76204 |
| 2 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61345 | 0.70297 |
| 2 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63861 | 0.73780 |
| 3 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61345 | 0.70297 |
| 4 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63851 | 0.72600 |
| 4 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61410 | 0.70863 |
| 4 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63851 | 0.72600 |
| 4 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63851 | 0.72600 |
| 4 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62442 | 0.73618 |
| 4 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64180 | 0.73537 |
| 4 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63851 | 0.72600 |
| 4 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63851 | 0.72600 |
| 4 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63898 | 0.73198 |
| 4 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69371 | 0.76252 |
| 4 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61410 | 0.70863 |
| 4 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64180 | 0.73537 |
| 5 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61410 | 0.70863 |
| 6 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 7 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61038 | 0.70540 |
| 8 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61038 | 0.70540 |
| 8 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65108 | 0.73618 |
| 8 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63202 | 0.74119 |
| 8 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64128 | 0.73279 |
| 8 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69904 | 0.76810 |
| 8 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61038 | 0.70540 |
| 8 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64093 | 0.74038 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.06951 | -0.02973 |
| 2 | best_party | 6 | paired | -0.09467 | -0.06456 |
| 2 | cost_aware | 6 | paired | -0.06486 | -0.03563 |
| 2 | diversity_selection | 6 | paired | -0.06951 | -0.02973 |
| 2 | dynamic_selection | 6 | paired | -0.08585 | -0.03289 |
| 2 | equal_weights | 6 | paired | -0.06951 | -0.02973 |
| 2 | exhaustive_selection | 6 | paired | -0.06951 | -0.02973 |
| 2 | forward_selection | 6 | paired | -0.06951 | -0.02973 |
| 2 | learned_weights | 6 | paired | -0.06530 | -0.03935 |
| 2 | stacking | 6 | paired | -0.01873 | -0.00549 |
| 2 | threshold | 6 | paired | -0.09467 | -0.06456 |
| 2 | top_k | 6 | paired | -0.06951 | -0.02973 |
| 3 | – | 6 | paired | -0.09467 | -0.06456 |
| 4 | backward_elimination | 9 | paired | -0.06904 | -0.04153 |
| 4 | best_party | 9 | paired | -0.09346 | -0.05890 |
| 4 | cost_aware | 9 | paired | -0.06904 | -0.04153 |
| 4 | diversity_selection | 9 | paired | -0.06904 | -0.04153 |
| 4 | dynamic_selection | 9 | paired | -0.08313 | -0.03135 |
| 4 | equal_weights | 9 | paired | -0.06575 | -0.03216 |
| 4 | exhaustive_selection | 9 | paired | -0.06904 | -0.04153 |
| 4 | forward_selection | 9 | paired | -0.06904 | -0.04153 |
| 4 | learned_weights | 9 | paired | -0.06857 | -0.03555 |
| 4 | stacking | 9 | paired | -0.01384 | -0.00501 |
| 4 | threshold | 9 | paired | -0.09346 | -0.05890 |
| 4 | top_k | 9 | paired | -0.06575 | -0.03216 |
| 5 | – | 9 | paired | -0.09346 | -0.05890 |
| 7 | – | 1 | paired | -0.09647 | -0.06189 |
| 8 | backward_elimination | 1 | paired | -0.06591 | -0.02691 |
| 8 | best_party | 1 | paired | -0.09647 | -0.06189 |
| 8 | cost_aware | 1 | paired | -0.05577 | -0.03111 |
| 8 | diversity_selection | 1 | paired | -0.06591 | -0.02691 |
| 8 | dynamic_selection | 1 | paired | -0.07482 | -0.02610 |
| 8 | equal_weights | 1 | paired | -0.06591 | -0.02691 |
| 8 | exhaustive_selection | 1 | paired | -0.06591 | -0.02691 |
| 8 | forward_selection | 1 | paired | -0.06591 | -0.02691 |
| 8 | learned_weights | 1 | paired | -0.06556 | -0.03450 |
| 8 | stacking | 1 | paired | -0.00781 | +0.00081 |
| 8 | threshold | 1 | paired | -0.09647 | -0.06189 |
| 8 | top_k | 1 | paired | -0.06591 | -0.02691 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06706 | -0.02960 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08127 | -0.03011 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01346 | -0.00323 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06648 | -0.03647 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06322 | -0.03609 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.06706 | -0.02960 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3301 | 3.3593 | – | – | – |
| 2 | – | – | 0.6348 | – | backward_elimination 8.7995, best_party 2.3272, cost_aware 3.6613, diversity_selection 8.0696, dynamic_selection 6.5688, equal_weights 6.3418, exhaustive_selection 7.9370, forward_selection 8.9943, learned_weights 7.5896, stacking 9.3285, threshold 2.5618, top_k 8.4254 | 10690560 | – |
| 3 | – | – | 0.0587 | 2.0152 | – | 1183744 | – |
| 4 | – | – | 0.5240 | – | backward_elimination 4.6813, best_party 3.4284, cost_aware 4.0580, diversity_selection 6.3768, dynamic_selection 7.5587, equal_weights 7.8625, exhaustive_selection 4.9205, forward_selection 3.9916, learned_weights 6.1123, stacking 9.0425, threshold 3.1635, top_k 9.5484 | 11399168 | – |
| 5 | – | – | 0.0501 | 1.7615 | – | 1150976 | – |
| 6 | – | – | 0.2779 | 4.0249 | – | – | – |
| 7 | – | – | 0.0497 | 1.7483 | – | 1548288 | – |
| 8 | – | – | 0.4478 | – | backward_elimination 9.2586, best_party 1.9700, cost_aware 5.5740, diversity_selection 9.0951, dynamic_selection 7.8682, equal_weights 8.0691, exhaustive_selection 6.1964, forward_selection 7.1520, learned_weights 6.4549, stacking 6.1057, threshold 2.1849, top_k 7.3721 | 10768384 | – |
| 9 | – | – | 0.3212 | 3.3736 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
