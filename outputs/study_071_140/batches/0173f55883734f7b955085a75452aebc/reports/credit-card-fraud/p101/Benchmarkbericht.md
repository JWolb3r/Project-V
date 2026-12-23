# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 4 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 5 | credit-card-fraud | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77864 | 0.99919 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71851 | 0.99905 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73977 | 0.99909 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 7 | credit-card-fraud | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.77598 | 0.99917 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80537 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.08935 | -0.00026 |
| 3 | – | 4 | paired | -0.02157 | -0.00007 |
| 5 | – | 9 | paired | -0.09622 | -0.00028 |
| 6 | backward_elimination | 9 | paired | -0.03292 | -0.00011 |
| 6 | best_party | 9 | paired | -0.03292 | -0.00011 |
| 6 | cost_aware | 9 | paired | -0.03292 | -0.00011 |
| 6 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 6 | dynamic_selection | 9 | paired | -0.07599 | -0.00023 |
| 6 | equal_weights | 9 | paired | -0.07599 | -0.00023 |
| 6 | exhaustive_selection | 9 | paired | -0.03292 | -0.00011 |
| 6 | forward_selection | 9 | paired | -0.03292 | -0.00011 |
| 6 | learned_weights | 9 | paired | -0.03292 | -0.00011 |
| 6 | stacking | 9 | paired | -0.03875 | -0.00012 |
| 6 | threshold | 9 | paired | -0.03875 | -0.00012 |
| 6 | top_k | 9 | paired | -0.03292 | -0.00011 |
| 7 | backward_elimination | 4 | paired | -0.02157 | -0.00007 |
| 7 | best_party | 4 | paired | -0.02157 | -0.00007 |
| 7 | cost_aware | 4 | paired | -0.02157 | -0.00007 |
| 7 | diversity_selection | 4 | paired | -0.02157 | -0.00007 |
| 7 | dynamic_selection | 4 | paired | -0.15636 | -0.00042 |
| 7 | equal_weights | 4 | paired | -0.13510 | -0.00039 |
| 7 | exhaustive_selection | 4 | paired | -0.02157 | -0.00007 |
| 7 | forward_selection | 4 | paired | -0.02157 | -0.00007 |
| 7 | learned_weights | 4 | paired | -0.02720 | -0.00009 |
| 7 | stacking | 4 | paired | -0.03292 | -0.00011 |
| 7 | threshold | 4 | paired | -0.02157 | -0.00007 |
| 7 | top_k | 4 | paired | -0.02157 | -0.00007 |
| 8 | backward_elimination | 2 | paired | -0.06596 | -0.00021 |
| 8 | best_party | 2 | paired | -0.06596 | -0.00021 |
| 8 | cost_aware | 2 | paired | -0.06596 | -0.00021 |
| 8 | diversity_selection | 2 | paired | -0.06596 | -0.00021 |
| 8 | dynamic_selection | 2 | paired | -0.09888 | -0.00030 |
| 8 | equal_weights | 2 | paired | -0.06950 | -0.00021 |
| 8 | exhaustive_selection | 2 | paired | -0.06596 | -0.00021 |
| 8 | forward_selection | 2 | paired | -0.06596 | -0.00021 |
| 8 | learned_weights | 2 | paired | -0.07230 | -0.00023 |
| 8 | stacking | 2 | paired | -0.04170 | -0.00014 |
| 8 | threshold | 2 | paired | -0.06596 | -0.00021 |
| 8 | top_k | 2 | paired | -0.06596 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11041 | -0.00032 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03779 | -0.00012 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04414 | -0.00014 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06905 | -0.00020 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04209 | -0.00013 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04015 | -0.00013 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09353 | -0.00028 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04209 | -0.00013 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0154 | 0.0991 | – | – | – |
| 2 | – | – | 1.2155 | 0.0900 | – | – | – |
| 3 | – | – | 0.0116 | 0.0739 | – | – | – |
| 4 | – | – | 1.5123 | 0.1034 | – | – | – |
| 5 | – | – | 0.0121 | 0.0801 | – | – | – |
| 6 | – | – | 2.4661 | – | backward_elimination 0.0378, best_party 0.0350, cost_aware 0.0334, diversity_selection 0.0655, dynamic_selection 0.1047, equal_weights 0.0985, exhaustive_selection 0.0346, forward_selection 0.0358, learned_weights 0.1024, stacking 0.0962, threshold 0.0675, top_k 0.0340 | – | – |
| 7 | – | – | 2.2780 | – | backward_elimination 0.0355, best_party 0.0335, cost_aware 0.0336, diversity_selection 0.0334, dynamic_selection 0.1034, equal_weights 0.0966, exhaustive_selection 0.0333, forward_selection 0.0314, learned_weights 0.0941, stacking 0.0940, threshold 0.0322, top_k 0.0330 | – | – |
| 8 | – | – | 2.1182 | – | backward_elimination 0.0350, best_party 0.0352, cost_aware 0.0336, diversity_selection 0.0336, dynamic_selection 0.1053, equal_weights 0.0969, exhaustive_selection 0.0342, forward_selection 0.0317, learned_weights 0.0976, stacking 0.0948, threshold 0.0325, top_k 0.0337 | – | – |
| 9 | – | – | 1.4679 | 0.1078 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
