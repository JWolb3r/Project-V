# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.71010 | 0.78780 |
| 1 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65099 | 0.78069 |
| 1 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73938 | 0.79049 |
| 1 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 1 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 2 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.70833 | 0.78624 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65864 | 0.76512 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67089 | 0.78157 |
| 6 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68284 | 0.78373 |
| 6 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67089 | 0.78157 |
| 6 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.73261 | 0.79107 |
| 6 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 6 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 8 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65864 | 0.76512 |
| 8 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65864 | 0.76512 |
| 8 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 8 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67550 | 0.77739 |
| 8 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 8 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 8 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 8 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65864 | 0.76512 |
| 8 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.72019 | 0.78612 |
| 8 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65864 | 0.76512 |
| 8 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66455 | 0.77924 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68154 | 0.77439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.04250 | -0.02484 |
| 1 | best_party | 7 | paired | -0.04250 | -0.02484 |
| 1 | cost_aware | 7 | paired | -0.04250 | -0.02484 |
| 1 | diversity_selection | 7 | paired | -0.04250 | -0.02484 |
| 1 | dynamic_selection | 7 | paired | -0.04074 | -0.02328 |
| 1 | equal_weights | 7 | paired | -0.09985 | -0.03039 |
| 1 | exhaustive_selection | 7 | paired | -0.04250 | -0.02484 |
| 1 | forward_selection | 7 | paired | -0.04250 | -0.02484 |
| 1 | learned_weights | 7 | paired | -0.04250 | -0.02484 |
| 1 | stacking | 7 | paired | -0.01146 | -0.02059 |
| 1 | threshold | 7 | paired | -0.04250 | -0.02484 |
| 1 | top_k | 7 | paired | -0.04250 | -0.02484 |
| 2 | – | 7 | paired | -0.04250 | -0.02484 |
| 4 | – | 5 | paired | -0.09393 | -0.04330 |
| 6 | backward_elimination | 3 | paired | -0.06631 | -0.03835 |
| 6 | best_party | 3 | paired | -0.06631 | -0.03835 |
| 6 | cost_aware | 3 | paired | -0.06631 | -0.03835 |
| 6 | diversity_selection | 3 | paired | -0.07696 | -0.03116 |
| 6 | dynamic_selection | 3 | paired | -0.06501 | -0.02900 |
| 6 | equal_weights | 3 | paired | -0.07696 | -0.03116 |
| 6 | exhaustive_selection | 3 | paired | -0.06631 | -0.03835 |
| 6 | forward_selection | 3 | paired | -0.06631 | -0.03835 |
| 6 | learned_weights | 3 | paired | -0.06631 | -0.03835 |
| 6 | stacking | 3 | paired | -0.01525 | -0.02166 |
| 6 | threshold | 3 | paired | -0.06631 | -0.03835 |
| 6 | top_k | 3 | paired | -0.06631 | -0.03835 |
| 8 | backward_elimination | 5 | paired | -0.08802 | -0.02918 |
| 8 | best_party | 5 | paired | -0.09393 | -0.04330 |
| 8 | cost_aware | 5 | paired | -0.09393 | -0.04330 |
| 8 | diversity_selection | 5 | paired | -0.08802 | -0.02918 |
| 8 | dynamic_selection | 5 | paired | -0.07707 | -0.03103 |
| 8 | equal_weights | 5 | paired | -0.08802 | -0.02918 |
| 8 | exhaustive_selection | 5 | paired | -0.08802 | -0.02918 |
| 8 | forward_selection | 5 | paired | -0.08802 | -0.02918 |
| 8 | learned_weights | 5 | paired | -0.09393 | -0.04330 |
| 8 | stacking | 5 | paired | -0.03238 | -0.02231 |
| 8 | threshold | 5 | paired | -0.09393 | -0.04330 |
| 8 | top_k | 5 | paired | -0.08802 | -0.02918 |
| 9 | – | 3 | paired | -0.06631 | -0.03835 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01969 | -0.02152 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06916 | -0.02839 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08828 | -0.03024 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06094 | -0.02777 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.1708 | – | backward_elimination 0.6276, best_party 0.5974, cost_aware 0.6035, diversity_selection 0.6106, dynamic_selection 1.1922, equal_weights 1.1754, exhaustive_selection 0.5994, forward_selection 0.6011, learned_weights 1.1729, stacking 1.1814, threshold 0.5969, top_k 0.5969 | – | – |
| 2 | – | – | 0.0381 | 0.7000 | – | – | – |
| 3 | – | – | 15.3247 | 0.7223 | – | – | – |
| 4 | – | – | 0.0502 | 0.7254 | – | – | – |
| 5 | – | – | 15.0913 | 0.7279 | – | – | – |
| 6 | – | – | 20.9218 | – | backward_elimination 0.6019, best_party 0.5895, cost_aware 0.6086, diversity_selection 1.2839, dynamic_selection 1.3121, equal_weights 1.2656, exhaustive_selection 0.6432, forward_selection 0.6454, learned_weights 1.2742, stacking 1.2767, threshold 0.6450, top_k 0.6492 | – | – |
| 7 | – | – | 15.5093 | 0.7014 | – | – | – |
| 8 | – | – | 19.3029 | – | backward_elimination 1.1753, best_party 0.5969, cost_aware 0.5895, diversity_selection 1.1872, dynamic_selection 1.2062, equal_weights 1.3884, exhaustive_selection 1.2487, forward_selection 1.2599, learned_weights 1.2555, stacking 1.2701, threshold 0.6593, top_k 1.2745 | – | – |
| 9 | – | – | 0.0505 | 0.7316 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
