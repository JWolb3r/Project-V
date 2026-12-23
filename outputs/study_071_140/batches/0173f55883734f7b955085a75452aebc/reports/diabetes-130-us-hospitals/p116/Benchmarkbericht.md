# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25022 | 0.54536 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25012 | 0.54536 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31938 | 0.56489 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.39068 | 0.58299 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33990 | 0.56557 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29615 | 0.54622 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24756 | 0.54775 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25576 | 0.55071 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29252 | 0.55994 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38175 | 0.58082 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28031 | 0.55555 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32765 | 0.55525 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27018 | 0.55008 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24878 | 0.54737 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25518 | 0.54968 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29760 | 0.56091 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38578 | 0.58180 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29763 | 0.55909 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32314 | 0.56446 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27925 | 0.54771 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.02662 | -0.01463 |
| 1 | best_party | 6 | paired | -0.02662 | -0.01463 |
| 1 | cost_aware | 6 | paired | -0.02662 | -0.01463 |
| 1 | diversity_selection | 6 | paired | -0.02662 | -0.01463 |
| 1 | dynamic_selection | 6 | paired | -0.11630 | -0.03484 |
| 1 | equal_weights | 6 | paired | -0.11640 | -0.03484 |
| 1 | exhaustive_selection | 6 | paired | -0.02662 | -0.01463 |
| 1 | forward_selection | 6 | paired | -0.02662 | -0.01463 |
| 1 | learned_weights | 6 | paired | -0.04714 | -0.01532 |
| 1 | stacking | 6 | paired | +0.02415 | +0.00279 |
| 1 | threshold | 6 | paired | -0.02662 | -0.01463 |
| 1 | top_k | 6 | paired | -0.02662 | -0.01463 |
| 2 | – | 5 | paired | -0.07091 | -0.03134 |
| 3 | backward_elimination | 5 | paired | -0.03941 | -0.02231 |
| 3 | best_party | 5 | paired | -0.03941 | -0.02231 |
| 3 | cost_aware | 5 | paired | -0.03941 | -0.02231 |
| 3 | diversity_selection | 5 | paired | -0.03941 | -0.02231 |
| 3 | dynamic_selection | 5 | paired | -0.11950 | -0.02981 |
| 3 | equal_weights | 5 | paired | -0.11130 | -0.02685 |
| 3 | exhaustive_selection | 5 | paired | -0.03941 | -0.02231 |
| 3 | forward_selection | 5 | paired | -0.03941 | -0.02231 |
| 3 | learned_weights | 5 | paired | -0.07454 | -0.01762 |
| 3 | stacking | 5 | paired | +0.01469 | +0.00326 |
| 3 | threshold | 5 | paired | -0.08675 | -0.02201 |
| 3 | top_k | 5 | paired | -0.03941 | -0.02231 |
| 4 | – | 9 | paired | -0.09273 | -0.03133 |
| 7 | backward_elimination | 9 | paired | -0.03976 | -0.01695 |
| 7 | best_party | 9 | paired | -0.03976 | -0.01695 |
| 7 | cost_aware | 9 | paired | -0.03976 | -0.01695 |
| 7 | diversity_selection | 9 | paired | -0.03976 | -0.01695 |
| 7 | dynamic_selection | 9 | paired | -0.11413 | -0.03404 |
| 7 | equal_weights | 9 | paired | -0.10773 | -0.03173 |
| 7 | exhaustive_selection | 9 | paired | -0.03976 | -0.01695 |
| 7 | forward_selection | 9 | paired | -0.03976 | -0.01695 |
| 7 | learned_weights | 9 | paired | -0.06531 | -0.02049 |
| 7 | stacking | 9 | paired | +0.02287 | +0.00039 |
| 7 | threshold | 9 | paired | -0.06528 | -0.02232 |
| 7 | top_k | 9 | paired | -0.03976 | -0.01695 |
| 8 | – | 6 | paired | -0.08728 | -0.03249 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11664 | -0.03290 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11181 | -0.03114 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08364 | -0.03172 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05955 | -0.01965 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02057 | +0.00215 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06233 | -0.01781 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03526 | -0.01796 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.1898 | – | backward_elimination 0.0748, best_party 0.0649, cost_aware 0.0644, diversity_selection 0.0671, dynamic_selection 0.2999, equal_weights 0.3081, exhaustive_selection 0.0671, forward_selection 0.0726, learned_weights 0.3204, stacking 0.3175, threshold 0.0729, top_k 0.0728 | – | – |
| 2 | – | – | 0.0100 | 0.0875 | – | – | – |
| 3 | – | – | 7.8199 | – | backward_elimination 0.0727, best_party 0.0669, cost_aware 0.0638, diversity_selection 0.0717, dynamic_selection 0.3240, equal_weights 0.3035, exhaustive_selection 0.0716, forward_selection 0.0710, learned_weights 0.3235, stacking 0.3462, threshold 0.2098, top_k 0.0707 | – | – |
| 4 | – | – | 0.0109 | 0.0933 | – | – | – |
| 5 | – | – | 27.3621 | 0.3627 | – | – | – |
| 6 | – | – | 27.1156 | 0.2812 | – | – | – |
| 7 | – | – | 7.9486 | – | backward_elimination 0.0608, best_party 0.0570, cost_aware 0.0563, diversity_selection 0.0619, dynamic_selection 0.3063, equal_weights 0.2880, exhaustive_selection 0.0571, forward_selection 0.0576, learned_weights 0.2926, stacking 0.2864, threshold 0.1176, top_k 0.0554 | – | – |
| 8 | – | – | 0.0115 | 0.0933 | – | – | – |
| 9 | – | – | 25.1425 | 0.3200 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
