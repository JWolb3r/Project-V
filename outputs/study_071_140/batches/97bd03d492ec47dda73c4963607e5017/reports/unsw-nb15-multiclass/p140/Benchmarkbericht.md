# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42005 | 0.71639 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40698 | 0.72960 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47648 | 0.77323 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43675 | 0.71979 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.40571 | 0.72574 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47620 | 0.77094 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.42918 | 0.71098 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.41290 | 0.72488 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51799 | 0.76408 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45462 | 0.77248 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52176 | 0.76468 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54078 | 0.77488 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53401 | 0.77206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.00041 | +0.00342 |
| 3 | backward_elimination | 2 | paired | +0.02026 | +0.01398 |
| 3 | best_party | 2 | paired | +0.02026 | +0.01398 |
| 3 | cost_aware | 2 | paired | +0.02026 | +0.01398 |
| 3 | diversity_selection | 2 | paired | +0.02026 | +0.01398 |
| 3 | dynamic_selection | 2 | paired | -0.10047 | -0.04451 |
| 3 | equal_weights | 2 | paired | -0.11354 | -0.03130 |
| 3 | exhaustive_selection | 2 | paired | +0.02026 | +0.01398 |
| 3 | forward_selection | 2 | paired | +0.02026 | +0.01398 |
| 3 | learned_weights | 2 | paired | +0.02026 | +0.01398 |
| 3 | stacking | 2 | paired | -0.04404 | +0.01233 |
| 3 | threshold | 2 | paired | +0.02026 | +0.01398 |
| 3 | top_k | 2 | paired | +0.02026 | +0.01398 |
| 4 | backward_elimination | 9 | paired | +0.01884 | +0.00999 |
| 4 | best_party | 9 | paired | +0.01884 | +0.00999 |
| 4 | cost_aware | 9 | paired | +0.01884 | +0.00999 |
| 4 | diversity_selection | 9 | paired | +0.01884 | +0.00999 |
| 4 | dynamic_selection | 9 | paired | -0.07842 | -0.04227 |
| 4 | equal_weights | 9 | paired | -0.10946 | -0.03632 |
| 4 | exhaustive_selection | 9 | paired | +0.01884 | +0.00999 |
| 4 | forward_selection | 9 | paired | +0.01884 | +0.00999 |
| 4 | learned_weights | 9 | paired | +0.01884 | +0.00999 |
| 4 | stacking | 9 | paired | -0.03897 | +0.00888 |
| 4 | threshold | 9 | paired | +0.01884 | +0.00999 |
| 4 | top_k | 9 | paired | +0.01884 | +0.00999 |
| 6 | backward_elimination | 5 | paired | +0.00041 | +0.00342 |
| 6 | best_party | 5 | paired | +0.00041 | +0.00342 |
| 6 | cost_aware | 5 | paired | +0.00041 | +0.00342 |
| 6 | diversity_selection | 5 | paired | +0.00041 | +0.00342 |
| 6 | dynamic_selection | 5 | paired | -0.09217 | -0.05028 |
| 6 | equal_weights | 5 | paired | -0.10845 | -0.03638 |
| 6 | exhaustive_selection | 5 | paired | +0.00041 | +0.00342 |
| 6 | forward_selection | 5 | paired | +0.00041 | +0.00342 |
| 6 | learned_weights | 5 | paired | -0.00336 | +0.00282 |
| 6 | stacking | 5 | paired | -0.06673 | +0.01122 |
| 6 | threshold | 5 | paired | +0.00041 | +0.00342 |
| 6 | top_k | 5 | paired | +0.00041 | +0.00342 |
| 7 | – | 2 | paired | +0.02026 | +0.01398 |
| 8 | – | 9 | paired | +0.01884 | +0.00999 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01191 | +0.00893 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.09035 | -0.04569 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04991 | +0.01081 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11048 | -0.03467 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01317 | +0.00913 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0134 | 1.3442 | – | – | – |
| 2 | – | – | 13.6222 | 1.3714 | – | – | – |
| 3 | – | – | 15.5652 | – | backward_elimination 1.3176, best_party 1.3125, cost_aware 1.3189, diversity_selection 1.3238, dynamic_selection 3.5545, equal_weights 3.5390, exhaustive_selection 1.2951, forward_selection 1.2976, learned_weights 3.5214, stacking 3.5397, threshold 1.2916, top_k 1.2906 | – | – |
| 4 | – | – | 17.3619 | – | backward_elimination 1.3349, best_party 1.3185, cost_aware 1.3158, diversity_selection 1.2910, dynamic_selection 3.5836, equal_weights 3.5237, exhaustive_selection 1.3065, forward_selection 1.2894, learned_weights 3.5600, stacking 3.5600, threshold 1.2814, top_k 1.0990 | – | – |
| 5 | – | – | 13.2806 | 1.3990 | – | – | – |
| 6 | – | – | 15.0459 | – | backward_elimination 1.0424, best_party 1.0414, cost_aware 1.0487, diversity_selection 1.0548, dynamic_selection 2.8767, equal_weights 2.8751, exhaustive_selection 1.0589, forward_selection 1.0368, learned_weights 2.9219, stacking 4.9658, threshold 1.5088, top_k 1.6554 | – | – |
| 7 | – | – | 0.0131 | 1.3287 | – | – | – |
| 8 | – | – | 0.0138 | 1.3794 | – | – | – |
| 9 | – | – | 17.0911 | 1.6441 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
