# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 2 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53544 | 0.70305 |
| 2 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53544 | 0.70305 |
| 2 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 2 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59209 | 0.73206 |
| 2 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 2 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 2 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 2 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53544 | 0.70305 |
| 2 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69904 | 0.77262 |
| 2 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53544 | 0.70305 |
| 2 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54851 | 0.71808 |
| 3 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.53544 | 0.70305 |
| 5 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54664 | 0.71073 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 7 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58881 | 0.72802 |
| 7 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69051 | 0.76252 |
| 7 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54431 | 0.71340 |
| 8 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58268 | 0.72746 |
| 8 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54401 | 0.71574 |
| 8 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68785 | 0.76261 |
| 8 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 8 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55707 | 0.70911 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.02666 | -0.01244 |
| 2 | best_party | 1 | paired | -0.03973 | -0.02747 |
| 2 | cost_aware | 1 | paired | -0.03973 | -0.02747 |
| 2 | diversity_selection | 1 | paired | -0.02666 | -0.01244 |
| 2 | dynamic_selection | 1 | paired | +0.01692 | +0.00154 |
| 2 | equal_weights | 1 | paired | -0.02666 | -0.01244 |
| 2 | exhaustive_selection | 1 | paired | -0.02666 | -0.01244 |
| 2 | forward_selection | 1 | paired | -0.02666 | -0.01244 |
| 2 | learned_weights | 1 | paired | -0.03973 | -0.02747 |
| 2 | stacking | 1 | paired | +0.12387 | +0.04210 |
| 2 | threshold | 1 | paired | -0.03973 | -0.02747 |
| 2 | top_k | 1 | paired | -0.02666 | -0.01244 |
| 3 | – | 6 | paired | -0.02548 | -0.02432 |
| 4 | – | 1 | paired | -0.03973 | -0.02747 |
| 5 | – | 9 | paired | -0.03411 | -0.02020 |
| 7 | backward_elimination | 9 | paired | -0.03643 | -0.01753 |
| 7 | best_party | 9 | paired | -0.03411 | -0.02020 |
| 7 | cost_aware | 9 | paired | -0.03411 | -0.02020 |
| 7 | diversity_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | dynamic_selection | 9 | paired | +0.00807 | -0.00291 |
| 7 | equal_weights | 9 | paired | -0.03643 | -0.01753 |
| 7 | exhaustive_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | forward_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | learned_weights | 9 | paired | -0.03411 | -0.02020 |
| 7 | stacking | 9 | paired | +0.10977 | +0.03159 |
| 7 | threshold | 9 | paired | -0.03411 | -0.02020 |
| 7 | top_k | 9 | paired | -0.03643 | -0.01753 |
| 8 | backward_elimination | 6 | paired | -0.02548 | -0.02432 |
| 8 | best_party | 6 | paired | -0.02548 | -0.02432 |
| 8 | cost_aware | 6 | paired | -0.02548 | -0.02432 |
| 8 | diversity_selection | 6 | paired | -0.02548 | -0.02432 |
| 8 | dynamic_selection | 6 | paired | +0.00012 | -0.00598 |
| 8 | equal_weights | 6 | paired | -0.03855 | -0.01770 |
| 8 | exhaustive_selection | 6 | paired | -0.02548 | -0.02432 |
| 8 | forward_selection | 6 | paired | -0.02548 | -0.02432 |
| 8 | learned_weights | 6 | paired | -0.02548 | -0.02432 |
| 8 | stacking | 6 | paired | +0.10529 | +0.02917 |
| 8 | threshold | 6 | paired | -0.02548 | -0.02432 |
| 8 | top_k | 6 | paired | -0.02548 | -0.02432 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.11298 | +0.03429 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00837 | -0.00245 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03388 | -0.01589 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.8786 | 0.3126 | – | – | – |
| 2 | – | – | 7.0879 | – | backward_elimination 0.3174, best_party 0.1642, cost_aware 0.1985, diversity_selection 0.3672, dynamic_selection 0.3476, equal_weights 0.3226, exhaustive_selection 0.2915, forward_selection 0.3466, learned_weights 0.2624, stacking 0.2623, threshold 0.1468, top_k 0.2493 | 11452416 | – |
| 3 | – | – | 0.1952 | 0.2118 | – | 2990080 | – |
| 4 | – | – | 0.1777 | 0.2218 | – | 1093632 | – |
| 5 | – | – | 0.2327 | 0.2320 | – | 4210688 | – |
| 6 | – | – | 4.8633 | 0.2999 | – | – | – |
| 7 | – | – | 7.1328 | – | backward_elimination 0.2468, best_party 0.1671, cost_aware 0.1600, diversity_selection 0.2428, dynamic_selection 0.2482, equal_weights 0.2353, exhaustive_selection 0.2401, forward_selection 0.2993, learned_weights 0.2269, stacking 0.2295, threshold 0.1345, top_k 0.2239 | 13295616 | – |
| 8 | – | – | 7.1655 | – | backward_elimination 0.1323, best_party 0.1222, cost_aware 0.1416, diversity_selection 0.1342, dynamic_selection 0.2583, equal_weights 0.2239, exhaustive_selection 0.1162, forward_selection 0.1228, learned_weights 0.2307, stacking 0.2173, threshold 0.1091, top_k 0.1053 | 11247616 | – |
| 9 | – | – | 5.2795 | 0.2860 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
