# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 3 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58722 | 0.75625 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30688 | 0.67392 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71412 | 0.78441 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64169 | 0.75810 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.61775 | 0.77512 |
| 6 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30174 | 0.68391 |
| 6 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73850 | 0.79778 |
| 6 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 6 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69233 | 0.78557 |
| 9 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60486 | 0.76355 |
| 9 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.30362 | 0.67145 |
| 9 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72132 | 0.78600 |
| 9 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |
| 9 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65957 | 0.75911 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10616 | -0.05463 |
| 3 | – | 5 | paired | -0.09300 | -0.04931 |
| 4 | backward_elimination | 1 | paired | -0.10616 | -0.05463 |
| 4 | best_party | 1 | paired | -0.10616 | -0.05463 |
| 4 | cost_aware | 1 | paired | -0.10616 | -0.05463 |
| 4 | diversity_selection | 1 | paired | -0.10616 | -0.05463 |
| 4 | dynamic_selection | 1 | paired | -0.16064 | -0.05648 |
| 4 | equal_weights | 1 | paired | -0.44097 | -0.13881 |
| 4 | exhaustive_selection | 1 | paired | -0.10616 | -0.05463 |
| 4 | forward_selection | 1 | paired | -0.10616 | -0.05463 |
| 4 | learned_weights | 1 | paired | -0.10616 | -0.05463 |
| 4 | stacking | 1 | paired | -0.03373 | -0.02832 |
| 4 | threshold | 1 | paired | -0.10616 | -0.05463 |
| 4 | top_k | 1 | paired | -0.10616 | -0.05463 |
| 6 | backward_elimination | 7 | paired | -0.05851 | -0.02551 |
| 6 | best_party | 7 | paired | -0.05851 | -0.02551 |
| 6 | cost_aware | 7 | paired | -0.05851 | -0.02551 |
| 6 | diversity_selection | 7 | paired | -0.05851 | -0.02551 |
| 6 | dynamic_selection | 7 | paired | -0.13309 | -0.03596 |
| 6 | equal_weights | 7 | paired | -0.44909 | -0.12717 |
| 6 | exhaustive_selection | 7 | paired | -0.05851 | -0.02551 |
| 6 | forward_selection | 7 | paired | -0.05851 | -0.02551 |
| 6 | learned_weights | 7 | paired | -0.05851 | -0.02551 |
| 6 | stacking | 7 | paired | -0.01233 | -0.01330 |
| 6 | threshold | 7 | paired | -0.05851 | -0.02551 |
| 6 | top_k | 7 | paired | -0.05851 | -0.02551 |
| 8 | – | 7 | paired | -0.05851 | -0.02551 |
| 9 | backward_elimination | 5 | paired | -0.09300 | -0.04931 |
| 9 | best_party | 5 | paired | -0.09300 | -0.04931 |
| 9 | cost_aware | 5 | paired | -0.09300 | -0.04931 |
| 9 | diversity_selection | 5 | paired | -0.09300 | -0.04931 |
| 9 | dynamic_selection | 5 | paired | -0.14771 | -0.04487 |
| 9 | equal_weights | 5 | paired | -0.44895 | -0.13698 |
| 9 | exhaustive_selection | 5 | paired | -0.09300 | -0.04931 |
| 9 | forward_selection | 5 | paired | -0.09300 | -0.04931 |
| 9 | learned_weights | 5 | paired | -0.09300 | -0.04931 |
| 9 | stacking | 5 | paired | -0.03125 | -0.02243 |
| 9 | threshold | 5 | paired | -0.09300 | -0.04931 |
| 9 | top_k | 5 | paired | -0.09300 | -0.04931 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14715 | -0.04577 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.44634 | -0.13432 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02577 | -0.02135 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.5483 | 2.3539 | – | – | – |
| 2 | – | – | 0.1964 | 1.7747 | – | 16195584 | – |
| 3 | – | – | 0.1848 | 1.9925 | – | 15732736 | – |
| 4 | – | – | 120.2622 | – | backward_elimination 1.5561, best_party 1.6223, cost_aware 1.6167, diversity_selection 1.5277, dynamic_selection 7.1298, equal_weights 6.5331, exhaustive_selection 1.2009, forward_selection 1.3201, learned_weights 6.1307, stacking 6.9436, threshold 1.3387, top_k 1.3374 | 19066880 | – |
| 5 | – | – | 43.7092 | 2.1637 | – | – | – |
| 6 | – | – | 106.6551 | – | backward_elimination 1.3707, best_party 1.5567, cost_aware 1.5393, diversity_selection 1.4965, dynamic_selection 7.4268, equal_weights 6.9487, exhaustive_selection 1.6704, forward_selection 1.5091, learned_weights 6.6758, stacking 6.4278, threshold 1.3649, top_k 1.5802 | 19750912 | – |
| 7 | – | – | 41.1252 | 1.6408 | – | – | – |
| 8 | – | – | 0.2685 | 1.8901 | – | 14442496 | – |
| 9 | – | – | 124.8787 | – | backward_elimination 1.4596, best_party 1.2422, cost_aware 1.2793, diversity_selection 1.4339, dynamic_selection 6.6078, equal_weights 7.1199, exhaustive_selection 1.3887, forward_selection 1.3587, learned_weights 6.1841, stacking 7.8344, threshold 1.5208, top_k 1.5320 | 17715200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
