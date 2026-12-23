# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79761 | 0.98581 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81219 | 0.98656 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82675 | 0.98725 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81219 | 0.98656 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83175 | 0.98738 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80423 | 0.98587 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80423 | 0.98587 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.79298 | 0.98569 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80564 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81579 | 0.98669 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80376 | 0.98613 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81486 | 0.98638 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.80564 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81579 | 0.98669 |
| 5 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81877 | 0.98675 |
| 6 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83646 | 0.98738 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82401 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82401 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82401 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.81752 | 0.98681 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.82401 | 0.98662 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83226 | 0.98731 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83285 | 0.98744 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.83342 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 9 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.78608 | 0.98487 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01627 | -0.00131 |
| 1 | best_party | 2 | paired | -0.01627 | -0.00131 |
| 1 | cost_aware | 2 | paired | -0.01627 | -0.00131 |
| 1 | diversity_selection | 2 | paired | -0.01627 | -0.00131 |
| 1 | dynamic_selection | 2 | paired | -0.05041 | -0.00288 |
| 1 | equal_weights | 2 | paired | -0.03584 | -0.00213 |
| 1 | exhaustive_selection | 2 | paired | -0.01627 | -0.00131 |
| 1 | forward_selection | 2 | paired | -0.01627 | -0.00131 |
| 1 | learned_weights | 2 | paired | -0.02127 | -0.00144 |
| 1 | stacking | 2 | paired | -0.01461 | -0.00119 |
| 1 | threshold | 2 | paired | -0.03584 | -0.00213 |
| 1 | top_k | 2 | paired | -0.01627 | -0.00131 |
| 4 | backward_elimination | 8 | paired | -0.02500 | -0.00150 |
| 4 | best_party | 8 | paired | -0.03657 | -0.00231 |
| 4 | cost_aware | 8 | paired | -0.03657 | -0.00231 |
| 4 | diversity_selection | 8 | paired | -0.02500 | -0.00150 |
| 4 | dynamic_selection | 8 | paired | -0.04781 | -0.00250 |
| 4 | equal_weights | 8 | paired | -0.03515 | -0.00200 |
| 4 | exhaustive_selection | 8 | paired | -0.02500 | -0.00150 |
| 4 | forward_selection | 8 | paired | -0.02500 | -0.00150 |
| 4 | learned_weights | 8 | paired | -0.03703 | -0.00206 |
| 4 | stacking | 8 | paired | -0.02593 | -0.00181 |
| 4 | threshold | 8 | paired | -0.03515 | -0.00200 |
| 4 | top_k | 8 | paired | -0.02500 | -0.00150 |
| 5 | – | 8 | paired | -0.02202 | -0.00144 |
| 6 | – | 3 | paired | -0.00911 | -0.00100 |
| 7 | backward_elimination | 3 | paired | -0.01216 | -0.00087 |
| 7 | best_party | 3 | paired | -0.02156 | -0.00175 |
| 7 | cost_aware | 3 | paired | -0.02156 | -0.00175 |
| 7 | diversity_selection | 3 | paired | -0.02156 | -0.00175 |
| 7 | dynamic_selection | 3 | paired | -0.02805 | -0.00156 |
| 7 | equal_weights | 3 | paired | -0.01216 | -0.00087 |
| 7 | exhaustive_selection | 3 | paired | -0.01216 | -0.00087 |
| 7 | forward_selection | 3 | paired | -0.02156 | -0.00175 |
| 7 | learned_weights | 3 | paired | -0.01331 | -0.00106 |
| 7 | stacking | 3 | paired | -0.01272 | -0.00094 |
| 7 | threshold | 3 | paired | -0.01216 | -0.00087 |
| 7 | top_k | 3 | paired | -0.01216 | -0.00087 |
| 9 | – | 2 | paired | -0.06194 | -0.00381 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02094 | -0.00152 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02094 | -0.00152 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02480 | -0.00179 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01781 | -0.00123 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02480 | -0.00179 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03102 | -0.00208 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02772 | -0.00167 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04209 | -0.00231 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02772 | -0.00167 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02387 | -0.00152 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01775 | -0.00131 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01781 | -0.00123 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01781 | -0.00123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6521 | – | backward_elimination 0.0252, best_party 0.0246, cost_aware 0.0235, diversity_selection 0.0229, dynamic_selection 0.0920, equal_weights 0.0819, exhaustive_selection 0.0239, forward_selection 0.0247, learned_weights 0.0692, stacking 0.0964, threshold 0.0820, top_k 0.0283 | – | – |
| 2 | – | – | 53.3015 | 0.0777 | – | – | – |
| 3 | – | – | 41.9781 | 0.0722 | – | – | – |
| 4 | – | – | 6.4364 | – | backward_elimination 0.0552, best_party 0.0251, cost_aware 0.0252, diversity_selection 0.0468, dynamic_selection 0.0903, equal_weights 0.0791, exhaustive_selection 0.0472, forward_selection 0.0462, learned_weights 0.0994, stacking 0.0740, threshold 0.0726, top_k 0.0472 | – | – |
| 5 | – | – | 0.0080 | 0.0334 | – | – | – |
| 6 | – | – | 0.0091 | 0.0362 | – | – | – |
| 7 | – | – | 12.3380 | – | backward_elimination 0.0869, best_party 0.0239, cost_aware 0.0247, diversity_selection 0.0241, dynamic_selection 0.0719, equal_weights 0.0654, exhaustive_selection 0.0646, forward_selection 0.0227, learned_weights 0.0663, stacking 0.0708, threshold 0.0692, top_k 0.0889 | – | – |
| 8 | – | – | 40.3284 | 0.0682 | – | – | – |
| 9 | – | – | 0.0083 | 0.0334 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
