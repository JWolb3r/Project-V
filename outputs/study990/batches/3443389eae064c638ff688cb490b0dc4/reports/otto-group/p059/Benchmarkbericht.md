# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 2 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38014 | 0.49709 |
| 2 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 2 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 2 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46975 | 0.63066 |
| 2 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39901 | 0.43439 |
| 2 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 2 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 2 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38921 | 0.47552 |
| 2 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57319 | 0.69207 |
| 2 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39014 | 0.44352 |
| 2 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42855 | 0.48869 |
| 3 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38014 | 0.49709 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34413 | 0.46946 |
| 6 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.35367 | 0.35876 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48143 | 0.62330 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40388 | 0.44134 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39121 | 0.47398 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60420 | 0.70136 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43691 | 0.47940 |
| 8 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39918 | 0.51786 |
| 9 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41254 | 0.45936 |
| 9 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39918 | 0.51786 |
| 9 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39918 | 0.51786 |
| 9 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41872 | 0.47527 |
| 9 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47198 | 0.63534 |
| 9 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39825 | 0.43302 |
| 9 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41872 | 0.47527 |
| 9 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39918 | 0.51786 |
| 9 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39496 | 0.49919 |
| 9 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57611 | 0.69829 |
| 9 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39918 | 0.51786 |
| 9 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41872 | 0.47527 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.10244 | -0.12484 |
| 2 | best_party | 4 | paired | -0.15085 | -0.11644 |
| 2 | cost_aware | 4 | paired | -0.10244 | -0.12484 |
| 2 | diversity_selection | 4 | paired | -0.10244 | -0.12484 |
| 2 | dynamic_selection | 4 | paired | -0.06124 | +0.01713 |
| 2 | equal_weights | 4 | paired | -0.13197 | -0.17914 |
| 2 | exhaustive_selection | 4 | paired | -0.10244 | -0.12484 |
| 2 | forward_selection | 4 | paired | -0.10244 | -0.12484 |
| 2 | learned_weights | 4 | paired | -0.14177 | -0.13801 |
| 2 | stacking | 4 | paired | +0.04221 | +0.07854 |
| 2 | threshold | 4 | paired | -0.14084 | -0.17001 |
| 2 | top_k | 4 | paired | -0.10244 | -0.12484 |
| 3 | – | 4 | paired | -0.15085 | -0.11644 |
| 5 | – | 6 | paired | -0.19419 | -0.14771 |
| 7 | backward_elimination | 6 | paired | -0.10141 | -0.13777 |
| 7 | best_party | 6 | paired | -0.18464 | -0.25840 |
| 7 | cost_aware | 6 | paired | -0.10141 | -0.13777 |
| 7 | diversity_selection | 6 | paired | -0.10141 | -0.13777 |
| 7 | dynamic_selection | 6 | paired | -0.05689 | +0.00614 |
| 7 | equal_weights | 6 | paired | -0.13443 | -0.17582 |
| 7 | exhaustive_selection | 6 | paired | -0.10141 | -0.13777 |
| 7 | forward_selection | 6 | paired | -0.10141 | -0.13777 |
| 7 | learned_weights | 6 | paired | -0.14710 | -0.14318 |
| 7 | stacking | 6 | paired | +0.06588 | +0.08420 |
| 7 | threshold | 6 | paired | -0.10141 | -0.13777 |
| 7 | top_k | 6 | paired | -0.10141 | -0.13777 |
| 8 | – | 1 | paired | -0.13311 | -0.09518 |
| 9 | backward_elimination | 1 | paired | -0.11975 | -0.15368 |
| 9 | best_party | 1 | paired | -0.13311 | -0.09518 |
| 9 | cost_aware | 1 | paired | -0.13311 | -0.09518 |
| 9 | diversity_selection | 1 | paired | -0.11358 | -0.13777 |
| 9 | dynamic_selection | 1 | paired | -0.06031 | +0.02230 |
| 9 | equal_weights | 1 | paired | -0.13404 | -0.18003 |
| 9 | exhaustive_selection | 1 | paired | -0.11358 | -0.13777 |
| 9 | forward_selection | 1 | paired | -0.13311 | -0.09518 |
| 9 | learned_weights | 1 | paired | -0.13733 | -0.11385 |
| 9 | stacking | 1 | paired | +0.04382 | +0.08525 |
| 9 | threshold | 1 | paired | -0.13311 | -0.09518 |
| 9 | top_k | 1 | paired | -0.11358 | -0.13777 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11232 | -0.11926 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11232 | -0.11926 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05064 | +0.08266 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14207 | -0.13168 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12512 | -0.13432 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15620 | -0.15667 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05948 | +0.01519 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.15938 | -0.11977 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10581 | -0.13346 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13348 | -0.17833 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10786 | -0.13876 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5421 | 0.2821 | – | – | – |
| 2 | – | – | 0.7330 | – | backward_elimination 0.2759, best_party 0.0993, cost_aware 0.1991, diversity_selection 0.2002, dynamic_selection 0.3530, equal_weights 0.3568, exhaustive_selection 0.2256, forward_selection 0.2015, learned_weights 0.4192, stacking 0.3894, threshold 0.1950, top_k 0.2603 | 13856768 | – |
| 3 | – | – | 0.0377 | 0.0986 | – | 3706880 | – |
| 4 | – | – | 0.7526 | 0.3496 | – | – | – |
| 5 | – | – | 0.0312 | 0.1370 | – | 1736704 | – |
| 6 | – | – | 0.4544 | 0.3204 | – | – | – |
| 7 | – | – | 0.5939 | – | backward_elimination 0.4372, best_party 0.1198, cost_aware 0.2276, diversity_selection 0.2311, dynamic_selection 0.3808, equal_weights 0.3611, exhaustive_selection 0.2317, forward_selection 0.3301, learned_weights 0.4402, stacking 0.3522, threshold 0.2313, top_k 0.2655 | 11296768 | – |
| 8 | – | – | 0.0258 | 0.1015 | – | 2285568 | – |
| 9 | – | – | 0.7361 | – | backward_elimination 0.2343, best_party 0.0826, cost_aware 0.0907, diversity_selection 0.2363, dynamic_selection 0.3320, equal_weights 0.4123, exhaustive_selection 0.2070, forward_selection 0.0807, learned_weights 0.3200, stacking 0.5436, threshold 0.0937, top_k 0.2402 | 11870208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
