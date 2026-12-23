# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.32380 | 0.33430 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.09395 | 0.12735 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.09728 | 0.12922 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.24433 | 0.54293 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.31054 | 0.31982 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35850 | 0.39607 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.09776 | 0.12449 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.34251 | 0.37028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.25882 | 0.53998 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.35350 | 0.38951 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.28318 | 0.28335 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.09449 | 0.12926 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.08716 | 0.12260 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.24595 | 0.54385 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.26133 | 0.25808 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.10638 | +0.11188 |
| 2 | best_party | 8 | paired | +0.10638 | +0.11188 |
| 2 | cost_aware | 8 | paired | +0.10638 | +0.11188 |
| 2 | diversity_selection | 8 | paired | +0.10638 | +0.11188 |
| 2 | dynamic_selection | 8 | paired | +0.11964 | +0.12636 |
| 2 | equal_weights | 8 | paired | -0.11021 | -0.08060 |
| 2 | exhaustive_selection | 8 | paired | +0.10638 | +0.11188 |
| 2 | forward_selection | 8 | paired | +0.10638 | +0.11188 |
| 2 | learned_weights | 8 | paired | -0.10688 | -0.07872 |
| 2 | stacking | 8 | paired | +0.04017 | +0.33499 |
| 2 | threshold | 8 | paired | +0.10638 | +0.11188 |
| 2 | top_k | 8 | paired | +0.10638 | +0.11188 |
| 3 | – | 8 | paired | +0.10638 | +0.11188 |
| 5 | – | 4 | paired | +0.04868 | +0.03998 |
| 6 | – | 1 | paired | +0.10931 | +0.14660 |
| 7 | backward_elimination | 1 | paired | +0.10931 | +0.14660 |
| 7 | best_party | 1 | paired | +0.10931 | +0.14660 |
| 7 | cost_aware | 1 | paired | +0.10931 | +0.14660 |
| 7 | diversity_selection | 1 | paired | +0.10931 | +0.14660 |
| 7 | dynamic_selection | 1 | paired | +0.11430 | +0.15316 |
| 7 | equal_weights | 1 | paired | -0.14644 | -0.11842 |
| 7 | exhaustive_selection | 1 | paired | +0.10931 | +0.14660 |
| 7 | forward_selection | 1 | paired | +0.10931 | +0.14660 |
| 7 | learned_weights | 1 | paired | +0.09831 | +0.12737 |
| 7 | stacking | 1 | paired | +0.01463 | +0.29707 |
| 7 | threshold | 1 | paired | +0.10931 | +0.14660 |
| 7 | top_k | 1 | paired | +0.10931 | +0.14660 |
| 9 | backward_elimination | 4 | paired | +0.04868 | +0.03998 |
| 9 | best_party | 4 | paired | +0.04868 | +0.03998 |
| 9 | cost_aware | 4 | paired | +0.04868 | +0.03998 |
| 9 | diversity_selection | 4 | paired | +0.04868 | +0.03998 |
| 9 | dynamic_selection | 4 | paired | +0.07053 | +0.06525 |
| 9 | equal_weights | 4 | paired | -0.11816 | -0.08884 |
| 9 | exhaustive_selection | 4 | paired | +0.04868 | +0.03998 |
| 9 | forward_selection | 4 | paired | +0.04868 | +0.03998 |
| 9 | learned_weights | 4 | paired | -0.12549 | -0.09550 |
| 9 | stacking | 4 | paired | +0.03330 | +0.32575 |
| 9 | threshold | 4 | paired | +0.04868 | +0.03998 |
| 9 | top_k | 4 | paired | +0.04868 | +0.03998 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12493 | -0.09595 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02937 | +0.31927 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04469 | -0.01562 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.08812 | +0.09949 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.10149 | +0.11492 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.2433 | 1.1057 | – | – | – |
| 2 | – | – | 1.7224 | – | backward_elimination 0.8667, best_party 0.9004, cost_aware 1.0647, diversity_selection 0.9005, dynamic_selection 1.1892, equal_weights 1.2548, exhaustive_selection 0.6202, forward_selection 0.7202, learned_weights 1.1180, stacking 1.0783, threshold 0.8002, top_k 0.6597 | 94781440 | – |
| 3 | – | – | 0.0406 | 0.7305 | – | 16658432 | – |
| 4 | – | – | 4.3063 | 0.9422 | – | – | – |
| 5 | – | – | 0.0482 | 0.7177 | – | 11042816 | – |
| 6 | – | – | 0.0493 | 0.7115 | – | 11878400 | – |
| 7 | – | – | 1.5015 | – | backward_elimination 0.7663, best_party 0.8203, cost_aware 1.1907, diversity_selection 0.9202, dynamic_selection 1.2396, equal_weights 1.2188, exhaustive_selection 0.7904, forward_selection 0.8352, learned_weights 1.1894, stacking 1.2597, threshold 0.8941, top_k 0.7788 | 98643968 | – |
| 8 | – | – | 4.5270 | 1.0738 | – | – | – |
| 9 | – | – | 1.6528 | – | backward_elimination 0.7841, best_party 0.8341, cost_aware 0.8392, diversity_selection 0.7061, dynamic_selection 1.2848, equal_weights 1.2803, exhaustive_selection 0.7814, forward_selection 0.8150, learned_weights 1.1920, stacking 1.3666, threshold 0.9066, top_k 0.8843 | 96645120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
