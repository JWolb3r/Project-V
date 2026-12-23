# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69737 | 0.78495 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69874 | 0.78708 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67704 | 0.79347 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70905 | 0.79844 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71919 | 0.79560 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70957 | 0.79631 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71500 | 0.79489 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71779 | 0.78566 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70573 | 0.77857 |
| 6 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58996 | 0.74024 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61057 | 0.74734 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 7 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66263 | 0.75444 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.04020 | +0.02200 |
| 2 | backward_elimination | 4 | paired | +0.01337 | +0.03336 |
| 2 | best_party | 4 | paired | +0.01337 | +0.03336 |
| 2 | cost_aware | 4 | paired | +0.01337 | +0.03336 |
| 2 | diversity_selection | 4 | paired | +0.01337 | +0.03336 |
| 2 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 2 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 2 | exhaustive_selection | 4 | paired | +0.01337 | +0.03336 |
| 2 | forward_selection | 4 | paired | +0.01337 | +0.03336 |
| 2 | learned_weights | 4 | paired | +0.00501 | +0.03974 |
| 2 | stacking | 4 | paired | +0.00638 | +0.04187 |
| 2 | threshold | 4 | paired | +0.01337 | +0.03336 |
| 2 | top_k | 4 | paired | +0.01337 | +0.03336 |
| 3 | backward_elimination | 9 | paired | +0.04020 | +0.02200 |
| 3 | best_party | 9 | paired | +0.04020 | +0.02200 |
| 3 | cost_aware | 9 | paired | +0.04020 | +0.02200 |
| 3 | diversity_selection | 9 | paired | +0.04020 | +0.02200 |
| 3 | dynamic_selection | 9 | paired | -0.00055 | +0.02981 |
| 3 | equal_weights | 9 | paired | +0.03145 | +0.03478 |
| 3 | exhaustive_selection | 9 | paired | +0.04020 | +0.02200 |
| 3 | forward_selection | 9 | paired | +0.04020 | +0.02200 |
| 3 | learned_weights | 9 | paired | +0.04159 | +0.03194 |
| 3 | stacking | 9 | paired | +0.03198 | +0.03265 |
| 3 | threshold | 9 | paired | +0.03740 | +0.03123 |
| 3 | top_k | 9 | paired | +0.04020 | +0.02200 |
| 5 | – | 4 | paired | +0.01337 | +0.03336 |
| 6 | – | 8 | paired | -0.31781 | -0.07523 |
| 7 | backward_elimination | 8 | paired | -0.07867 | -0.05536 |
| 7 | best_party | 8 | paired | -0.07867 | -0.05536 |
| 7 | cost_aware | 8 | paired | -0.07867 | -0.05536 |
| 7 | diversity_selection | 8 | paired | -0.07867 | -0.05536 |
| 7 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 7 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 7 | exhaustive_selection | 8 | paired | -0.07867 | -0.05536 |
| 7 | forward_selection | 8 | paired | -0.07867 | -0.05536 |
| 7 | learned_weights | 8 | paired | -0.15134 | -0.06955 |
| 7 | stacking | 8 | paired | -0.13073 | -0.06246 |
| 7 | threshold | 8 | paired | -0.07867 | -0.05536 |
| 7 | top_k | 8 | paired | -0.07867 | -0.05536 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03079 | +0.00402 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.19575 | -0.01869 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.18508 | -0.01703 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03491 | +0.00071 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00930 | +0.00308 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00837 | +0.00000 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08808 | -0.00662 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0348 | 0.0472 | – | 20480 | – |
| 2 | – | – | 4.0836 | – | backward_elimination 0.0305, best_party 0.0588, cost_aware 0.0530, diversity_selection 0.0416, dynamic_selection 0.1379, equal_weights 0.0728, exhaustive_selection 0.0350, forward_selection 0.0323, learned_weights 0.0752, stacking 0.0647, threshold 0.0539, top_k 0.0611 | 6713344 | – |
| 3 | – | – | 16.0033 | – | backward_elimination 0.0332, best_party 0.0543, cost_aware 0.0489, diversity_selection 0.0739, dynamic_selection 0.1904, equal_weights 0.1812, exhaustive_selection 0.0638, forward_selection 0.0623, learned_weights 0.1741, stacking 0.1647, threshold 0.1040, top_k 0.0608 | 5582848 | – |
| 4 | – | – | 5.4639 | 0.0322 | – | – | – |
| 5 | – | – | 0.0232 | 0.0354 | – | 40960 | – |
| 6 | – | – | 0.0245 | 0.0353 | – | 110592 | – |
| 7 | – | – | 6.4257 | – | backward_elimination 0.0670, best_party 0.0512, cost_aware 0.0652, diversity_selection 0.0296, dynamic_selection 0.1769, equal_weights 0.1279, exhaustive_selection 0.0145, forward_selection 0.0155, learned_weights 0.0381, stacking 0.0423, threshold 0.0156, top_k 0.0142 | 6410240 | – |
| 8 | – | – | 7.2191 | 0.0595 | – | – | – |
| 9 | – | – | 6.7354 | 0.0342 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
