# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 2 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 3 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.78608 | 0.98487 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80423 | 0.98587 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80423 | 0.98587 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79298 | 0.98569 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80564 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80376 | 0.98613 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81486 | 0.98638 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.80564 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81579 | 0.98669 |
| 5 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81877 | 0.98675 |
| 7 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83646 | 0.98738 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82401 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82401 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82401 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81752 | 0.98681 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82401 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83226 | 0.98731 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83285 | 0.98744 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.79761 | 0.98581 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81219 | 0.98656 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82675 | 0.98725 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83342 | 0.98750 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81219 | 0.98656 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83175 | 0.98738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 1 | paired | -0.06194 | -0.00381 |
| 4 | backward_elimination | 5 | paired | -0.02500 | -0.00150 |
| 4 | best_party | 5 | paired | -0.03657 | -0.00231 |
| 4 | cost_aware | 5 | paired | -0.03657 | -0.00231 |
| 4 | diversity_selection | 5 | paired | -0.02500 | -0.00150 |
| 4 | dynamic_selection | 5 | paired | -0.04781 | -0.00250 |
| 4 | equal_weights | 5 | paired | -0.03515 | -0.00200 |
| 4 | exhaustive_selection | 5 | paired | -0.02500 | -0.00150 |
| 4 | forward_selection | 5 | paired | -0.02500 | -0.00150 |
| 4 | learned_weights | 5 | paired | -0.03703 | -0.00206 |
| 4 | stacking | 5 | paired | -0.02593 | -0.00181 |
| 4 | threshold | 5 | paired | -0.03515 | -0.00200 |
| 4 | top_k | 5 | paired | -0.02500 | -0.00150 |
| 6 | – | 5 | paired | -0.02202 | -0.00144 |
| 7 | – | 2 | paired | -0.00911 | -0.00100 |
| 8 | backward_elimination | 2 | paired | -0.01216 | -0.00087 |
| 8 | best_party | 2 | paired | -0.02156 | -0.00175 |
| 8 | cost_aware | 2 | paired | -0.02156 | -0.00175 |
| 8 | diversity_selection | 2 | paired | -0.02156 | -0.00175 |
| 8 | dynamic_selection | 2 | paired | -0.02805 | -0.00156 |
| 8 | equal_weights | 2 | paired | -0.01216 | -0.00087 |
| 8 | exhaustive_selection | 2 | paired | -0.01216 | -0.00087 |
| 8 | forward_selection | 2 | paired | -0.02156 | -0.00175 |
| 8 | learned_weights | 2 | paired | -0.01331 | -0.00106 |
| 8 | stacking | 2 | paired | -0.01272 | -0.00094 |
| 8 | threshold | 2 | paired | -0.01216 | -0.00087 |
| 8 | top_k | 2 | paired | -0.01216 | -0.00087 |
| 9 | backward_elimination | 1 | paired | -0.01627 | -0.00131 |
| 9 | best_party | 1 | paired | -0.01627 | -0.00131 |
| 9 | cost_aware | 1 | paired | -0.01627 | -0.00131 |
| 9 | diversity_selection | 1 | paired | -0.01627 | -0.00131 |
| 9 | dynamic_selection | 1 | paired | -0.05041 | -0.00288 |
| 9 | equal_weights | 1 | paired | -0.03584 | -0.00213 |
| 9 | exhaustive_selection | 1 | paired | -0.01627 | -0.00131 |
| 9 | forward_selection | 1 | paired | -0.01627 | -0.00131 |
| 9 | learned_weights | 1 | paired | -0.02127 | -0.00144 |
| 9 | stacking | 1 | paired | -0.01461 | -0.00119 |
| 9 | threshold | 1 | paired | -0.03584 | -0.00213 |
| 9 | top_k | 1 | paired | -0.01627 | -0.00131 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02094 | -0.00152 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02094 | -0.00152 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01781 | -0.00123 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01775 | -0.00131 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02772 | -0.00167 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.03102 | -0.00208 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02480 | -0.00179 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02480 | -0.00179 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02772 | -0.00167 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01781 | -0.00123 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01781 | -0.00123 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02387 | -0.00152 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.04209 | -0.00231 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 53.1902 | 0.0763 | – | – | – |
| 2 | – | – | 41.9549 | 0.0703 | – | – | – |
| 3 | – | – | 0.0104 | 0.0363 | – | – | – |
| 4 | – | – | 6.5150 | – | backward_elimination 0.0479, best_party 0.0244, cost_aware 0.0274, diversity_selection 0.0509, dynamic_selection 0.0744, equal_weights 0.0685, exhaustive_selection 0.0539, forward_selection 0.0554, learned_weights 0.0768, stacking 0.0824, threshold 0.0815, top_k 0.0549 | – | – |
| 5 | – | – | 40.3028 | 0.0687 | – | – | – |
| 6 | – | – | 0.0082 | 0.0335 | – | – | – |
| 7 | – | – | 0.0093 | 0.0517 | – | – | – |
| 8 | – | – | 12.3118 | – | backward_elimination 0.0792, best_party 0.0253, cost_aware 0.0245, diversity_selection 0.0252, dynamic_selection 0.0880, equal_weights 0.0706, exhaustive_selection 0.0775, forward_selection 0.0244, learned_weights 0.0858, stacking 0.0695, threshold 0.0700, top_k 0.0696 | – | – |
| 9 | – | – | 2.7221 | – | backward_elimination 0.0251, best_party 0.0245, cost_aware 0.0236, diversity_selection 0.0226, dynamic_selection 0.0670, equal_weights 0.0661, exhaustive_selection 0.0234, forward_selection 0.0248, learned_weights 0.0695, stacking 0.0720, threshold 0.0689, top_k 0.0237 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
