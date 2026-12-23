# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43401 | 0.49653 |
| 1 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.38406 | 0.46590 |
| 1 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43805 | 0.53741 |
| 1 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43805 | 0.53741 |
| 1 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46098 | 0.63001 |
| 1 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43401 | 0.49653 |
| 1 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43401 | 0.49653 |
| 1 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43805 | 0.53741 |
| 1 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43747 | 0.51850 |
| 1 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57775 | 0.69053 |
| 1 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43805 | 0.53741 |
| 1 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43401 | 0.49653 |
| 2 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 3 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.40120 | 0.49919 |
| 3 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.46967 | 0.64294 |
| 3 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42670 | 0.50178 |
| 3 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44123 | 0.52165 |
| 3 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.56120 | 0.68633 |
| 3 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.44943 | 0.53499 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31515 | 0.36611 |
| 7 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42921 | 0.49386 |
| 7 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34728 | 0.43229 |
| 7 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43294 | 0.50024 |
| 7 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43294 | 0.50024 |
| 7 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47875 | 0.64084 |
| 7 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42921 | 0.49386 |
| 7 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43294 | 0.50024 |
| 7 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43294 | 0.50024 |
| 7 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42244 | 0.49055 |
| 7 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.57441 | 0.68843 |
| 7 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.42921 | 0.49386 |
| 7 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.43294 | 0.50024 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34728 | 0.43229 |
| 9 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31567 | 0.35181 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.10430 | -0.12064 |
| 1 | best_party | 5 | paired | -0.15425 | -0.15126 |
| 1 | cost_aware | 5 | paired | -0.10027 | -0.07975 |
| 1 | diversity_selection | 5 | paired | -0.10027 | -0.07975 |
| 1 | dynamic_selection | 5 | paired | -0.07734 | +0.01285 |
| 1 | equal_weights | 5 | paired | -0.10430 | -0.12064 |
| 1 | exhaustive_selection | 5 | paired | -0.10430 | -0.12064 |
| 1 | forward_selection | 5 | paired | -0.10027 | -0.07975 |
| 1 | learned_weights | 5 | paired | -0.10084 | -0.09866 |
| 1 | stacking | 5 | paired | +0.03944 | +0.07337 |
| 1 | threshold | 5 | paired | -0.10027 | -0.07975 |
| 1 | top_k | 5 | paired | -0.10430 | -0.12064 |
| 3 | backward_elimination | 4 | paired | -0.08155 | -0.07854 |
| 3 | best_party | 4 | paired | -0.12978 | -0.11433 |
| 3 | cost_aware | 4 | paired | -0.08155 | -0.07854 |
| 3 | diversity_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | dynamic_selection | 4 | paired | -0.06131 | +0.02941 |
| 3 | equal_weights | 4 | paired | -0.10428 | -0.11175 |
| 3 | exhaustive_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | forward_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | learned_weights | 4 | paired | -0.08976 | -0.09187 |
| 3 | stacking | 4 | paired | +0.03022 | +0.07280 |
| 3 | threshold | 4 | paired | -0.08155 | -0.07854 |
| 3 | top_k | 4 | paired | -0.08155 | -0.07854 |
| 6 | – | 4 | paired | -0.21583 | -0.24741 |
| 7 | backward_elimination | 2 | paired | -0.10308 | -0.11918 |
| 7 | best_party | 2 | paired | -0.18501 | -0.18075 |
| 7 | cost_aware | 2 | paired | -0.09935 | -0.11280 |
| 7 | diversity_selection | 2 | paired | -0.09935 | -0.11280 |
| 7 | dynamic_selection | 2 | paired | -0.05354 | +0.02780 |
| 7 | equal_weights | 2 | paired | -0.10308 | -0.11918 |
| 7 | exhaustive_selection | 2 | paired | -0.09935 | -0.11280 |
| 7 | forward_selection | 2 | paired | -0.09935 | -0.11280 |
| 7 | learned_weights | 2 | paired | -0.10985 | -0.12250 |
| 7 | stacking | 2 | paired | +0.04212 | +0.07539 |
| 7 | threshold | 2 | paired | -0.10308 | -0.11918 |
| 7 | top_k | 2 | paired | -0.09935 | -0.11280 |
| 8 | – | 2 | paired | -0.18501 | -0.18075 |
| 9 | – | 5 | paired | -0.22264 | -0.26535 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10389 | -0.11719 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03726 | +0.07385 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09497 | -0.09249 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10015 | -0.10434 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06406 | +0.02335 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15635 | -0.14878 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09507 | -0.10399 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.20783 | -0.23117 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09507 | -0.10399 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09631 | -0.10612 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8191 | – | backward_elimination 0.4495, best_party 0.0587, cost_aware 0.1904, diversity_selection 0.2213, dynamic_selection 0.3315, equal_weights 0.3827, exhaustive_selection 0.3350, forward_selection 0.2014, learned_weights 0.4159, stacking 0.4679, threshold 0.2507, top_k 0.3654 | 12058624 | – |
| 2 | – | – | 0.6680 | 0.4694 | – | – | – |
| 3 | – | – | 1.0818 | – | backward_elimination 0.2193, best_party 0.0667, cost_aware 0.2082, diversity_selection 0.2203, dynamic_selection 0.3888, equal_weights 0.5778, exhaustive_selection 0.2090, forward_selection 0.2000, learned_weights 0.3869, stacking 0.3368, threshold 0.2522, top_k 0.2525 | 13705216 | – |
| 4 | – | – | 0.5560 | 0.3606 | – | – | – |
| 5 | – | – | 0.6518 | 0.3668 | – | – | – |
| 6 | – | – | 0.0307 | 0.1942 | – | 3710976 | – |
| 7 | – | – | 0.7958 | – | backward_elimination 0.3817, best_party 0.0807, cost_aware 0.2597, diversity_selection 0.2898, dynamic_selection 0.3679, equal_weights 0.4337, exhaustive_selection 0.2055, forward_selection 0.2602, learned_weights 0.4249, stacking 0.3450, threshold 0.3794, top_k 0.2094 | 11935744 | – |
| 8 | – | – | 0.0356 | 0.1046 | – | 2183168 | – |
| 9 | – | – | 0.0339 | 0.1279 | – | 1474560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
