# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 2 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65864 | 0.76512 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 6 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65864 | 0.76512 |
| 6 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65864 | 0.76512 |
| 6 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 6 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67550 | 0.77739 |
| 6 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 6 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 6 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 6 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65864 | 0.76512 |
| 6 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72019 | 0.78612 |
| 6 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65864 | 0.76512 |
| 6 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66455 | 0.77924 |
| 7 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71010 | 0.78780 |
| 7 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65099 | 0.78069 |
| 7 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73938 | 0.79049 |
| 7 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 7 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70833 | 0.78624 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67089 | 0.78157 |
| 9 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68284 | 0.78373 |
| 9 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67089 | 0.78157 |
| 9 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.73261 | 0.79107 |
| 9 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |
| 9 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68154 | 0.77439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.04250 | -0.02484 |
| 2 | – | 3 | paired | -0.06631 | -0.03835 |
| 4 | – | 5 | paired | -0.09393 | -0.04330 |
| 6 | backward_elimination | 5 | paired | -0.08802 | -0.02918 |
| 6 | best_party | 5 | paired | -0.09393 | -0.04330 |
| 6 | cost_aware | 5 | paired | -0.09393 | -0.04330 |
| 6 | diversity_selection | 5 | paired | -0.08802 | -0.02918 |
| 6 | dynamic_selection | 5 | paired | -0.07707 | -0.03103 |
| 6 | equal_weights | 5 | paired | -0.08802 | -0.02918 |
| 6 | exhaustive_selection | 5 | paired | -0.08802 | -0.02918 |
| 6 | forward_selection | 5 | paired | -0.08802 | -0.02918 |
| 6 | learned_weights | 5 | paired | -0.09393 | -0.04330 |
| 6 | stacking | 5 | paired | -0.03238 | -0.02231 |
| 6 | threshold | 5 | paired | -0.09393 | -0.04330 |
| 6 | top_k | 5 | paired | -0.08802 | -0.02918 |
| 7 | backward_elimination | 8 | paired | -0.04250 | -0.02484 |
| 7 | best_party | 8 | paired | -0.04250 | -0.02484 |
| 7 | cost_aware | 8 | paired | -0.04250 | -0.02484 |
| 7 | diversity_selection | 8 | paired | -0.04250 | -0.02484 |
| 7 | dynamic_selection | 8 | paired | -0.04074 | -0.02328 |
| 7 | equal_weights | 8 | paired | -0.09985 | -0.03039 |
| 7 | exhaustive_selection | 8 | paired | -0.04250 | -0.02484 |
| 7 | forward_selection | 8 | paired | -0.04250 | -0.02484 |
| 7 | learned_weights | 8 | paired | -0.04250 | -0.02484 |
| 7 | stacking | 8 | paired | -0.01146 | -0.02059 |
| 7 | threshold | 8 | paired | -0.04250 | -0.02484 |
| 7 | top_k | 8 | paired | -0.04250 | -0.02484 |
| 9 | backward_elimination | 3 | paired | -0.06631 | -0.03835 |
| 9 | best_party | 3 | paired | -0.06631 | -0.03835 |
| 9 | cost_aware | 3 | paired | -0.06631 | -0.03835 |
| 9 | diversity_selection | 3 | paired | -0.07696 | -0.03116 |
| 9 | dynamic_selection | 3 | paired | -0.06501 | -0.02900 |
| 9 | equal_weights | 3 | paired | -0.07696 | -0.03116 |
| 9 | exhaustive_selection | 3 | paired | -0.06631 | -0.03835 |
| 9 | forward_selection | 3 | paired | -0.06631 | -0.03835 |
| 9 | learned_weights | 3 | paired | -0.06631 | -0.03835 |
| 9 | stacking | 3 | paired | -0.01525 | -0.02166 |
| 9 | threshold | 3 | paired | -0.06631 | -0.03835 |
| 9 | top_k | 3 | paired | -0.06631 | -0.03835 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06916 | -0.02839 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08828 | -0.03024 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06094 | -0.02777 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01969 | -0.02152 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06561 | -0.03079 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06758 | -0.03550 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0469 | 0.7394 | – | – | – |
| 2 | – | – | 0.0456 | 0.7670 | – | – | – |
| 3 | – | – | 15.9581 | 0.7682 | – | – | – |
| 4 | – | – | 0.0464 | 0.7261 | – | – | – |
| 5 | – | – | 15.3624 | 0.7360 | – | – | – |
| 6 | – | – | 18.3704 | – | backward_elimination 1.3010, best_party 0.6634, cost_aware 0.6386, diversity_selection 1.2622, dynamic_selection 1.2958, equal_weights 1.2662, exhaustive_selection 1.2683, forward_selection 1.2317, learned_weights 1.1839, stacking 1.2005, threshold 0.6114, top_k 1.1704 | – | – |
| 7 | – | – | 18.0420 | – | backward_elimination 0.6116, best_party 0.6030, cost_aware 0.5955, diversity_selection 0.6033, dynamic_selection 1.1760, equal_weights 1.1794, exhaustive_selection 0.6047, forward_selection 0.5824, learned_weights 1.1386, stacking 1.1958, threshold 0.6005, top_k 0.5792 | – | – |
| 8 | – | – | 16.3964 | 0.7712 | – | – | – |
| 9 | – | – | 19.5405 | – | backward_elimination 0.6110, best_party 0.6097, cost_aware 0.5981, diversity_selection 1.2021, dynamic_selection 1.2111, equal_weights 1.1880, exhaustive_selection 0.6012, forward_selection 0.6015, learned_weights 1.1810, stacking 1.1876, threshold 0.6002, top_k 0.6046 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
