# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48593 | 0.91934 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51307 | 0.91851 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48671 | 0.91934 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51280 | 0.91836 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 3 | home-credit-default-risk | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48687 | 0.91924 |
| 4 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 5 | home-credit-default-risk | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48116 | 0.91924 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50593 | 0.91799 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48489 | 0.91916 |
| 8 | home-credit-default-risk | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48768 | 0.91932 |
| 9 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00339 | -0.00026 |
| 1 | best_party | 9 | paired | -0.00339 | -0.00026 |
| 1 | cost_aware | 9 | paired | -0.00339 | -0.00026 |
| 1 | diversity_selection | 9 | paired | -0.00339 | -0.00026 |
| 1 | dynamic_selection | 9 | paired | -0.01130 | -0.00023 |
| 1 | equal_weights | 9 | paired | -0.01130 | -0.00023 |
| 1 | exhaustive_selection | 9 | paired | -0.00339 | -0.00026 |
| 1 | forward_selection | 9 | paired | -0.00339 | -0.00026 |
| 1 | learned_weights | 9 | paired | -0.00433 | -0.00016 |
| 1 | stacking | 9 | paired | +0.02280 | -0.00099 |
| 1 | threshold | 9 | paired | -0.01130 | -0.00023 |
| 1 | top_k | 9 | paired | -0.00339 | -0.00026 |
| 2 | backward_elimination | 4 | paired | -0.00159 | -0.00010 |
| 2 | best_party | 4 | paired | -0.00159 | -0.00010 |
| 2 | cost_aware | 4 | paired | -0.00159 | -0.00010 |
| 2 | diversity_selection | 4 | paired | -0.00159 | -0.00010 |
| 2 | dynamic_selection | 4 | paired | -0.01030 | -0.00015 |
| 2 | equal_weights | 4 | paired | -0.01030 | -0.00015 |
| 2 | exhaustive_selection | 4 | paired | -0.00159 | -0.00010 |
| 2 | forward_selection | 4 | paired | -0.00159 | -0.00010 |
| 2 | learned_weights | 4 | paired | -0.00255 | -0.00008 |
| 2 | stacking | 4 | paired | +0.02353 | -0.00106 |
| 2 | threshold | 4 | paired | -0.01030 | -0.00015 |
| 2 | top_k | 4 | paired | -0.00159 | -0.00010 |
| 3 | – | 9 | paired | -0.00339 | -0.00026 |
| 5 | – | 6 | paired | -0.00230 | +0.00011 |
| 7 | backward_elimination | 6 | paired | -0.00230 | +0.00011 |
| 7 | best_party | 6 | paired | -0.00230 | +0.00011 |
| 7 | cost_aware | 6 | paired | -0.00230 | +0.00011 |
| 7 | diversity_selection | 6 | paired | -0.00230 | +0.00011 |
| 7 | dynamic_selection | 6 | paired | -0.00822 | +0.00023 |
| 7 | equal_weights | 6 | paired | -0.00822 | +0.00023 |
| 7 | exhaustive_selection | 6 | paired | -0.00230 | +0.00011 |
| 7 | forward_selection | 6 | paired | -0.00230 | +0.00011 |
| 7 | learned_weights | 6 | paired | -0.00603 | +0.00020 |
| 7 | stacking | 6 | paired | +0.01874 | -0.00106 |
| 7 | threshold | 6 | paired | -0.00822 | +0.00023 |
| 7 | top_k | 6 | paired | -0.00230 | +0.00011 |
| 8 | – | 4 | paired | -0.00159 | -0.00010 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00430 | -0.00002 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.02169 | -0.00104 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00243 | -0.00008 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.3112 | – | backward_elimination 0.1449, best_party 0.1503, cost_aware 0.1459, diversity_selection 0.1401, dynamic_selection 0.3403, equal_weights 0.3576, exhaustive_selection 0.1489, forward_selection 0.1478, learned_weights 0.2766, stacking 0.2833, threshold 0.3027, top_k 0.1394 | – | – |
| 2 | – | – | 20.1858 | – | backward_elimination 0.1331, best_party 0.1294, cost_aware 0.1317, diversity_selection 0.1406, dynamic_selection 0.3288, equal_weights 0.3186, exhaustive_selection 0.1431, forward_selection 0.1308, learned_weights 0.3158, stacking 0.3337, threshold 0.3014, top_k 0.1325 | – | – |
| 3 | – | – | 0.0157 | 0.2132 | – | – | – |
| 4 | – | – | 96.2226 | 0.4584 | – | – | – |
| 5 | – | – | 0.0272 | 0.2078 | – | – | – |
| 6 | – | – | 78.6909 | 0.3515 | – | – | – |
| 7 | – | – | 19.5624 | – | backward_elimination 0.1211, best_party 0.1060, cost_aware 0.1090, diversity_selection 0.1150, dynamic_selection 0.3206, equal_weights 0.3459, exhaustive_selection 0.1122, forward_selection 0.1063, learned_weights 0.2656, stacking 0.2640, threshold 0.2767, top_k 0.1081 | – | – |
| 8 | – | – | 0.0167 | 0.1873 | – | – | – |
| 9 | – | – | 84.9050 | 0.5013 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
