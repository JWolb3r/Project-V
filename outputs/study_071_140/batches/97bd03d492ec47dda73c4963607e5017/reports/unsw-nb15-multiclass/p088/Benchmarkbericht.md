# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31934 | 0.68001 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30384 | 0.67559 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33769 | 0.70951 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39681 | 0.76752 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43348 | 0.75568 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 1 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36877 | 0.73450 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.26627 | 0.65222 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40835 | 0.73576 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40835 | 0.73576 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34175 | 0.69790 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.36968 | 0.72526 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40894 | 0.73824 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.43466 | 0.76116 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41083 | 0.74071 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41262 | 0.77162 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31800 | 0.69018 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.33131 | 0.68853 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.37122 | 0.72480 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41180 | 0.73542 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44195 | 0.75922 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.41884 | 0.73559 |
| 7 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.39970 | 0.72782 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00666 | -0.01022 |
| 1 | best_party | 8 | paired | -0.05609 | -0.06471 |
| 1 | cost_aware | 8 | paired | -0.00666 | -0.01022 |
| 1 | diversity_selection | 8 | paired | -0.00666 | -0.01022 |
| 1 | dynamic_selection | 8 | paired | -0.07159 | -0.06913 |
| 1 | equal_weights | 8 | paired | -0.03774 | -0.03521 |
| 1 | exhaustive_selection | 8 | paired | -0.00666 | -0.01022 |
| 1 | forward_selection | 8 | paired | -0.00666 | -0.01022 |
| 1 | learned_weights | 8 | paired | +0.02138 | +0.02280 |
| 1 | stacking | 8 | paired | +0.05805 | +0.01096 |
| 1 | threshold | 8 | paired | -0.00666 | -0.01022 |
| 1 | top_k | 8 | paired | -0.00666 | -0.01022 |
| 2 | – | 9 | paired | -0.11979 | -0.09152 |
| 4 | backward_elimination | 9 | paired | +0.02478 | -0.00303 |
| 4 | best_party | 9 | paired | +0.02230 | -0.00798 |
| 4 | cost_aware | 9 | paired | +0.02230 | -0.00798 |
| 4 | diversity_selection | 9 | paired | +0.02478 | -0.00303 |
| 4 | dynamic_selection | 9 | paired | -0.04430 | -0.04585 |
| 4 | equal_weights | 9 | paired | -0.01637 | -0.01849 |
| 4 | exhaustive_selection | 9 | paired | +0.02478 | -0.00303 |
| 4 | forward_selection | 9 | paired | +0.02478 | -0.00303 |
| 4 | learned_weights | 9 | paired | +0.02288 | -0.00550 |
| 4 | stacking | 9 | paired | +0.04861 | +0.01742 |
| 4 | threshold | 9 | paired | +0.02478 | -0.00303 |
| 4 | top_k | 9 | paired | +0.02478 | -0.00303 |
| 5 | – | 8 | paired | +0.03719 | +0.02690 |
| 6 | – | 3 | paired | -0.07232 | -0.05542 |
| 7 | backward_elimination | 3 | paired | +0.00938 | -0.01778 |
| 7 | best_party | 3 | paired | +0.00938 | -0.01778 |
| 7 | cost_aware | 3 | paired | +0.00938 | -0.01778 |
| 7 | diversity_selection | 3 | paired | +0.00938 | -0.01778 |
| 7 | dynamic_selection | 3 | paired | -0.05901 | -0.05707 |
| 7 | equal_weights | 3 | paired | -0.01910 | -0.02080 |
| 7 | exhaustive_selection | 3 | paired | +0.00938 | -0.01778 |
| 7 | forward_selection | 3 | paired | +0.00938 | -0.01778 |
| 7 | learned_weights | 3 | paired | +0.02147 | -0.01018 |
| 7 | stacking | 3 | paired | +0.05163 | +0.01362 |
| 7 | threshold | 3 | paired | +0.02852 | -0.01001 |
| 7 | top_k | 3 | paired | +0.00938 | -0.01778 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00814 | -0.03016 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00917 | -0.01035 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00917 | -0.01035 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00917 | -0.01035 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.05276 | +0.01400 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00917 | -0.01035 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01555 | -0.00775 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05830 | -0.05735 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02191 | +0.00237 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05164 | -0.04002 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00917 | -0.01035 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00834 | -0.01200 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02441 | -0.02483 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.6583 | – | backward_elimination 1.8952, best_party 1.0300, cost_aware 1.8117, diversity_selection 1.8638, dynamic_selection 4.8148, equal_weights 4.7341, exhaustive_selection 1.9725, forward_selection 1.8595, learned_weights 4.8231, stacking 4.5605, threshold 1.7890, top_k 1.6689 | – | – |
| 2 | – | – | 0.0537 | 0.8664 | – | – | – |
| 3 | – | – | 5.5194 | 1.2053 | – | – | – |
| 4 | – | – | 18.8307 | – | backward_elimination 1.9888, best_party 0.9321, cost_aware 1.0240, diversity_selection 2.0315, dynamic_selection 5.2064, equal_weights 4.8592, exhaustive_selection 2.0669, forward_selection 1.9013, learned_weights 4.6589, stacking 4.4363, threshold 1.9218, top_k 1.9876 | – | – |
| 5 | – | – | 0.0450 | 0.7478 | – | – | – |
| 6 | – | – | 0.0516 | 1.0129 | – | – | – |
| 7 | – | – | 18.5774 | – | backward_elimination 0.9579, best_party 0.9404, cost_aware 0.9747, diversity_selection 0.9954, dynamic_selection 4.8445, equal_weights 4.7169, exhaustive_selection 0.9510, forward_selection 0.9782, learned_weights 4.7711, stacking 4.8695, threshold 1.8879, top_k 0.9890 | – | – |
| 8 | – | – | 5.4773 | 1.2274 | – | – | – |
| 9 | – | – | 6.0549 | 1.3109 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
