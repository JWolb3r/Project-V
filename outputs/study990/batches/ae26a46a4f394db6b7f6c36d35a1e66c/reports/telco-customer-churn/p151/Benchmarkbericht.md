# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63683 | 0.76437 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67660 | 0.77218 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67225 | 0.77218 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 1 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42915 | 0.73598 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63215 | 0.76792 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65136 | 0.75656 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63952 | 0.75515 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 3 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68472 | 0.76011 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69372 | 0.76153 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.01612 | -0.00213 |
| 1 | best_party | 9 | paired | +0.01612 | -0.00213 |
| 1 | cost_aware | 9 | paired | +0.01612 | -0.00213 |
| 1 | diversity_selection | 9 | paired | +0.01612 | -0.00213 |
| 1 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 1 | equal_weights | 9 | paired | -0.04077 | +0.00071 |
| 1 | exhaustive_selection | 9 | paired | +0.01612 | -0.00213 |
| 1 | forward_selection | 9 | paired | +0.01612 | -0.00213 |
| 1 | learned_weights | 9 | paired | -0.00100 | +0.00852 |
| 1 | stacking | 9 | paired | -0.00534 | +0.00852 |
| 1 | threshold | 9 | paired | +0.01612 | -0.00213 |
| 1 | top_k | 9 | paired | +0.01612 | -0.00213 |
| 2 | backward_elimination | 7 | paired | -0.05658 | -0.04968 |
| 2 | best_party | 7 | paired | -0.05658 | -0.04968 |
| 2 | cost_aware | 7 | paired | -0.05658 | -0.04968 |
| 2 | diversity_selection | 7 | paired | -0.05658 | -0.04968 |
| 2 | dynamic_selection | 7 | paired | -0.31215 | -0.07381 |
| 2 | equal_weights | 7 | paired | -0.10915 | -0.04187 |
| 2 | exhaustive_selection | 7 | paired | -0.05658 | -0.04968 |
| 2 | forward_selection | 7 | paired | -0.05658 | -0.04968 |
| 2 | learned_weights | 7 | paired | -0.08994 | -0.05323 |
| 2 | stacking | 7 | paired | -0.10179 | -0.05465 |
| 2 | threshold | 7 | paired | -0.05658 | -0.04968 |
| 2 | top_k | 7 | paired | -0.05658 | -0.04968 |
| 3 | – | 4 | paired | -0.26887 | -0.01065 |
| 5 | backward_elimination | 4 | paired | -0.26887 | -0.01065 |
| 5 | best_party | 4 | paired | -0.26887 | -0.01065 |
| 5 | cost_aware | 4 | paired | -0.26887 | -0.01065 |
| 5 | diversity_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 5 | exhaustive_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | forward_selection | 4 | paired | -0.26887 | -0.01065 |
| 5 | learned_weights | 4 | paired | -0.26887 | -0.01065 |
| 5 | stacking | 4 | paired | -0.26887 | -0.01065 |
| 5 | threshold | 4 | paired | -0.26887 | -0.01065 |
| 5 | top_k | 4 | paired | -0.26887 | -0.01065 |
| 6 | – | 7 | paired | -0.05658 | -0.04968 |
| 8 | – | 9 | paired | +0.01612 | -0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13960 | -0.01727 |
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12533 | -0.01893 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.27838 | -0.03785 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11994 | -0.01845 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10311 | -0.02082 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.7759 | – | backward_elimination 0.0671, best_party 0.0662, cost_aware 0.0527, diversity_selection 0.0753, dynamic_selection 0.0836, equal_weights 0.1270, exhaustive_selection 0.0596, forward_selection 0.0388, learned_weights 0.0699, stacking 0.0702, threshold 0.0369, top_k 0.0405 | 5558272 | – |
| 2 | – | – | 7.4607 | – | backward_elimination 0.0606, best_party 0.0203, cost_aware 0.0342, diversity_selection 0.0256, dynamic_selection 0.1011, equal_weights 0.1218, exhaustive_selection 0.0388, forward_selection 0.0412, learned_weights 0.0975, stacking 0.0828, threshold 0.0509, top_k 0.0333 | 5738496 | – |
| 3 | – | – | 0.0697 | 0.0541 | – | 167936 | – |
| 4 | – | – | 5.9532 | 0.1003 | – | – | – |
| 5 | – | – | 0.6019 | – | backward_elimination 0.0435, best_party 0.0384, cost_aware 0.0725, diversity_selection 0.0245, dynamic_selection 0.1247, equal_weights 0.0930, exhaustive_selection 0.0228, forward_selection 0.0253, learned_weights 0.0833, stacking 0.0738, threshold 0.0826, top_k 0.0252 | 6369280 | – |
| 6 | – | – | 0.0993 | 0.0640 | – | 20480 | – |
| 7 | – | – | 8.0189 | 0.1069 | – | – | – |
| 8 | – | – | 0.0613 | 0.0638 | – | 217088 | – |
| 9 | – | – | 6.2023 | 0.0636 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
