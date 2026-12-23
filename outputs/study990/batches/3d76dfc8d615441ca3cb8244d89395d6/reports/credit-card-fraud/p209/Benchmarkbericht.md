# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 2 | credit-card-fraud | knn | 456 | central | identity / 1 | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62763 | 0.99888 |
| 3 | credit-card-fraud | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73447 | 0.99909 |
| 3 | credit-card-fraud | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88199 | 0.99949 |
| 3 | credit-card-fraud | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 3 | credit-card-fraud | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88332 | 0.99946 |
| 4 | credit-card-fraud | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 5 | credit-card-fraud | knn | 123 | central | identity / 1 | 0.89832 | 0.99954 |
| 6 | credit-card-fraud | knn | 42 | central | identity / 1 | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71851 | 0.99905 |
| 7 | credit-card-fraud | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76450 | 0.99916 |
| 7 | credit-card-fraud | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88877 | 0.99951 |
| 7 | credit-card-fraud | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88004 | 0.99949 |
| 7 | credit-card-fraud | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |
| 8 | credit-card-fraud | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81801 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71028 | 0.99903 |
| 8 | credit-card-fraud | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76450 | 0.99916 |
| 8 | credit-card-fraud | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81514 | 0.99928 |
| 8 | credit-card-fraud | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83019 | 0.99933 |
| 8 | credit-card-fraud | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79888 | 0.99925 |
| 8 | credit-card-fraud | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82125 | 0.99930 |
| 9 | credit-card-fraud | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89358 | 0.99953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01500 | -0.00009 |
| 3 | backward_elimination | 2 | paired | -0.01500 | -0.00009 |
| 3 | best_party | 2 | paired | -0.01500 | -0.00009 |
| 3 | cost_aware | 2 | paired | -0.01500 | -0.00009 |
| 3 | diversity_selection | 2 | paired | -0.01500 | -0.00009 |
| 3 | dynamic_selection | 2 | paired | -0.27070 | -0.00067 |
| 3 | equal_weights | 2 | paired | -0.16386 | -0.00046 |
| 3 | exhaustive_selection | 2 | paired | -0.01500 | -0.00009 |
| 3 | forward_selection | 2 | paired | -0.01500 | -0.00009 |
| 3 | learned_weights | 2 | paired | -0.01500 | -0.00009 |
| 3 | stacking | 2 | paired | -0.01634 | -0.00005 |
| 3 | threshold | 2 | paired | -0.01500 | -0.00009 |
| 3 | top_k | 2 | paired | -0.01500 | -0.00009 |
| 4 | – | 5 | paired | -0.07707 | -0.00025 |
| 7 | backward_elimination | 6 | paired | -0.00474 | -0.00002 |
| 7 | best_party | 6 | paired | -0.00474 | -0.00002 |
| 7 | cost_aware | 6 | paired | -0.00474 | -0.00002 |
| 7 | diversity_selection | 6 | paired | -0.00474 | -0.00002 |
| 7 | dynamic_selection | 6 | paired | -0.17981 | -0.00049 |
| 7 | equal_weights | 6 | paired | -0.13383 | -0.00039 |
| 7 | exhaustive_selection | 6 | paired | -0.00474 | -0.00002 |
| 7 | forward_selection | 6 | paired | -0.00474 | -0.00002 |
| 7 | learned_weights | 6 | paired | -0.00956 | -0.00004 |
| 7 | stacking | 6 | paired | -0.01829 | -0.00005 |
| 7 | threshold | 6 | paired | -0.00474 | -0.00002 |
| 7 | top_k | 6 | paired | -0.00474 | -0.00002 |
| 8 | backward_elimination | 5 | paired | -0.08032 | -0.00025 |
| 8 | best_party | 5 | paired | -0.07707 | -0.00025 |
| 8 | cost_aware | 5 | paired | -0.07707 | -0.00025 |
| 8 | diversity_selection | 5 | paired | -0.07707 | -0.00025 |
| 8 | dynamic_selection | 5 | paired | -0.18804 | -0.00051 |
| 8 | equal_weights | 5 | paired | -0.13383 | -0.00039 |
| 8 | exhaustive_selection | 5 | paired | -0.07707 | -0.00025 |
| 8 | forward_selection | 5 | paired | -0.07707 | -0.00025 |
| 8 | learned_weights | 5 | paired | -0.08319 | -0.00026 |
| 8 | stacking | 5 | paired | -0.06813 | -0.00021 |
| 8 | threshold | 5 | paired | -0.09945 | -0.00030 |
| 8 | top_k | 5 | paired | -0.07707 | -0.00025 |
| 9 | – | 6 | paired | -0.00474 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.21285 | -0.00056 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14384 | -0.00041 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03973 | -0.00013 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03335 | -0.00012 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03592 | -0.00013 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03425 | -0.00011 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03227 | -0.00012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2192 | 4.9158 | – | 7847936 | – |
| 2 | – | – | 0.6481 | 44.9444 | – | – | – |
| 3 | – | – | 5.8104 | – | backward_elimination 3.9075, best_party 4.3049, cost_aware 3.5942, diversity_selection 5.1565, dynamic_selection 29.6000, equal_weights 19.5419, exhaustive_selection 5.4258, forward_selection 5.1843, learned_weights 19.4905, stacking 22.0603, threshold 2.7904, top_k 2.6532 | 9936896 | – |
| 4 | – | – | 0.2112 | 6.2702 | – | 9687040 | – |
| 5 | – | – | 0.5567 | 44.6675 | – | – | – |
| 6 | – | – | 0.5340 | 44.7590 | – | – | – |
| 7 | – | – | 5.2397 | – | backward_elimination 3.0421, best_party 3.4126, cost_aware 3.2005, diversity_selection 3.2890, dynamic_selection 27.8767, equal_weights 20.1632, exhaustive_selection 3.4686, forward_selection 2.9539, learned_weights 33.0633, stacking 46.5421, threshold 7.2076, top_k 8.1080 | 10059776 | – |
| 8 | – | – | 5.6515 | – | backward_elimination 27.2366, best_party 11.2260, cost_aware 6.6000, diversity_selection 10.1830, dynamic_selection 43.5083, equal_weights 43.2510, exhaustive_selection 9.6097, forward_selection 8.4749, learned_weights 45.4733, stacking 43.2172, threshold 28.7336, top_k 6.1355 | 9281536 | – |
| 9 | – | – | 0.2201 | 5.7284 | – | 9392128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
