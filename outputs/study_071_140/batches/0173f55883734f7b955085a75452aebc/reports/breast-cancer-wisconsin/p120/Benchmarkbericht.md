# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | linear_svm | 456 | central | identity / 1 | 0.98096 | 0.98246 |
| 2 | breast-cancer-wisconsin | linear_svm | 123 | central | identity / 1 | 0.95158 | 0.95614 |
| 3 | breast-cancer-wisconsin | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 4 | breast-cancer-wisconsin | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 5 | breast-cancer-wisconsin | linear_svm | 42 | central | identity / 1 | 0.96149 | 0.96491 |
| 6 | breast-cancer-wisconsin | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95264 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.91383 | 0.92105 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93369 | 0.93860 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92382 | 0.92982 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90372 | 0.91228 |
| 7 | breast-cancer-wisconsin | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94223 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95158 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.95311 | 0.95614 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |
| 8 | breast-cancer-wisconsin | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93298 | 0.93860 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.98096 | 0.98246 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.97128 | 0.97368 |
| 9 | breast-cancer-wisconsin | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.02697 | -0.02632 |
| 4 | – | 5 | paired | +0.00000 | +0.00000 |
| 6 | – | 1 | paired | -0.02832 | -0.02632 |
| 7 | backward_elimination | 2 | paired | -0.01788 | -0.01754 |
| 7 | best_party | 2 | paired | -0.02697 | -0.02632 |
| 7 | cost_aware | 2 | paired | -0.02697 | -0.02632 |
| 7 | diversity_selection | 2 | paired | -0.01788 | -0.01754 |
| 7 | dynamic_selection | 2 | paired | -0.03774 | -0.03509 |
| 7 | equal_weights | 2 | paired | -0.03774 | -0.03509 |
| 7 | exhaustive_selection | 2 | paired | -0.01788 | -0.01754 |
| 7 | forward_selection | 2 | paired | -0.01788 | -0.01754 |
| 7 | learned_weights | 2 | paired | +0.00000 | +0.00000 |
| 7 | stacking | 2 | paired | -0.02775 | -0.02632 |
| 7 | threshold | 2 | paired | -0.04786 | -0.04386 |
| 7 | top_k | 2 | paired | -0.00935 | -0.00877 |
| 8 | backward_elimination | 1 | paired | -0.03942 | -0.03509 |
| 8 | best_party | 1 | paired | -0.04797 | -0.04386 |
| 8 | cost_aware | 1 | paired | -0.04797 | -0.04386 |
| 8 | diversity_selection | 1 | paired | -0.04797 | -0.04386 |
| 8 | dynamic_selection | 1 | paired | -0.02883 | -0.02632 |
| 8 | equal_weights | 1 | paired | -0.02938 | -0.02632 |
| 8 | exhaustive_selection | 1 | paired | -0.04797 | -0.04386 |
| 8 | forward_selection | 1 | paired | -0.04797 | -0.04386 |
| 8 | learned_weights | 1 | paired | -0.03942 | -0.03509 |
| 8 | stacking | 1 | paired | -0.02785 | -0.02632 |
| 8 | threshold | 1 | paired | -0.03942 | -0.03509 |
| 8 | top_k | 1 | paired | -0.04797 | -0.04386 |
| 9 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 9 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 9 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 9 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | dynamic_selection | 5 | paired | +0.00979 | +0.00877 |
| 9 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 9 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 9 | stacking | 5 | paired | +0.01947 | +0.01754 |
| 9 | threshold | 5 | paired | +0.00979 | +0.00877 |
| 9 | top_k | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02237 | -0.02047 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01910 | -0.01754 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01843 | -0.01754 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01911 | -0.01754 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02583 | -0.02339 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01893 | -0.01754 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01204 | -0.01170 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02498 | -0.02339 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01314 | -0.01170 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02195 | -0.02047 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02498 | -0.02339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0062 | 0.0011 | – | – | – |
| 2 | – | – | 0.0068 | 0.0011 | – | – | – |
| 3 | – | – | 0.0015 | 0.0019 | – | – | – |
| 4 | – | – | 0.0017 | 0.0019 | – | – | – |
| 5 | – | – | 0.0077 | 0.0013 | – | – | – |
| 6 | – | – | 0.0021 | 0.0030 | – | – | – |
| 7 | – | – | 0.0367 | – | backward_elimination 0.0080, best_party 0.0020, cost_aware 0.0020, diversity_selection 0.0073, dynamic_selection 0.0106, equal_weights 0.0089, exhaustive_selection 0.0066, forward_selection 0.0074, learned_weights 0.0086, stacking 0.0083, threshold 0.0069, top_k 0.0034 | – | – |
| 8 | – | – | 0.0403 | – | backward_elimination 0.0052, best_party 0.0019, cost_aware 0.0022, diversity_selection 0.0020, dynamic_selection 0.0085, equal_weights 0.0088, exhaustive_selection 0.0018, forward_selection 0.0017, learned_weights 0.0079, stacking 0.0095, threshold 0.0053, top_k 0.0019 | – | – |
| 9 | – | – | 0.0400 | – | backward_elimination 0.0023, best_party 0.0023, cost_aware 0.0020, diversity_selection 0.0032, dynamic_selection 0.0099, equal_weights 0.0089, exhaustive_selection 0.0019, forward_selection 0.0018, learned_weights 0.0082, stacking 0.0092, threshold 0.0068, top_k 0.0022 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
