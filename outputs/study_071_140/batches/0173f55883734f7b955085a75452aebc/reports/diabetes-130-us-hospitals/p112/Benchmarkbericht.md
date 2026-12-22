# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25315 | 0.54919 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24782 | 0.54702 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30910 | 0.56668 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38763 | 0.58195 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33590 | 0.57042 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24473 | 0.54637 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25131 | 0.54923 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30999 | 0.56651 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37868 | 0.58092 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28584 | 0.55817 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.25376 | 0.54698 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24323 | 0.54296 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35304 | 0.57487 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.39405 | 0.58456 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35607 | 0.57580 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.26876 | 0.54510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32866 | 0.56735 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28138 | 0.54756 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.02701 | -0.01099 |
| 1 | best_party | 7 | paired | -0.02701 | -0.01099 |
| 1 | cost_aware | 7 | paired | -0.02701 | -0.01099 |
| 1 | diversity_selection | 7 | paired | -0.02701 | -0.01099 |
| 1 | dynamic_selection | 7 | paired | -0.10975 | -0.03222 |
| 1 | equal_weights | 7 | paired | -0.11509 | -0.03439 |
| 1 | exhaustive_selection | 7 | paired | -0.02701 | -0.01099 |
| 1 | forward_selection | 7 | paired | -0.02701 | -0.01099 |
| 1 | learned_weights | 7 | paired | -0.05381 | -0.01473 |
| 1 | stacking | 7 | paired | +0.02473 | +0.00054 |
| 1 | threshold | 7 | paired | -0.02701 | -0.01099 |
| 1 | top_k | 7 | paired | -0.02701 | -0.01099 |
| 3 | backward_elimination | 2 | paired | -0.03840 | -0.01022 |
| 3 | best_party | 2 | paired | -0.03840 | -0.01022 |
| 3 | cost_aware | 2 | paired | -0.03840 | -0.01022 |
| 3 | diversity_selection | 2 | paired | -0.03840 | -0.01022 |
| 3 | dynamic_selection | 2 | paired | -0.12233 | -0.03119 |
| 3 | equal_weights | 2 | paired | -0.11575 | -0.02833 |
| 3 | exhaustive_selection | 2 | paired | -0.03840 | -0.01022 |
| 3 | forward_selection | 2 | paired | -0.03840 | -0.01022 |
| 3 | learned_weights | 2 | paired | -0.05708 | -0.01106 |
| 3 | stacking | 2 | paired | +0.01162 | +0.00336 |
| 3 | threshold | 2 | paired | -0.08122 | -0.01940 |
| 3 | top_k | 2 | paired | -0.03840 | -0.01022 |
| 5 | backward_elimination | 4 | paired | -0.01046 | -0.00440 |
| 5 | best_party | 4 | paired | -0.01046 | -0.00440 |
| 5 | cost_aware | 4 | paired | -0.01046 | -0.00440 |
| 5 | diversity_selection | 4 | paired | -0.01046 | -0.00440 |
| 5 | dynamic_selection | 4 | paired | -0.11277 | -0.03323 |
| 5 | equal_weights | 4 | paired | -0.12329 | -0.03724 |
| 5 | exhaustive_selection | 4 | paired | -0.01046 | -0.00440 |
| 5 | forward_selection | 4 | paired | -0.01046 | -0.00440 |
| 5 | learned_weights | 4 | paired | -0.01348 | -0.00533 |
| 5 | stacking | 4 | paired | +0.02753 | +0.00436 |
| 5 | threshold | 4 | paired | -0.01046 | -0.00440 |
| 5 | top_k | 4 | paired | -0.01046 | -0.00440 |
| 6 | – | 7 | paired | -0.09414 | -0.03631 |
| 8 | – | 2 | paired | -0.03840 | -0.01022 |
| 9 | – | 4 | paired | -0.08514 | -0.03264 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04146 | -0.01037 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11804 | -0.03332 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02129 | +0.00275 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11495 | -0.03221 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07256 | -0.02639 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02529 | -0.00854 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03956 | -0.01160 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.3822 | – | backward_elimination 0.1005, best_party 0.0781, cost_aware 0.0680, diversity_selection 0.0743, dynamic_selection 0.3741, equal_weights 0.3543, exhaustive_selection 0.0657, forward_selection 0.0690, learned_weights 0.3221, stacking 0.3073, threshold 0.0623, top_k 0.0607 | – | – |
| 2 | – | – | 19.0469 | 0.3069 | – | – | – |
| 3 | – | – | 6.1196 | – | backward_elimination 0.0681, best_party 0.0679, cost_aware 0.0774, diversity_selection 0.0640, dynamic_selection 0.3079, equal_weights 0.2932, exhaustive_selection 0.0661, forward_selection 0.0683, learned_weights 0.2980, stacking 0.3139, threshold 0.2324, top_k 0.0806 | – | – |
| 4 | – | – | 17.8858 | 0.2602 | – | – | – |
| 5 | – | – | 6.2751 | – | backward_elimination 0.0801, best_party 0.0732, cost_aware 0.0733, diversity_selection 0.0709, dynamic_selection 0.3100, equal_weights 0.2972, exhaustive_selection 0.0716, forward_selection 0.0724, learned_weights 0.3339, stacking 0.3452, threshold 0.0810, top_k 0.0822 | – | – |
| 6 | – | – | 0.0105 | 0.0925 | – | – | – |
| 7 | – | – | 19.4652 | 0.3175 | – | – | – |
| 8 | – | – | 0.0102 | 0.0908 | – | – | – |
| 9 | – | – | 0.0110 | 0.0902 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
