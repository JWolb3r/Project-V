# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83033 | 0.99930 |
| 4 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79610 | 0.99923 |
| 7 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83026 | 0.99932 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 8 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81385 | 0.99921 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.03875 | -0.00012 |
| 2 | best_party | 9 | paired | -0.03875 | -0.00012 |
| 2 | cost_aware | 9 | paired | -0.03875 | -0.00012 |
| 2 | diversity_selection | 9 | paired | -0.03875 | -0.00012 |
| 2 | dynamic_selection | 9 | paired | -0.03292 | -0.00011 |
| 2 | equal_weights | 9 | paired | -0.03292 | -0.00011 |
| 2 | exhaustive_selection | 9 | paired | -0.03875 | -0.00012 |
| 2 | forward_selection | 9 | paired | -0.03875 | -0.00012 |
| 2 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 2 | stacking | 9 | paired | -0.03292 | -0.00011 |
| 2 | threshold | 9 | paired | -0.03292 | -0.00011 |
| 2 | top_k | 9 | paired | -0.03875 | -0.00012 |
| 3 | backward_elimination | 5 | paired | -0.04454 | -0.00018 |
| 3 | best_party | 5 | paired | -0.04454 | -0.00018 |
| 3 | cost_aware | 5 | paired | -0.04454 | -0.00018 |
| 3 | diversity_selection | 5 | paired | -0.04454 | -0.00018 |
| 3 | dynamic_selection | 5 | paired | -0.07599 | -0.00023 |
| 3 | equal_weights | 5 | paired | -0.07599 | -0.00023 |
| 3 | exhaustive_selection | 5 | paired | -0.04454 | -0.00018 |
| 3 | forward_selection | 5 | paired | -0.04454 | -0.00018 |
| 3 | learned_weights | 5 | paired | -0.03590 | -0.00012 |
| 3 | stacking | 5 | paired | -0.03292 | -0.00011 |
| 3 | threshold | 5 | paired | -0.07599 | -0.00023 |
| 3 | top_k | 5 | paired | -0.04454 | -0.00018 |
| 4 | – | 1 | paired | -0.06102 | -0.00026 |
| 6 | – | 5 | paired | -0.07877 | -0.00025 |
| 7 | – | 9 | paired | -0.04170 | -0.00014 |
| 8 | backward_elimination | 1 | paired | -0.06102 | -0.00026 |
| 8 | best_party | 1 | paired | -0.06102 | -0.00026 |
| 8 | cost_aware | 1 | paired | -0.06102 | -0.00026 |
| 8 | diversity_selection | 1 | paired | -0.06102 | -0.00026 |
| 8 | dynamic_selection | 1 | paired | -0.08261 | -0.00025 |
| 8 | equal_weights | 1 | paired | -0.07230 | -0.00023 |
| 8 | exhaustive_selection | 1 | paired | -0.06102 | -0.00026 |
| 8 | forward_selection | 1 | paired | -0.06102 | -0.00026 |
| 8 | learned_weights | 1 | paired | -0.04460 | -0.00016 |
| 8 | stacking | 1 | paired | -0.05362 | -0.00018 |
| 8 | threshold | 1 | paired | -0.07230 | -0.00023 |
| 8 | top_k | 1 | paired | -0.06102 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03880 | -0.00013 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06041 | -0.00019 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06049 | -0.00022 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03982 | -0.00013 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06041 | -0.00019 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06384 | -0.00019 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04810 | -0.00019 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2565 | 0.0937 | – | – | – |
| 2 | – | – | 1.6133 | – | backward_elimination 0.0360, best_party 0.0413, cost_aware 0.0340, diversity_selection 0.0353, dynamic_selection 0.0735, equal_weights 0.0670, exhaustive_selection 0.0340, forward_selection 0.0356, learned_weights 0.0680, stacking 0.0686, threshold 0.0691, top_k 0.0351 | – | – |
| 3 | – | – | 1.5776 | – | backward_elimination 0.0351, best_party 0.0348, cost_aware 0.0352, diversity_selection 0.0349, dynamic_selection 0.0723, equal_weights 0.0662, exhaustive_selection 0.0349, forward_selection 0.0350, learned_weights 0.0693, stacking 0.0662, threshold 0.0665, top_k 0.0342 | – | – |
| 4 | – | – | 0.0124 | 0.0835 | – | – | – |
| 5 | – | – | 1.2612 | 0.0890 | – | – | – |
| 6 | – | – | 0.0128 | 0.0895 | – | – | – |
| 7 | – | – | 0.0126 | 0.0822 | – | – | – |
| 8 | – | – | 1.5638 | – | backward_elimination 0.0352, best_party 0.0337, cost_aware 0.0337, diversity_selection 0.0350, dynamic_selection 0.0722, equal_weights 0.0663, exhaustive_selection 0.0339, forward_selection 0.0340, learned_weights 0.0710, stacking 0.0699, threshold 0.0724, top_k 0.0498 | – | – |
| 9 | – | – | 1.2603 | 0.0972 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
