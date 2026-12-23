# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81748 | 0.98687 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.81748 | 0.98687 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82152 | 0.98719 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83784 | 0.98781 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83722 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83737 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 3 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82389 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.84083 | 0.98775 |
| 5 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 6 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79801 | 0.98594 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82387 | 0.98725 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82330 | 0.98719 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83402 | 0.98762 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82387 | 0.98725 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82334 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80463 | 0.98638 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82732 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83180 | 0.98750 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82618 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.82732 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.83926 | 0.98769 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.00342 | -0.00031 |
| 1 | best_party | 8 | paired | -0.02331 | -0.00131 |
| 1 | cost_aware | 8 | paired | -0.02331 | -0.00131 |
| 1 | diversity_selection | 8 | paired | -0.00342 | -0.00031 |
| 1 | dynamic_selection | 8 | paired | -0.01927 | -0.00100 |
| 1 | equal_weights | 8 | paired | -0.00342 | -0.00031 |
| 1 | exhaustive_selection | 8 | paired | -0.00342 | -0.00031 |
| 1 | forward_selection | 8 | paired | -0.00342 | -0.00031 |
| 1 | learned_weights | 8 | paired | -0.00295 | -0.00038 |
| 1 | stacking | 8 | paired | -0.00357 | -0.00050 |
| 1 | threshold | 8 | paired | -0.00342 | -0.00031 |
| 1 | top_k | 8 | paired | -0.00342 | -0.00031 |
| 2 | – | 6 | paired | -0.00631 | -0.00069 |
| 3 | – | 5 | paired | -0.02414 | -0.00150 |
| 4 | – | 8 | paired | +0.00003 | -0.00044 |
| 7 | backward_elimination | 5 | paired | -0.02469 | -0.00163 |
| 7 | best_party | 5 | paired | -0.02469 | -0.00163 |
| 7 | cost_aware | 5 | paired | -0.02469 | -0.00163 |
| 7 | diversity_selection | 5 | paired | -0.02469 | -0.00163 |
| 7 | dynamic_selection | 5 | paired | -0.05002 | -0.00275 |
| 7 | equal_weights | 5 | paired | -0.02415 | -0.00144 |
| 7 | exhaustive_selection | 5 | paired | -0.02469 | -0.00163 |
| 7 | forward_selection | 5 | paired | -0.02469 | -0.00163 |
| 7 | learned_weights | 5 | paired | -0.02472 | -0.00150 |
| 7 | stacking | 5 | paired | -0.01401 | -0.00106 |
| 7 | threshold | 5 | paired | -0.02415 | -0.00144 |
| 7 | top_k | 5 | paired | -0.02469 | -0.00163 |
| 9 | backward_elimination | 6 | paired | -0.00631 | -0.00069 |
| 9 | best_party | 6 | paired | -0.00631 | -0.00069 |
| 9 | cost_aware | 6 | paired | -0.00631 | -0.00069 |
| 9 | diversity_selection | 6 | paired | -0.00631 | -0.00069 |
| 9 | dynamic_selection | 6 | paired | -0.04094 | -0.00200 |
| 9 | equal_weights | 6 | paired | -0.01825 | -0.00100 |
| 9 | exhaustive_selection | 6 | paired | -0.00631 | -0.00069 |
| 9 | forward_selection | 6 | paired | -0.00631 | -0.00069 |
| 9 | learned_weights | 6 | paired | -0.01377 | -0.00087 |
| 9 | stacking | 6 | paired | -0.01939 | -0.00100 |
| 9 | threshold | 6 | paired | -0.01825 | -0.00100 |
| 9 | top_k | 6 | paired | -0.00631 | -0.00069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01014 | -0.00087 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01232 | -0.00085 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01810 | -0.00121 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01382 | -0.00092 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03674 | -0.00192 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01810 | -0.00121 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01527 | -0.00092 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01527 | -0.00092 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3919 | – | backward_elimination 0.0588, best_party 0.0281, cost_aware 0.0431, diversity_selection 0.0553, dynamic_selection 0.0584, equal_weights 0.0567, exhaustive_selection 0.0560, forward_selection 0.0556, learned_weights 0.0554, stacking 0.0552, threshold 0.0556, top_k 0.0560 | – | – |
| 2 | – | – | 0.0097 | 0.0395 | – | – | – |
| 3 | – | – | 0.0093 | 0.0534 | – | – | – |
| 4 | – | – | 0.0106 | 0.0454 | – | – | – |
| 5 | – | – | 37.9086 | 0.0606 | – | – | – |
| 6 | – | – | 40.9606 | 0.0794 | – | – | – |
| 7 | – | – | 8.7428 | – | backward_elimination 0.0287, best_party 0.0278, cost_aware 0.0294, diversity_selection 0.0290, dynamic_selection 0.0563, equal_weights 0.0534, exhaustive_selection 0.0280, forward_selection 0.0278, learned_weights 0.0681, stacking 0.0537, threshold 0.0555, top_k 0.0278 | – | – |
| 8 | – | – | 38.7161 | 0.0590 | – | – | – |
| 9 | – | – | 21.3729 | – | backward_elimination 0.0275, best_party 0.0275, cost_aware 0.0272, diversity_selection 0.0267, dynamic_selection 0.0552, equal_weights 0.0564, exhaustive_selection 0.0278, forward_selection 0.0270, learned_weights 0.0542, stacking 0.0552, threshold 0.0541, top_k 0.0267 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
