# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90100 | 0.90937 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89756 | 0.90560 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89816 | 0.90624 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89756 | 0.90560 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89868 | 0.90677 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89756 | 0.90560 |
| 4 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89238 | 0.90059 |
| 5 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89769 | 0.90575 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89696 | 0.90499 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89545 | 0.90367 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89696 | 0.90499 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88860 | 0.89690 |
| 7 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89472 | 0.90341 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89562 | 0.90366 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89649 | 0.90458 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89562 | 0.90366 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89406 | 0.90226 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89562 | 0.90366 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88782 | 0.89613 |
| 9 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90460 | 0.91282 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | +0.01072 | +0.01087 |
| 4 | backward_elimination | 1 | paired | +0.00156 | +0.00163 |
| 4 | best_party | 1 | paired | +0.00156 | +0.00163 |
| 4 | cost_aware | 1 | paired | +0.00156 | +0.00163 |
| 4 | diversity_selection | 1 | paired | +0.00674 | +0.00664 |
| 4 | dynamic_selection | 1 | paired | +0.00734 | +0.00728 |
| 4 | equal_weights | 1 | paired | +0.00674 | +0.00664 |
| 4 | exhaustive_selection | 1 | paired | +0.00156 | +0.00163 |
| 4 | forward_selection | 1 | paired | +0.00156 | +0.00163 |
| 4 | learned_weights | 1 | paired | +0.00156 | +0.00163 |
| 4 | stacking | 1 | paired | +0.00786 | +0.00781 |
| 4 | threshold | 1 | paired | +0.00674 | +0.00664 |
| 4 | top_k | 1 | paired | +0.00156 | +0.00163 |
| 6 | backward_elimination | 2 | paired | -0.00168 | -0.00159 |
| 6 | best_party | 2 | paired | -0.00168 | -0.00159 |
| 6 | cost_aware | 2 | paired | -0.00168 | -0.00159 |
| 6 | diversity_selection | 2 | paired | -0.00168 | -0.00159 |
| 6 | dynamic_selection | 2 | paired | +0.00741 | +0.00725 |
| 6 | equal_weights | 2 | paired | +0.00668 | +0.00650 |
| 6 | exhaustive_selection | 2 | paired | -0.00168 | -0.00159 |
| 6 | forward_selection | 2 | paired | -0.00168 | -0.00159 |
| 6 | learned_weights | 2 | paired | -0.00168 | -0.00159 |
| 6 | stacking | 2 | paired | +0.00517 | +0.00517 |
| 6 | threshold | 2 | paired | +0.00668 | +0.00650 |
| 6 | top_k | 2 | paired | -0.00168 | -0.00159 |
| 7 | – | 5 | paired | +0.00478 | +0.00524 |
| 8 | backward_elimination | 5 | paired | -0.00213 | -0.00203 |
| 8 | best_party | 5 | paired | -0.00213 | -0.00203 |
| 8 | cost_aware | 5 | paired | -0.00213 | -0.00203 |
| 8 | diversity_selection | 5 | paired | +0.00568 | +0.00549 |
| 8 | dynamic_selection | 5 | paired | +0.00655 | +0.00642 |
| 8 | equal_weights | 5 | paired | +0.00568 | +0.00549 |
| 8 | exhaustive_selection | 5 | paired | -0.00213 | -0.00203 |
| 8 | forward_selection | 5 | paired | -0.00213 | -0.00203 |
| 8 | learned_weights | 5 | paired | -0.00213 | -0.00203 |
| 8 | stacking | 5 | paired | +0.00412 | +0.00409 |
| 8 | threshold | 5 | paired | +0.00568 | +0.00549 |
| 8 | top_k | 5 | paired | -0.00213 | -0.00203 |
| 9 | – | 1 | paired | +0.01379 | +0.01385 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00710 | +0.00698 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00637 | +0.00621 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00358 | +0.00351 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00572 | +0.00569 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00075 | -0.00067 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00976 | +0.00999 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00637 | +0.00621 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5238 | 0.5541 | – | – | – |
| 2 | – | – | 2.4898 | 0.5820 | – | – | – |
| 3 | – | – | 0.0098 | 0.4948 | – | – | – |
| 4 | – | – | 2.3510 | – | backward_elimination 0.4660, best_party 0.4147, cost_aware 0.4065, diversity_selection 0.7145, dynamic_selection 0.7654, equal_weights 0.7647, exhaustive_selection 0.4102, forward_selection 0.3892, learned_weights 0.7094, stacking 0.7184, threshold 0.7576, top_k 0.4084 | – | – |
| 5 | – | – | 2.4155 | 0.5420 | – | – | – |
| 6 | – | – | 2.3619 | – | backward_elimination 0.3351, best_party 0.2911, cost_aware 0.2924, diversity_selection 0.2893, dynamic_selection 0.7362, equal_weights 0.7240, exhaustive_selection 0.2997, forward_selection 0.2921, learned_weights 0.7772, stacking 0.7079, threshold 0.6984, top_k 0.2932 | – | – |
| 7 | – | – | 0.0096 | 0.4709 | – | – | – |
| 8 | – | – | 2.2116 | – | backward_elimination 0.2921, best_party 0.2871, cost_aware 0.2850, diversity_selection 0.6621, dynamic_selection 0.6907, equal_weights 0.6807, exhaustive_selection 0.2757, forward_selection 0.2732, learned_weights 0.6942, stacking 0.6623, threshold 0.6865, top_k 0.2797 | – | – |
| 9 | – | – | 0.0103 | 0.3605 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
