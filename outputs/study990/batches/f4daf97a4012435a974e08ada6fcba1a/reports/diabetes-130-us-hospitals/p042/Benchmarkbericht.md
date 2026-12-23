# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.25445 | 0.25897 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.30423 | 0.31060 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.10451 | 0.13371 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16143 | 0.17610 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23463 | 0.54301 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.26875 | 0.26573 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.18776 | 0.19395 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.28644 | 0.29696 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11322 | 0.13942 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11472 | 0.14188 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23759 | 0.54259 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11322 | 0.13942 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.21620 | 0.21976 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16632 | 0.17385 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.35156 | 0.39651 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.15314 | 0.16461 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.09548 | 0.12639 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.23912 | 0.53880 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31998 | 0.36269 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.07890 | 0.11697 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.07578 | +0.11979 |
| 3 | backward_elimination | 4 | paired | +0.05611 | +0.04763 |
| 3 | best_party | 4 | paired | +0.05611 | +0.04763 |
| 3 | cost_aware | 4 | paired | +0.05611 | +0.04763 |
| 3 | diversity_selection | 4 | paired | +0.04180 | +0.04087 |
| 3 | dynamic_selection | 4 | paired | +0.09158 | +0.09249 |
| 3 | equal_weights | 4 | paired | -0.10814 | -0.08440 |
| 3 | exhaustive_selection | 4 | paired | +0.05611 | +0.04763 |
| 3 | forward_selection | 4 | paired | +0.05611 | +0.04763 |
| 3 | learned_weights | 4 | paired | -0.05122 | -0.04200 |
| 3 | stacking | 4 | paired | +0.02199 | +0.32491 |
| 3 | threshold | 4 | paired | +0.05611 | +0.04763 |
| 3 | top_k | 4 | paired | +0.05611 | +0.04763 |
| 5 | backward_elimination | 9 | paired | +0.01204 | +0.01182 |
| 5 | best_party | 9 | paired | -0.01640 | -0.01399 |
| 5 | cost_aware | 9 | paired | +0.01204 | +0.01182 |
| 5 | diversity_selection | 9 | paired | +0.01204 | +0.01182 |
| 5 | dynamic_selection | 9 | paired | +0.08228 | +0.08902 |
| 5 | equal_weights | 9 | paired | -0.09094 | -0.06853 |
| 5 | exhaustive_selection | 9 | paired | +0.01204 | +0.01182 |
| 5 | forward_selection | 9 | paired | +0.01204 | +0.01182 |
| 5 | learned_weights | 9 | paired | -0.08944 | -0.06606 |
| 5 | stacking | 9 | paired | +0.03343 | +0.33465 |
| 5 | threshold | 9 | paired | -0.09094 | -0.06853 |
| 5 | top_k | 9 | paired | +0.01204 | +0.01182 |
| 6 | – | 9 | paired | -0.03784 | -0.03409 |
| 7 | backward_elimination | 2 | paired | +0.07578 | +0.11979 |
| 7 | best_party | 2 | paired | +0.07578 | +0.11979 |
| 7 | cost_aware | 2 | paired | +0.07578 | +0.11979 |
| 7 | diversity_selection | 2 | paired | +0.07578 | +0.11979 |
| 7 | dynamic_selection | 2 | paired | +0.10737 | +0.15360 |
| 7 | equal_weights | 2 | paired | -0.09105 | -0.07829 |
| 7 | exhaustive_selection | 2 | paired | +0.07578 | +0.11979 |
| 7 | forward_selection | 2 | paired | +0.07578 | +0.11979 |
| 7 | learned_weights | 2 | paired | -0.14872 | -0.11651 |
| 7 | stacking | 2 | paired | -0.00508 | +0.29590 |
| 7 | threshold | 2 | paired | +0.07578 | +0.11979 |
| 7 | top_k | 2 | paired | +0.07578 | +0.11979 |
| 8 | – | 4 | paired | -0.13374 | -0.10113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04798 | +0.05975 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03193 | -0.00514 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01365 | +0.03296 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09374 | +0.11170 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04798 | +0.05975 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04798 | +0.05975 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01678 | +0.31849 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04321 | +0.05749 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04798 | +0.05975 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09646 | -0.07486 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03850 | +0.05114 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09671 | -0.07707 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04798 | +0.05975 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0544 | 0.6928 | – | 12972032 | – |
| 2 | – | – | 4.2144 | 1.8037 | – | – | – |
| 3 | – | – | 1.9315 | – | backward_elimination 0.6461, best_party 0.6691, cost_aware 0.5957, diversity_selection 0.9974, dynamic_selection 1.1106, equal_weights 1.2521, exhaustive_selection 0.7264, forward_selection 0.6874, learned_weights 1.1917, stacking 1.1813, threshold 0.6344, top_k 0.7227 | 95100928 | – |
| 4 | – | – | 5.6707 | 1.2941 | – | – | – |
| 5 | – | – | 1.9323 | – | backward_elimination 0.8560, best_party 0.4100, cost_aware 0.9817, diversity_selection 0.7238, dynamic_selection 1.1227, equal_weights 1.0810, exhaustive_selection 0.7295, forward_selection 0.8501, learned_weights 1.1803, stacking 1.3032, threshold 1.1551, top_k 0.8940 | 95506432 | – |
| 6 | – | – | 0.0643 | 0.6307 | – | 14393344 | – |
| 7 | – | – | 2.7281 | – | backward_elimination 0.7151, best_party 0.6625, cost_aware 0.6576, diversity_selection 0.7008, dynamic_selection 1.2495, equal_weights 1.2698, exhaustive_selection 0.5915, forward_selection 0.6333, learned_weights 1.2088, stacking 1.1238, threshold 0.5849, top_k 0.6246 | 97517568 | – |
| 8 | – | – | 0.0463 | 0.2480 | – | 13164544 | – |
| 9 | – | – | 4.3838 | 1.0744 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
