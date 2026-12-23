# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50237 | 0.91833 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49992 | 0.91849 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 4 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47996 | 0.91924 |
| 5 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 6 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 7 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47936 | 0.91924 |
| 8 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.49988 | 0.91841 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47895 | 0.91919 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00930 | -0.00018 |
| 1 | best_party | 5 | paired | -0.00930 | -0.00018 |
| 1 | cost_aware | 5 | paired | -0.00930 | -0.00018 |
| 1 | diversity_selection | 5 | paired | -0.00930 | -0.00018 |
| 1 | dynamic_selection | 5 | paired | -0.01030 | -0.00015 |
| 1 | equal_weights | 5 | paired | -0.01030 | -0.00015 |
| 1 | exhaustive_selection | 5 | paired | -0.00930 | -0.00018 |
| 1 | forward_selection | 5 | paired | -0.00930 | -0.00018 |
| 1 | learned_weights | 5 | paired | -0.01030 | -0.00015 |
| 1 | stacking | 5 | paired | +0.01311 | -0.00109 |
| 1 | threshold | 5 | paired | -0.01030 | -0.00015 |
| 1 | top_k | 5 | paired | -0.00930 | -0.00018 |
| 2 | backward_elimination | 8 | paired | -0.01090 | -0.00026 |
| 2 | best_party | 8 | paired | -0.01030 | -0.00026 |
| 2 | cost_aware | 8 | paired | -0.01030 | -0.00026 |
| 2 | diversity_selection | 8 | paired | -0.01030 | -0.00026 |
| 2 | dynamic_selection | 8 | paired | -0.01130 | -0.00023 |
| 2 | equal_weights | 8 | paired | -0.01130 | -0.00023 |
| 2 | exhaustive_selection | 8 | paired | -0.01030 | -0.00026 |
| 2 | forward_selection | 8 | paired | -0.01030 | -0.00026 |
| 2 | learned_weights | 8 | paired | -0.01130 | -0.00023 |
| 2 | stacking | 8 | paired | +0.00966 | -0.00101 |
| 2 | threshold | 8 | paired | -0.01130 | -0.00023 |
| 2 | top_k | 8 | paired | -0.01030 | -0.00026 |
| 3 | – | 6 | paired | -0.00824 | +0.00015 |
| 4 | – | 5 | paired | -0.00930 | -0.00018 |
| 7 | – | 8 | paired | -0.01090 | -0.00026 |
| 9 | backward_elimination | 6 | paired | -0.00824 | +0.00015 |
| 9 | best_party | 6 | paired | -0.00824 | +0.00015 |
| 9 | cost_aware | 6 | paired | -0.00824 | +0.00015 |
| 9 | diversity_selection | 6 | paired | -0.00824 | +0.00015 |
| 9 | dynamic_selection | 6 | paired | -0.00822 | +0.00023 |
| 9 | equal_weights | 6 | paired | -0.00822 | +0.00023 |
| 9 | exhaustive_selection | 6 | paired | -0.00824 | +0.00015 |
| 9 | forward_selection | 6 | paired | -0.00824 | +0.00015 |
| 9 | learned_weights | 6 | paired | -0.00822 | +0.00023 |
| 9 | stacking | 6 | paired | +0.01269 | -0.00063 |
| 9 | threshold | 6 | paired | -0.00822 | +0.00023 |
| 9 | top_k | 6 | paired | -0.00824 | +0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00948 | -0.00010 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00948 | -0.00010 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01182 | -0.00091 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00928 | -0.00010 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.8128 | – | backward_elimination 0.0940, best_party 0.0860, cost_aware 0.0850, diversity_selection 0.0926, dynamic_selection 0.2574, equal_weights 0.2909, exhaustive_selection 0.1106, forward_selection 0.1083, learned_weights 0.3090, stacking 0.3073, threshold 0.3158, top_k 0.1058 | – | – |
| 2 | – | – | 27.1999 | – | backward_elimination 0.1132, best_party 0.1155, cost_aware 0.1137, diversity_selection 0.1120, dynamic_selection 0.3112, equal_weights 0.3206, exhaustive_selection 0.1147, forward_selection 0.1122, learned_weights 0.3118, stacking 0.3043, threshold 0.3328, top_k 0.1124 | – | – |
| 3 | – | – | 0.0277 | 0.2041 | – | – | – |
| 4 | – | – | 0.0169 | 0.1568 | – | – | – |
| 5 | – | – | 67.7180 | 0.2729 | – | – | – |
| 6 | – | – | 77.2540 | 0.2594 | – | – | – |
| 7 | – | – | 0.0280 | 0.1982 | – | – | – |
| 8 | – | – | 78.8380 | 0.2812 | – | – | – |
| 9 | – | – | 17.0816 | – | backward_elimination 0.1202, best_party 0.1151, cost_aware 0.1088, diversity_selection 0.1127, dynamic_selection 0.3083, equal_weights 0.3105, exhaustive_selection 0.1131, forward_selection 0.1100, learned_weights 0.2979, stacking 0.3112, threshold 0.3128, top_k 0.1116 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
