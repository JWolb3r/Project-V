# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44638 | 0.50646 |
| 2 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 2 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 2 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44638 | 0.50646 |
| 2 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48916 | 0.62888 |
| 2 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44638 | 0.50646 |
| 2 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 2 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 2 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44248 | 0.56230 |
| 2 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54958 | 0.67308 |
| 2 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 2 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 3 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45128 | 0.55810 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44909 | 0.56084 |
| 6 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 7 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45135 | 0.51107 |
| 7 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44909 | 0.56084 |
| 7 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44909 | 0.56084 |
| 7 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45135 | 0.51107 |
| 7 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48810 | 0.63049 |
| 7 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45135 | 0.51107 |
| 7 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45135 | 0.51107 |
| 7 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44909 | 0.56084 |
| 7 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45417 | 0.56642 |
| 7 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54484 | 0.67211 |
| 7 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.44909 | 0.56084 |
| 7 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45135 | 0.51107 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46014 | 0.51042 |
| 9 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45128 | 0.55810 |
| 9 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45128 | 0.55810 |
| 9 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46014 | 0.51042 |
| 9 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50557 | 0.64779 |
| 9 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.43704 | 0.49337 |
| 9 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46014 | 0.51042 |
| 9 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46014 | 0.51042 |
| 9 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45697 | 0.56496 |
| 9 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55700 | 0.67696 |
| 9 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.45128 | 0.55810 |
| 9 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.46014 | 0.51042 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.08591 | -0.10658 |
| 2 | best_party | 1 | paired | -0.09490 | -0.05535 |
| 2 | cost_aware | 1 | paired | -0.09490 | -0.05535 |
| 2 | diversity_selection | 1 | paired | -0.08591 | -0.10658 |
| 2 | dynamic_selection | 1 | paired | -0.04313 | +0.01584 |
| 2 | equal_weights | 1 | paired | -0.08591 | -0.10658 |
| 2 | exhaustive_selection | 1 | paired | -0.09490 | -0.05535 |
| 2 | forward_selection | 1 | paired | -0.09490 | -0.05535 |
| 2 | learned_weights | 1 | paired | -0.08982 | -0.05074 |
| 2 | stacking | 1 | paired | +0.01729 | +0.06004 |
| 2 | threshold | 1 | paired | -0.09490 | -0.05535 |
| 2 | top_k | 1 | paired | -0.09490 | -0.05535 |
| 3 | – | 6 | paired | -0.08703 | -0.05907 |
| 5 | – | 4 | paired | -0.08190 | -0.05268 |
| 7 | backward_elimination | 4 | paired | -0.07963 | -0.10246 |
| 7 | best_party | 4 | paired | -0.08190 | -0.05268 |
| 7 | cost_aware | 4 | paired | -0.08190 | -0.05268 |
| 7 | diversity_selection | 4 | paired | -0.07963 | -0.10246 |
| 7 | dynamic_selection | 4 | paired | -0.04289 | +0.01697 |
| 7 | equal_weights | 4 | paired | -0.07963 | -0.10246 |
| 7 | exhaustive_selection | 4 | paired | -0.07963 | -0.10246 |
| 7 | forward_selection | 4 | paired | -0.08190 | -0.05268 |
| 7 | learned_weights | 4 | paired | -0.07681 | -0.04711 |
| 7 | stacking | 4 | paired | +0.01386 | +0.05858 |
| 7 | threshold | 4 | paired | -0.08190 | -0.05268 |
| 7 | top_k | 4 | paired | -0.07963 | -0.10246 |
| 8 | – | 1 | paired | -0.09490 | -0.05535 |
| 9 | backward_elimination | 6 | paired | -0.07817 | -0.10674 |
| 9 | best_party | 6 | paired | -0.08703 | -0.05907 |
| 9 | cost_aware | 6 | paired | -0.08703 | -0.05907 |
| 9 | diversity_selection | 6 | paired | -0.07817 | -0.10674 |
| 9 | dynamic_selection | 6 | paired | -0.03274 | +0.03062 |
| 9 | equal_weights | 6 | paired | -0.10127 | -0.12379 |
| 9 | exhaustive_selection | 6 | paired | -0.07817 | -0.10674 |
| 9 | forward_selection | 6 | paired | -0.07817 | -0.10674 |
| 9 | learned_weights | 6 | paired | -0.08134 | -0.05220 |
| 9 | stacking | 6 | paired | +0.01868 | +0.05979 |
| 9 | threshold | 6 | paired | -0.08703 | -0.05907 |
| 9 | top_k | 6 | paired | -0.07817 | -0.10674 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08894 | -0.11094 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08124 | -0.10526 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08424 | -0.08818 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.01661 | +0.05947 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08266 | -0.05002 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08424 | -0.08818 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08499 | -0.07159 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.08124 | -0.10526 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03958 | +0.02114 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6257 | 0.3997 | – | – | – |
| 2 | – | – | 0.8062 | – | backward_elimination 0.3250, best_party 0.1257, cost_aware 0.1091, diversity_selection 0.3080, dynamic_selection 0.4161, equal_weights 0.3196, exhaustive_selection 0.1074, forward_selection 0.0899, learned_weights 0.2874, stacking 0.3562, threshold 0.1093, top_k 0.1200 | 11788288 | – |
| 3 | – | – | 0.0324 | 0.2893 | – | 2023424 | – |
| 4 | – | – | 0.4885 | 0.3641 | – | – | – |
| 5 | – | – | 0.0329 | 0.1739 | – | 3387392 | – |
| 6 | – | – | 0.7217 | 0.4226 | – | – | – |
| 7 | – | – | 0.6818 | – | backward_elimination 0.3888, best_party 0.1066, cost_aware 0.1061, diversity_selection 0.3436, dynamic_selection 0.3180, equal_weights 0.3502, exhaustive_selection 0.4247, forward_selection 0.1345, learned_weights 0.3295, stacking 0.2957, threshold 0.0962, top_k 0.3777 | 13733888 | – |
| 8 | – | – | 0.0318 | 0.2766 | – | 1085440 | – |
| 9 | – | – | 0.7010 | – | backward_elimination 0.1966, best_party 0.1102, cost_aware 0.1051, diversity_selection 0.2067, dynamic_selection 0.2974, equal_weights 0.3288, exhaustive_selection 0.1899, forward_selection 0.3005, learned_weights 0.4341, stacking 0.4470, threshold 0.1628, top_k 0.2084 | 11104256 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
