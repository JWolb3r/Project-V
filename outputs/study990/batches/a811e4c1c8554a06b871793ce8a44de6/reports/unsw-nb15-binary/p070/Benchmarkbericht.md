# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.86474 | 0.87356 |
| 2 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 4 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89586 | 0.90405 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89814 | 0.90637 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89586 | 0.90405 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89342 | 0.90179 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.90074 | 0.90898 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89586 | 0.90405 |
| 5 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89541 | 0.90408 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89237 | 0.90053 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89444 | 0.90261 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89237 | 0.90053 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89347 | 0.90167 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89237 | 0.90053 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88796 | 0.89623 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89332 | 0.90152 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89670 | 0.90500 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89332 | 0.90152 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89484 | 0.90316 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89332 | 0.90152 |
| 7 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.88939 | 0.89783 |
| 8 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89342 | 0.90179 |
| 9 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.89094 | 0.89962 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.02825 | -0.02760 |
| 5 | backward_elimination | 4 | paired | +0.00260 | +0.00307 |
| 5 | best_party | 4 | paired | +0.00260 | +0.00307 |
| 5 | cost_aware | 4 | paired | +0.00260 | +0.00307 |
| 5 | diversity_selection | 4 | paired | +0.00305 | +0.00304 |
| 5 | dynamic_selection | 4 | paired | +0.00533 | +0.00536 |
| 5 | equal_weights | 4 | paired | +0.00305 | +0.00304 |
| 5 | exhaustive_selection | 4 | paired | +0.00260 | +0.00307 |
| 5 | forward_selection | 4 | paired | +0.00260 | +0.00307 |
| 5 | learned_weights | 4 | paired | +0.00061 | +0.00078 |
| 5 | stacking | 4 | paired | +0.00793 | +0.00797 |
| 5 | threshold | 4 | paired | +0.00305 | +0.00304 |
| 5 | top_k | 4 | paired | +0.00260 | +0.00307 |
| 6 | backward_elimination | 3 | paired | -0.00444 | -0.00431 |
| 6 | best_party | 3 | paired | -0.00444 | -0.00431 |
| 6 | cost_aware | 3 | paired | -0.00444 | -0.00431 |
| 6 | diversity_selection | 3 | paired | -0.00003 | -0.00001 |
| 6 | dynamic_selection | 3 | paired | +0.00204 | +0.00208 |
| 6 | equal_weights | 3 | paired | -0.00003 | -0.00001 |
| 6 | exhaustive_selection | 3 | paired | -0.00444 | -0.00431 |
| 6 | forward_selection | 3 | paired | -0.00444 | -0.00431 |
| 6 | learned_weights | 3 | paired | -0.00444 | -0.00431 |
| 6 | stacking | 3 | paired | +0.00108 | +0.00113 |
| 6 | threshold | 3 | paired | -0.00003 | -0.00001 |
| 6 | top_k | 3 | paired | -0.00444 | -0.00431 |
| 7 | backward_elimination | 2 | paired | -0.00360 | -0.00333 |
| 7 | best_party | 2 | paired | -0.00360 | -0.00333 |
| 7 | cost_aware | 2 | paired | -0.00360 | -0.00333 |
| 7 | diversity_selection | 2 | paired | +0.00034 | +0.00035 |
| 7 | dynamic_selection | 2 | paired | +0.00372 | +0.00383 |
| 7 | equal_weights | 2 | paired | +0.00034 | +0.00035 |
| 7 | exhaustive_selection | 2 | paired | -0.00360 | -0.00333 |
| 7 | forward_selection | 2 | paired | -0.00360 | -0.00333 |
| 7 | learned_weights | 2 | paired | -0.00360 | -0.00333 |
| 7 | stacking | 2 | paired | +0.00186 | +0.00200 |
| 7 | threshold | 2 | paired | +0.00034 | +0.00035 |
| 7 | top_k | 2 | paired | -0.00360 | -0.00333 |
| 8 | – | 4 | paired | +0.00061 | +0.00078 |
| 9 | – | 3 | paired | -0.00145 | -0.00091 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00370 | +0.00375 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00970 | -0.00925 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00112 | +0.00113 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00112 | +0.00113 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00112 | +0.00113 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00248 | -0.00229 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00362 | +0.00370 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00181 | -0.00152 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1246 | 2.8844 | – | 3522560 | – |
| 2 | – | – | 10.5619 | 3.7983 | – | – | – |
| 3 | – | – | 10.7456 | 3.7578 | – | – | – |
| 4 | – | – | 9.3160 | 3.4290 | – | – | – |
| 5 | – | – | 16.3040 | – | backward_elimination 2.5744, best_party 2.3755, cost_aware 2.3436, diversity_selection 4.0638, dynamic_selection 3.5378, equal_weights 3.8532, exhaustive_selection 2.3185, forward_selection 2.2519, learned_weights 4.1193, stacking 3.9000, threshold 3.6865, top_k 2.2643 | 23846912 | – |
| 6 | – | – | 15.4939 | – | backward_elimination 1.7411, best_party 1.6189, cost_aware 1.6867, diversity_selection 3.7399, dynamic_selection 3.5963, equal_weights 3.5530, exhaustive_selection 1.7117, forward_selection 1.7153, learned_weights 3.6452, stacking 3.5502, threshold 3.5242, top_k 1.6522 | 24178688 | – |
| 7 | – | – | 14.7769 | – | backward_elimination 1.6985, best_party 1.6396, cost_aware 1.6540, diversity_selection 3.5798, dynamic_selection 3.7962, equal_weights 3.5715, exhaustive_selection 1.5288, forward_selection 1.4922, learned_weights 3.1152, stacking 3.2008, threshold 2.8148, top_k 1.2751 | 26079232 | – |
| 8 | – | – | 0.0917 | 1.5934 | – | 3747840 | – |
| 9 | – | – | 0.1254 | 3.1960 | – | 3952640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
