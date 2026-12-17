# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33315 | 0.35388 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29374 | 0.29336 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29175 | 0.29125 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29175 | 0.29125 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29374 | 0.29336 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.31026 | 0.31450 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.06617 | 0.10932 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29374 | 0.29336 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29374 | 0.29336 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.20790 | 0.23297 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23508 | 0.54249 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29175 | 0.29125 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29374 | 0.29336 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33380 | 0.35932 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.29175 | 0.29125 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34252 | 0.36296 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33315 | 0.35388 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33315 | 0.35388 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34252 | 0.36296 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.36905 | 0.39998 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.07131 | 0.11406 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34252 | 0.36296 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34252 | 0.36296 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24053 | 0.24140 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.23731 | 0.54385 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33315 | 0.35388 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34252 | 0.36296 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33614 | 0.36147 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33380 | 0.35932 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34924 | 0.37664 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34924 | 0.37664 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.32989 | 0.46858 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14257 | 0.15492 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34924 | 0.37664 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34924 | 0.37664 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.24256 | 0.53587 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26335 | 0.54101 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.33380 | 0.35932 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34924 | 0.37664 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | +0.12050 | +0.13578 |
| 3 | backward_elimination | 9 | paired | +0.08958 | +0.08542 |
| 3 | best_party | 9 | paired | +0.08760 | +0.08330 |
| 3 | cost_aware | 9 | paired | +0.08760 | +0.08330 |
| 3 | diversity_selection | 9 | paired | +0.08958 | +0.08542 |
| 3 | dynamic_selection | 9 | paired | +0.10610 | +0.10656 |
| 3 | equal_weights | 9 | paired | -0.13798 | -0.09863 |
| 3 | exhaustive_selection | 9 | paired | +0.08958 | +0.08542 |
| 3 | forward_selection | 9 | paired | +0.08958 | +0.08542 |
| 3 | learned_weights | 9 | paired | +0.00374 | +0.02503 |
| 3 | stacking | 9 | paired | +0.03092 | +0.33455 |
| 3 | threshold | 9 | paired | +0.08760 | +0.08330 |
| 3 | top_k | 9 | paired | +0.08958 | +0.08542 |
| 5 | – | 1 | paired | +0.08961 | +0.11641 |
| 6 | – | 9 | paired | +0.08760 | +0.08330 |
| 7 | backward_elimination | 4 | paired | +0.12987 | +0.14486 |
| 7 | best_party | 4 | paired | +0.12050 | +0.13578 |
| 7 | cost_aware | 4 | paired | +0.12050 | +0.13578 |
| 7 | diversity_selection | 4 | paired | +0.12987 | +0.14486 |
| 7 | dynamic_selection | 4 | paired | +0.15640 | +0.18188 |
| 7 | equal_weights | 4 | paired | -0.14133 | -0.10404 |
| 7 | exhaustive_selection | 4 | paired | +0.12987 | +0.14486 |
| 7 | forward_selection | 4 | paired | +0.12987 | +0.14486 |
| 7 | learned_weights | 4 | paired | +0.02788 | +0.02330 |
| 7 | stacking | 4 | paired | +0.02466 | +0.32575 |
| 7 | threshold | 4 | paired | +0.12050 | +0.13578 |
| 7 | top_k | 4 | paired | +0.12987 | +0.14486 |
| 8 | backward_elimination | 1 | paired | +0.09195 | +0.11857 |
| 8 | best_party | 1 | paired | +0.08961 | +0.11641 |
| 8 | cost_aware | 1 | paired | +0.10504 | +0.13373 |
| 8 | diversity_selection | 1 | paired | +0.10504 | +0.13373 |
| 8 | dynamic_selection | 1 | paired | +0.08569 | +0.22568 |
| 8 | equal_weights | 1 | paired | -0.10163 | -0.08798 |
| 8 | exhaustive_selection | 1 | paired | +0.10504 | +0.13373 |
| 8 | forward_selection | 1 | paired | +0.10504 | +0.13373 |
| 8 | learned_weights | 1 | paired | -0.00164 | +0.29296 |
| 8 | stacking | 1 | paired | +0.01916 | +0.29810 |
| 8 | threshold | 1 | paired | +0.08961 | +0.11641 |
| 8 | top_k | 1 | paired | +0.10504 | +0.13373 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.11606 | +0.17137 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09923 | +0.11183 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10816 | +0.12134 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02491 | +0.31947 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09923 | +0.11183 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10816 | +0.12134 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10380 | +0.11628 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09923 | +0.11183 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10816 | +0.12134 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10438 | +0.11761 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.10816 | +0.12134 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12698 | -0.09688 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01000 | +0.11376 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.0714 | 0.9303 | – | – | – |
| 2 | – | – | 0.0365 | 0.7496 | – | 12054528 | – |
| 3 | – | – | 1.9048 | – | backward_elimination 0.9975, best_party 0.8694, cost_aware 0.8003, diversity_selection 1.3181, dynamic_selection 1.4133, equal_weights 1.2551, exhaustive_selection 0.7932, forward_selection 0.7921, learned_weights 1.1012, stacking 1.2203, threshold 0.7754, top_k 1.0324 | 91561984 | – |
| 4 | – | – | 4.4752 | 1.1160 | – | – | – |
| 5 | – | – | 0.0313 | 0.7050 | – | 15032320 | – |
| 6 | – | – | 0.0378 | 0.7173 | – | 12562432 | – |
| 7 | – | – | 1.7090 | – | backward_elimination 0.9096, best_party 0.7483, cost_aware 0.8528, diversity_selection 0.7817, dynamic_selection 1.2405, equal_weights 1.2563, exhaustive_selection 1.0231, forward_selection 0.9402, learned_weights 1.2291, stacking 1.2713, threshold 0.9735, top_k 0.9733 | 92213248 | – |
| 8 | – | – | 1.8977 | – | backward_elimination 1.1044, best_party 0.7866, cost_aware 0.9147, diversity_selection 0.8120, dynamic_selection 1.1085, equal_weights 1.2543, exhaustive_selection 0.7905, forward_selection 0.6991, learned_weights 1.3724, stacking 1.1604, threshold 0.6858, top_k 0.9027 | 97841152 | – |
| 9 | – | – | 4.1637 | 1.1149 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
