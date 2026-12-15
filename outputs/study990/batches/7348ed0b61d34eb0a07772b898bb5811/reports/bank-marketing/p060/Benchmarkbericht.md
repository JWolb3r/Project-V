# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65568 | 0.86365 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64786 | 0.87183 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64786 | 0.87183 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65568 | 0.86365 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47178 | 0.88311 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53871 | 0.88322 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65568 | 0.86365 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65568 | 0.86365 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64111 | 0.87969 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56920 | 0.88455 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64786 | 0.87183 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65568 | 0.86365 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64625 | 0.87482 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47167 | 0.88278 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53992 | 0.88300 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64625 | 0.87482 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64625 | 0.87482 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59274 | 0.88267 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56730 | 0.88322 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 6 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64540 | 0.87559 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66624 | 0.87239 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66624 | 0.87239 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47662 | 0.88378 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.54039 | 0.88444 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66624 | 0.87239 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66624 | 0.87239 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64249 | 0.88709 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56643 | 0.88422 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65891 | 0.87991 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66624 | 0.87239 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64786 | 0.87183 |
| 9 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65891 | 0.87991 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00124 | +0.01935 |
| 2 | best_party | 1 | paired | -0.00907 | +0.02754 |
| 2 | cost_aware | 1 | paired | -0.00907 | +0.02754 |
| 2 | diversity_selection | 1 | paired | -0.00124 | +0.01935 |
| 2 | dynamic_selection | 1 | paired | -0.18515 | +0.03881 |
| 2 | equal_weights | 1 | paired | -0.11822 | +0.03893 |
| 2 | exhaustive_selection | 1 | paired | -0.00124 | +0.01935 |
| 2 | forward_selection | 1 | paired | -0.00124 | +0.01935 |
| 2 | learned_weights | 1 | paired | -0.01582 | +0.03539 |
| 2 | stacking | 1 | paired | -0.08773 | +0.04025 |
| 2 | threshold | 1 | paired | -0.00907 | +0.02754 |
| 2 | top_k | 1 | paired | -0.00124 | +0.01935 |
| 5 | backward_elimination | 3 | paired | -0.00295 | +0.03771 |
| 5 | best_party | 3 | paired | -0.00295 | +0.03771 |
| 5 | cost_aware | 3 | paired | -0.00295 | +0.03771 |
| 5 | diversity_selection | 3 | paired | -0.00210 | +0.03693 |
| 5 | dynamic_selection | 3 | paired | -0.17668 | +0.04490 |
| 5 | equal_weights | 3 | paired | -0.10843 | +0.04512 |
| 5 | exhaustive_selection | 3 | paired | -0.00210 | +0.03693 |
| 5 | forward_selection | 3 | paired | -0.00210 | +0.03693 |
| 5 | learned_weights | 3 | paired | -0.05561 | +0.04479 |
| 5 | stacking | 3 | paired | -0.08105 | +0.04534 |
| 5 | threshold | 3 | paired | -0.00295 | +0.03771 |
| 5 | top_k | 3 | paired | -0.00295 | +0.03771 |
| 6 | – | 3 | paired | -0.00295 | +0.03771 |
| 7 | backward_elimination | 4 | paired | +0.00346 | +0.02411 |
| 7 | best_party | 4 | paired | -0.00387 | +0.03163 |
| 7 | cost_aware | 4 | paired | -0.00387 | +0.03163 |
| 7 | diversity_selection | 4 | paired | +0.00346 | +0.02411 |
| 7 | dynamic_selection | 4 | paired | -0.18616 | +0.03550 |
| 7 | equal_weights | 4 | paired | -0.12239 | +0.03616 |
| 7 | exhaustive_selection | 4 | paired | +0.00346 | +0.02411 |
| 7 | forward_selection | 4 | paired | +0.00346 | +0.02411 |
| 7 | learned_weights | 4 | paired | -0.02029 | +0.03881 |
| 7 | stacking | 4 | paired | -0.09635 | +0.03594 |
| 7 | threshold | 4 | paired | -0.00387 | +0.03163 |
| 7 | top_k | 4 | paired | +0.00346 | +0.02411 |
| 8 | – | 1 | paired | -0.00907 | +0.02754 |
| 9 | – | 4 | paired | -0.00387 | +0.03163 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00025 | +0.02706 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00530 | +0.03229 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11634 | +0.04007 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00004 | +0.02680 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00530 | +0.03229 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03057 | +0.03966 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00004 | +0.02680 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.08838 | +0.04051 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00025 | +0.02706 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00530 | +0.03229 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00530 | +0.03229 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.18266 | +0.03974 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00004 | +0.02680 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4485 | 0.1856 | – | – | – |
| 2 | – | – | 0.4519 | – | backward_elimination 0.1124, best_party 0.0358, cost_aware 0.0408, diversity_selection 0.0612, dynamic_selection 0.1498, equal_weights 0.1631, exhaustive_selection 0.0726, forward_selection 0.0625, learned_weights 0.1749, stacking 0.0954, threshold 0.0362, top_k 0.0582 | 5746688 | – |
| 3 | – | – | 0.3116 | 0.1282 | – | – | – |
| 4 | – | – | 0.2423 | 0.0742 | – | – | – |
| 5 | – | – | 0.4520 | – | backward_elimination 0.0280, best_party 0.0406, cost_aware 0.0251, diversity_selection 0.0485, dynamic_selection 0.1146, equal_weights 0.1256, exhaustive_selection 0.0614, forward_selection 0.0607, learned_weights 0.1043, stacking 0.1025, threshold 0.0275, top_k 0.0286 | 5459968 | – |
| 6 | – | – | 0.0181 | 0.0495 | – | 94208 | – |
| 7 | – | – | 0.4340 | – | backward_elimination 0.0930, best_party 0.0364, cost_aware 0.0334, diversity_selection 0.0622, dynamic_selection 0.1278, equal_weights 0.1350, exhaustive_selection 0.0497, forward_selection 0.0644, learned_weights 0.1101, stacking 0.0839, threshold 0.0373, top_k 0.0540 | 6090752 | – |
| 8 | – | – | 0.0343 | 0.0709 | – | 135168 | – |
| 9 | – | – | 0.0185 | 0.0364 | – | 565248 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
