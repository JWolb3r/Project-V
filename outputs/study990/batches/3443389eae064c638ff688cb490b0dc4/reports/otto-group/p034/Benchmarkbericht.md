# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 4 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38747 | 0.39068 |
| 5 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41905 | 0.45362 |
| 5 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.50286 | 0.63098 |
| 5 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41905 | 0.45362 |
| 5 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43783 | 0.50541 |
| 5 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53175 | 0.67623 |
| 5 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 5 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42765 | 0.49200 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41720 | 0.51600 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41720 | 0.51600 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.49380 | 0.61547 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42024 | 0.51931 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.53790 | 0.66354 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41720 | 0.51600 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44141 | 0.47624 |
| 8 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38747 | 0.39068 |
| 8 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48511 | 0.60431 |
| 8 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40507 | 0.49693 |
| 8 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54204 | 0.67114 |
| 8 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 8 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44429 | 0.50081 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.33134 | 0.38801 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | -0.14352 | -0.22285 |
| 5 | backward_elimination | 1 | paired | -0.10465 | -0.12104 |
| 5 | best_party | 1 | paired | -0.10465 | -0.12104 |
| 5 | cost_aware | 1 | paired | -0.10465 | -0.12104 |
| 5 | diversity_selection | 1 | paired | -0.11324 | -0.15942 |
| 5 | dynamic_selection | 1 | paired | -0.02943 | +0.01794 |
| 5 | equal_weights | 1 | paired | -0.11324 | -0.15942 |
| 5 | exhaustive_selection | 1 | paired | -0.10465 | -0.12104 |
| 5 | forward_selection | 1 | paired | -0.10465 | -0.12104 |
| 5 | learned_weights | 1 | paired | -0.09446 | -0.10763 |
| 5 | stacking | 1 | paired | -0.00054 | +0.06319 |
| 5 | threshold | 1 | paired | -0.10465 | -0.12104 |
| 5 | top_k | 1 | paired | -0.10465 | -0.12104 |
| 6 | – | 3 | paired | -0.12112 | -0.10116 |
| 7 | backward_elimination | 3 | paired | -0.09690 | -0.14092 |
| 7 | best_party | 3 | paired | -0.12112 | -0.10116 |
| 7 | cost_aware | 3 | paired | -0.09690 | -0.14092 |
| 7 | diversity_selection | 3 | paired | -0.09690 | -0.14092 |
| 7 | dynamic_selection | 3 | paired | -0.04451 | -0.00170 |
| 7 | equal_weights | 3 | paired | -0.09690 | -0.14092 |
| 7 | exhaustive_selection | 3 | paired | -0.09690 | -0.14092 |
| 7 | forward_selection | 3 | paired | -0.09690 | -0.14092 |
| 7 | learned_weights | 3 | paired | -0.11807 | -0.09785 |
| 7 | stacking | 3 | paired | -0.00042 | +0.04638 |
| 7 | threshold | 3 | paired | -0.12112 | -0.10116 |
| 7 | top_k | 3 | paired | -0.09690 | -0.14092 |
| 8 | backward_elimination | 2 | paired | -0.08670 | -0.11272 |
| 8 | best_party | 2 | paired | -0.14352 | -0.22285 |
| 8 | cost_aware | 2 | paired | -0.08670 | -0.11272 |
| 8 | diversity_selection | 2 | paired | -0.08670 | -0.11272 |
| 8 | dynamic_selection | 2 | paired | -0.04587 | -0.00921 |
| 8 | equal_weights | 2 | paired | -0.08670 | -0.11272 |
| 8 | exhaustive_selection | 2 | paired | -0.08670 | -0.11272 |
| 8 | forward_selection | 2 | paired | -0.08670 | -0.11272 |
| 8 | learned_weights | 2 | paired | -0.12591 | -0.11660 |
| 8 | stacking | 2 | paired | +0.01105 | +0.05761 |
| 8 | threshold | 2 | paired | -0.08670 | -0.11272 |
| 8 | top_k | 2 | paired | -0.08670 | -0.11272 |
| 9 | – | 1 | paired | -0.20096 | -0.22503 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12309 | -0.14835 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10415 | -0.11164 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11281 | -0.10736 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09895 | -0.13769 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09608 | -0.12489 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15520 | -0.18302 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09895 | -0.13769 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00337 | +0.05573 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03994 | +0.00234 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4990 | 0.3838 | – | – | – |
| 2 | – | – | 0.4180 | 0.2698 | – | – | – |
| 3 | – | – | 0.4555 | 0.3037 | – | – | – |
| 4 | – | – | 0.0310 | 0.2038 | – | 4063232 | – |
| 5 | – | – | 0.3503 | – | backward_elimination 0.1400, best_party 0.1875, cost_aware 0.1397, diversity_selection 0.3629, dynamic_selection 0.2840, equal_weights 0.2701, exhaustive_selection 0.1720, forward_selection 0.1285, learned_weights 0.2837, stacking 0.3007, threshold 0.1229, top_k 0.1270 | 11935744 | – |
| 6 | – | – | 0.0378 | 0.1668 | – | 1110016 | – |
| 7 | – | – | 0.4039 | – | backward_elimination 0.3354, best_party 0.1905, cost_aware 0.3305, diversity_selection 0.4098, dynamic_selection 0.2859, equal_weights 0.2929, exhaustive_selection 0.2336, forward_selection 0.3330, learned_weights 0.2483, stacking 0.3478, threshold 0.1639, top_k 0.2887 | 11182080 | – |
| 8 | – | – | 0.3812 | – | backward_elimination 0.3920, best_party 0.1352, cost_aware 0.5250, diversity_selection 0.3905, dynamic_selection 0.4152, equal_weights 0.4774, exhaustive_selection 0.3449, forward_selection 0.3596, learned_weights 0.4035, stacking 0.3155, threshold 0.2694, top_k 0.2926 | 13459456 | – |
| 9 | – | – | 0.0405 | 0.2425 | – | 1359872 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
