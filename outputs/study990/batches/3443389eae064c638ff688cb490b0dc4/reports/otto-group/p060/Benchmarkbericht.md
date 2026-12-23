# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41254 | 0.45936 |
| 2 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39918 | 0.51786 |
| 2 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39918 | 0.51786 |
| 2 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41872 | 0.47527 |
| 2 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47198 | 0.63534 |
| 2 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39825 | 0.43302 |
| 2 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41872 | 0.47527 |
| 2 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39918 | 0.51786 |
| 2 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39496 | 0.49919 |
| 2 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57611 | 0.69829 |
| 2 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39918 | 0.51786 |
| 2 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41872 | 0.47527 |
| 3 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 4 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38014 | 0.49709 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.35367 | 0.35876 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48143 | 0.62330 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40388 | 0.44134 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39121 | 0.47398 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60420 | 0.70136 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.34413 | 0.46946 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38014 | 0.49709 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46975 | 0.63066 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39901 | 0.43439 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.38921 | 0.47552 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57319 | 0.69207 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39014 | 0.44352 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42855 | 0.48869 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39918 | 0.51786 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.11975 | -0.15368 |
| 2 | best_party | 1 | paired | -0.13311 | -0.09518 |
| 2 | cost_aware | 1 | paired | -0.13311 | -0.09518 |
| 2 | diversity_selection | 1 | paired | -0.11358 | -0.13777 |
| 2 | dynamic_selection | 1 | paired | -0.06031 | +0.02230 |
| 2 | equal_weights | 1 | paired | -0.13404 | -0.18003 |
| 2 | exhaustive_selection | 1 | paired | -0.11358 | -0.13777 |
| 2 | forward_selection | 1 | paired | -0.13311 | -0.09518 |
| 2 | learned_weights | 1 | paired | -0.13733 | -0.11385 |
| 2 | stacking | 1 | paired | +0.04382 | +0.08525 |
| 2 | threshold | 1 | paired | -0.13311 | -0.09518 |
| 2 | top_k | 1 | paired | -0.11358 | -0.13777 |
| 4 | – | 3 | paired | -0.15085 | -0.11644 |
| 6 | backward_elimination | 5 | paired | -0.10141 | -0.13777 |
| 6 | best_party | 5 | paired | -0.18464 | -0.25840 |
| 6 | cost_aware | 5 | paired | -0.10141 | -0.13777 |
| 6 | diversity_selection | 5 | paired | -0.10141 | -0.13777 |
| 6 | dynamic_selection | 5 | paired | -0.05689 | +0.00614 |
| 6 | equal_weights | 5 | paired | -0.13443 | -0.17582 |
| 6 | exhaustive_selection | 5 | paired | -0.10141 | -0.13777 |
| 6 | forward_selection | 5 | paired | -0.10141 | -0.13777 |
| 6 | learned_weights | 5 | paired | -0.14710 | -0.14318 |
| 6 | stacking | 5 | paired | +0.06588 | +0.08420 |
| 6 | threshold | 5 | paired | -0.10141 | -0.13777 |
| 6 | top_k | 5 | paired | -0.10141 | -0.13777 |
| 7 | – | 5 | paired | -0.19419 | -0.14771 |
| 8 | backward_elimination | 3 | paired | -0.10244 | -0.12484 |
| 8 | best_party | 3 | paired | -0.15085 | -0.11644 |
| 8 | cost_aware | 3 | paired | -0.10244 | -0.12484 |
| 8 | diversity_selection | 3 | paired | -0.10244 | -0.12484 |
| 8 | dynamic_selection | 3 | paired | -0.06124 | +0.01713 |
| 8 | equal_weights | 3 | paired | -0.13197 | -0.17914 |
| 8 | exhaustive_selection | 3 | paired | -0.10244 | -0.12484 |
| 8 | forward_selection | 3 | paired | -0.10244 | -0.12484 |
| 8 | learned_weights | 3 | paired | -0.14177 | -0.13801 |
| 8 | stacking | 3 | paired | +0.04221 | +0.07854 |
| 8 | threshold | 3 | paired | -0.14084 | -0.17001 |
| 8 | top_k | 3 | paired | -0.10244 | -0.12484 |
| 9 | – | 1 | paired | -0.13311 | -0.09518 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12512 | -0.13432 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13348 | -0.17833 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05948 | +0.01519 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.05064 | +0.08266 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15938 | -0.11977 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10786 | -0.13876 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15620 | -0.15667 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.14207 | -0.13168 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11232 | -0.11926 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.11232 | -0.11926 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5637 | 0.4393 | – | – | – |
| 2 | – | – | 0.7034 | – | backward_elimination 0.2916, best_party 0.0891, cost_aware 0.0624, diversity_selection 0.2556, dynamic_selection 0.3525, equal_weights 0.3591, exhaustive_selection 0.2182, forward_selection 0.0696, learned_weights 0.4371, stacking 0.3431, threshold 0.0635, top_k 0.1927 | 12210176 | – |
| 3 | – | – | 0.5855 | 0.3561 | – | – | – |
| 4 | – | – | 0.0385 | 0.1238 | – | 3813376 | – |
| 5 | – | – | 0.5645 | 0.5889 | – | – | – |
| 6 | – | – | 0.7971 | – | backward_elimination 0.1824, best_party 0.0745, cost_aware 0.2643, diversity_selection 0.2745, dynamic_selection 0.4223, equal_weights 0.3664, exhaustive_selection 0.2014, forward_selection 0.2018, learned_weights 0.3106, stacking 0.3319, threshold 0.2085, top_k 0.2018 | 10936320 | – |
| 7 | – | – | 0.0362 | 0.1598 | – | 2105344 | – |
| 8 | – | – | 0.8604 | – | backward_elimination 0.1907, best_party 0.0670, cost_aware 0.1739, diversity_selection 0.1984, dynamic_selection 0.3522, equal_weights 0.3674, exhaustive_selection 0.1993, forward_selection 0.2007, learned_weights 0.3569, stacking 0.3134, threshold 0.1291, top_k 0.1917 | 13811712 | – |
| 9 | – | – | 0.0478 | 0.1387 | – | 1208320 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
