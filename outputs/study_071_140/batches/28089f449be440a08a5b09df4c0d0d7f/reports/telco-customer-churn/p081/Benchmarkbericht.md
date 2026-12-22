# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59949 | 0.71327 |
| 3 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70015 | 0.79489 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68540 | 0.77218 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68540 | 0.77218 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70015 | 0.79489 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60787 | 0.77360 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66461 | 0.78495 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68540 | 0.77218 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68540 | 0.77218 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69948 | 0.79134 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72144 | 0.79560 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70015 | 0.79489 |
| 5 | telco-customer-churn | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68540 | 0.77218 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67799 | 0.77999 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62189 | 0.77857 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67193 | 0.78992 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68181 | 0.79063 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69602 | 0.79134 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66935 | 0.78353 |
| 6 | telco-customer-churn | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67046 | 0.75940 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68700 | 0.76011 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62673 | 0.78141 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68100 | 0.79063 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69468 | 0.78921 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71526 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69565 | 0.79773 |
| 7 | telco-customer-churn | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70854 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64111 | 0.74663 |
| 9 | telco-customer-churn | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59838 | 0.76224 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.11035 | -0.07878 |
| 5 | backward_elimination | 1 | paired | -0.00969 | +0.00284 |
| 5 | best_party | 1 | paired | -0.02443 | -0.01987 |
| 5 | cost_aware | 1 | paired | -0.02443 | -0.01987 |
| 5 | diversity_selection | 1 | paired | -0.00969 | +0.00284 |
| 5 | dynamic_selection | 1 | paired | -0.10197 | -0.01845 |
| 5 | equal_weights | 1 | paired | -0.04522 | -0.00710 |
| 5 | exhaustive_selection | 1 | paired | -0.02443 | -0.01987 |
| 5 | forward_selection | 1 | paired | -0.02443 | -0.01987 |
| 5 | learned_weights | 1 | paired | -0.01036 | -0.00071 |
| 5 | stacking | 1 | paired | +0.01160 | +0.00355 |
| 5 | threshold | 1 | paired | -0.00969 | +0.00284 |
| 5 | top_k | 1 | paired | -0.02443 | -0.01987 |
| 6 | backward_elimination | 3 | paired | -0.03958 | -0.03478 |
| 6 | best_party | 3 | paired | -0.03958 | -0.03478 |
| 6 | cost_aware | 3 | paired | -0.03958 | -0.03478 |
| 6 | diversity_selection | 3 | paired | -0.03206 | -0.01419 |
| 6 | dynamic_selection | 3 | paired | -0.08816 | -0.01561 |
| 6 | equal_weights | 3 | paired | -0.03811 | -0.00426 |
| 6 | exhaustive_selection | 3 | paired | -0.03958 | -0.03478 |
| 6 | forward_selection | 3 | paired | -0.03958 | -0.03478 |
| 6 | learned_weights | 3 | paired | -0.02823 | -0.00355 |
| 6 | stacking | 3 | paired | -0.01402 | -0.00284 |
| 6 | threshold | 3 | paired | -0.04069 | -0.01065 |
| 6 | top_k | 3 | paired | -0.03958 | -0.03478 |
| 7 | backward_elimination | 4 | paired | -0.01020 | -0.00923 |
| 7 | best_party | 4 | paired | -0.03174 | -0.04045 |
| 7 | cost_aware | 4 | paired | -0.01020 | -0.00923 |
| 7 | diversity_selection | 4 | paired | -0.01020 | -0.00923 |
| 7 | dynamic_selection | 4 | paired | -0.09200 | -0.01916 |
| 7 | equal_weights | 4 | paired | -0.03773 | -0.00994 |
| 7 | exhaustive_selection | 4 | paired | -0.01020 | -0.00923 |
| 7 | forward_selection | 4 | paired | -0.01020 | -0.00923 |
| 7 | learned_weights | 4 | paired | -0.02405 | -0.01136 |
| 7 | stacking | 4 | paired | -0.00347 | -0.00355 |
| 7 | threshold | 4 | paired | -0.02309 | -0.00284 |
| 7 | top_k | 4 | paired | -0.01020 | -0.00923 |
| 8 | – | 4 | paired | -0.07763 | -0.05394 |
| 9 | – | 3 | paired | -0.11166 | -0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00196 | -0.00095 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01982 | -0.01372 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01731 | -0.00686 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02474 | -0.02129 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02449 | -0.00355 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02474 | -0.02129 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09988 | -0.05489 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02474 | -0.02129 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04036 | -0.00710 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02474 | -0.02129 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09404 | -0.01774 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02088 | -0.00520 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03192 | -0.03170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3150 | 0.0294 | – | – | – |
| 2 | – | – | 0.0192 | 0.0199 | – | – | – |
| 3 | – | – | 0.2427 | 0.0231 | – | – | – |
| 4 | – | – | 0.2365 | 0.0216 | – | – | – |
| 5 | – | – | 0.9121 | – | backward_elimination 0.0435, best_party 0.0167, cost_aware 0.0169, diversity_selection 0.0428, dynamic_selection 0.0719, equal_weights 0.0709, exhaustive_selection 0.0159, forward_selection 0.0158, learned_weights 0.0705, stacking 0.0859, threshold 0.0467, top_k 0.0175 | – | – |
| 6 | – | – | 0.8608 | – | backward_elimination 0.0172, best_party 0.0173, cost_aware 0.0172, diversity_selection 0.0359, dynamic_selection 0.0763, equal_weights 0.0725, exhaustive_selection 0.0169, forward_selection 0.0160, learned_weights 0.0708, stacking 0.0717, threshold 0.0596, top_k 0.0159 | – | – |
| 7 | – | – | 0.8927 | – | backward_elimination 0.0311, best_party 0.0173, cost_aware 0.0372, diversity_selection 0.0331, dynamic_selection 0.0749, equal_weights 0.0741, exhaustive_selection 0.0356, forward_selection 0.0479, learned_weights 0.0927, stacking 0.0909, threshold 0.1209, top_k 0.0481 | – | – |
| 8 | – | – | 0.0206 | 0.0196 | – | – | – |
| 9 | – | – | 0.0095 | 0.0131 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
