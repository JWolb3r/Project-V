# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71851 | 0.99905 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.73977 | 0.99909 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84767 | 0.99939 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77598 | 0.99917 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80537 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80891 | 0.99926 |
| 6 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78552 | 0.99921 |
| 7 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.77864 | 0.99919 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.83612 | 0.99935 |
| 8 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02157 | -0.00007 |
| 3 | backward_elimination | 4 | paired | -0.02157 | -0.00007 |
| 3 | best_party | 4 | paired | -0.02157 | -0.00007 |
| 3 | cost_aware | 4 | paired | -0.02157 | -0.00007 |
| 3 | diversity_selection | 4 | paired | -0.02157 | -0.00007 |
| 3 | dynamic_selection | 4 | paired | -0.15636 | -0.00042 |
| 3 | equal_weights | 4 | paired | -0.13510 | -0.00039 |
| 3 | exhaustive_selection | 4 | paired | -0.02157 | -0.00007 |
| 3 | forward_selection | 4 | paired | -0.02157 | -0.00007 |
| 3 | learned_weights | 4 | paired | -0.02720 | -0.00009 |
| 3 | stacking | 4 | paired | -0.03292 | -0.00011 |
| 3 | threshold | 4 | paired | -0.02157 | -0.00007 |
| 3 | top_k | 4 | paired | -0.02157 | -0.00007 |
| 5 | backward_elimination | 1 | paired | -0.06596 | -0.00021 |
| 5 | best_party | 1 | paired | -0.06596 | -0.00021 |
| 5 | cost_aware | 1 | paired | -0.06596 | -0.00021 |
| 5 | diversity_selection | 1 | paired | -0.06596 | -0.00021 |
| 5 | dynamic_selection | 1 | paired | -0.09888 | -0.00030 |
| 5 | equal_weights | 1 | paired | -0.06950 | -0.00021 |
| 5 | exhaustive_selection | 1 | paired | -0.06596 | -0.00021 |
| 5 | forward_selection | 1 | paired | -0.06596 | -0.00021 |
| 5 | learned_weights | 1 | paired | -0.07230 | -0.00023 |
| 5 | stacking | 1 | paired | -0.04170 | -0.00014 |
| 5 | threshold | 1 | paired | -0.06596 | -0.00021 |
| 5 | top_k | 1 | paired | -0.06596 | -0.00021 |
| 6 | – | 1 | paired | -0.08935 | -0.00026 |
| 7 | – | 9 | paired | -0.09622 | -0.00028 |
| 8 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 8 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 8 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 8 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 8 | dynamic_selection | 9 | paired | -0.07599 | -0.00023 |
| 8 | equal_weights | 9 | paired | -0.07599 | -0.00023 |
| 8 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 8 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 8 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 8 | threshold | 9 | paired | -0.03875 | -0.00012 |
| 8 | top_k | 9 | paired | -0.03292 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11041 | -0.00032 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03779 | -0.00012 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04209 | -0.00013 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04414 | -0.00014 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04209 | -0.00013 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09353 | -0.00028 |
| linear_svm | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06905 | -0.00020 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2264 | 0.0961 | – | – | – |
| 2 | – | – | 0.0145 | 0.0869 | – | – | – |
| 3 | – | – | 2.2448 | – | backward_elimination 0.0365, best_party 0.0390, cost_aware 0.0357, diversity_selection 0.0351, dynamic_selection 0.1076, equal_weights 0.0991, exhaustive_selection 0.0360, forward_selection 0.0351, learned_weights 0.0973, stacking 0.0966, threshold 0.0338, top_k 0.0338 | – | – |
| 4 | – | – | 1.3806 | 0.0991 | – | – | – |
| 5 | – | – | 2.7027 | – | backward_elimination 0.0352, best_party 0.0340, cost_aware 0.0340, diversity_selection 0.0335, dynamic_selection 0.1049, equal_weights 0.0986, exhaustive_selection 0.0330, forward_selection 0.0340, learned_weights 0.0999, stacking 0.0967, threshold 0.0337, top_k 0.0343 | – | – |
| 6 | – | – | 0.0143 | 0.0824 | – | – | – |
| 7 | – | – | 0.0120 | 0.0753 | – | – | – |
| 8 | – | – | 2.2217 | – | backward_elimination 0.0354, best_party 0.0350, cost_aware 0.0326, diversity_selection 0.0634, dynamic_selection 0.1036, equal_weights 0.0945, exhaustive_selection 0.0354, forward_selection 0.0393, learned_weights 0.0969, stacking 0.1105, threshold 0.0711, top_k 0.0378 | – | – |
| 9 | – | – | 1.4236 | 0.1126 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
