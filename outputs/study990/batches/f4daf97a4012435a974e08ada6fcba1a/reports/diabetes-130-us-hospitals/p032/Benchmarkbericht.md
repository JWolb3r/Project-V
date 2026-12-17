# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.18267 | 0.19116 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.27882 | 0.27992 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20754 | 0.21435 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25239 | 0.25129 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.24020 | 0.54180 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.25174 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.34774 | 0.40081 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.25459 | 0.25298 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29781 | 0.35281 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23792 | 0.53866 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20399 | 0.20680 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20399 | 0.20680 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.26607 | 0.26919 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20364 | 0.20660 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.20898 | 0.21746 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.29784 | 0.35408 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.04867 | +0.04380 |
| 4 | – | 3 | paired | -0.02998 | -0.02695 |
| 5 | backward_elimination | 9 | paired | +0.04867 | +0.04380 |
| 5 | best_party | 9 | paired | +0.04867 | +0.04380 |
| 5 | cost_aware | 9 | paired | +0.04867 | +0.04380 |
| 5 | diversity_selection | 9 | paired | +0.04867 | +0.04380 |
| 5 | dynamic_selection | 9 | paired | +0.07466 | +0.07197 |
| 5 | equal_weights | 9 | paired | +0.00338 | +0.00640 |
| 5 | exhaustive_selection | 9 | paired | +0.04867 | +0.04380 |
| 5 | forward_selection | 9 | paired | +0.04867 | +0.04380 |
| 5 | learned_weights | 9 | paired | +0.04823 | +0.04335 |
| 5 | stacking | 9 | paired | +0.03604 | +0.33386 |
| 5 | threshold | 9 | paired | +0.04867 | +0.04380 |
| 5 | top_k | 9 | paired | +0.04867 | +0.04380 |
| 6 | backward_elimination | 1 | paired | +0.05364 | +0.11118 |
| 6 | best_party | 1 | paired | +0.05364 | +0.11118 |
| 6 | cost_aware | 1 | paired | +0.05364 | +0.11118 |
| 6 | diversity_selection | 1 | paired | +0.05364 | +0.11118 |
| 6 | dynamic_selection | 1 | paired | +0.10355 | +0.15791 |
| 6 | equal_weights | 1 | paired | +0.01039 | +0.01008 |
| 6 | exhaustive_selection | 1 | paired | +0.05364 | +0.11118 |
| 6 | forward_selection | 1 | paired | +0.05364 | +0.11118 |
| 6 | learned_weights | 1 | paired | +0.05361 | +0.10990 |
| 6 | stacking | 1 | paired | -0.00627 | +0.29575 |
| 6 | threshold | 1 | paired | +0.05364 | +0.11118 |
| 6 | top_k | 1 | paired | +0.05364 | +0.11118 |
| 7 | backward_elimination | 3 | paired | -0.00367 | -0.00064 |
| 7 | best_party | 3 | paired | -0.00866 | -0.01130 |
| 7 | cost_aware | 3 | paired | -0.00866 | -0.01130 |
| 7 | diversity_selection | 3 | paired | -0.00367 | -0.00064 |
| 7 | dynamic_selection | 3 | paired | +0.05343 | +0.05108 |
| 7 | equal_weights | 3 | paired | -0.00367 | -0.00064 |
| 7 | exhaustive_selection | 3 | paired | -0.00367 | -0.00064 |
| 7 | forward_selection | 3 | paired | -0.00367 | -0.00064 |
| 7 | learned_weights | 3 | paired | -0.00901 | -0.01150 |
| 7 | stacking | 3 | paired | +0.02203 | +0.32516 |
| 7 | threshold | 3 | paired | -0.00367 | -0.00064 |
| 7 | top_k | 3 | paired | -0.00367 | -0.00064 |
| 8 | – | 1 | paired | +0.05364 | +0.11118 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03094 | +0.04725 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03121 | +0.04789 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03121 | +0.04789 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02411 | +0.04267 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01727 | +0.31826 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00337 | +0.00528 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03288 | +0.05144 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07721 | +0.09365 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.5506 | 1.8105 | – | – | – |
| 2 | – | – | 0.0389 | 0.6089 | – | 16207872 | – |
| 3 | – | – | 4.5375 | 1.1724 | – | – | – |
| 4 | – | – | 0.0494 | 0.7258 | – | 14364672 | – |
| 5 | – | – | 1.2884 | – | backward_elimination 0.7903, best_party 0.8167, cost_aware 0.7618, diversity_selection 0.7347, dynamic_selection 1.0468, equal_weights 1.0690, exhaustive_selection 0.7043, forward_selection 0.6350, learned_weights 1.0806, stacking 1.1230, threshold 0.7014, top_k 0.7727 | 92475392 | – |
| 6 | – | – | 2.1011 | – | backward_elimination 0.6881, best_party 0.6486, cost_aware 0.6957, diversity_selection 0.6390, dynamic_selection 1.0922, equal_weights 1.2473, exhaustive_selection 0.6882, forward_selection 0.7970, learned_weights 1.2235, stacking 1.1887, threshold 0.7579, top_k 0.7138 | 96710656 | – |
| 7 | – | – | 1.3270 | – | backward_elimination 1.1415, best_party 0.5152, cost_aware 0.5172, diversity_selection 1.2020, dynamic_selection 1.1990, equal_weights 1.2912, exhaustive_selection 1.3419, forward_selection 1.1873, learned_weights 1.2254, stacking 1.2237, threshold 1.2688, top_k 1.2299 | 95424512 | – |
| 8 | – | – | 0.0342 | 0.7207 | – | 14753792 | – |
| 9 | – | – | 4.1639 | 0.9627 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
