# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67004 | 0.67042 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24244 | 0.31961 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67028 | 0.67066 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62322 | 0.62329 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67091 | 0.67131 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24361 | 0.32031 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.67100 | 0.67139 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62045 | 0.62055 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31614 | 0.36673 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66904 | 0.66939 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24445 | 0.32082 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66904 | 0.66939 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61971 | 0.61982 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00116 | +0.00115 |
| 1 | best_party | 3 | paired | +0.00116 | +0.00115 |
| 1 | cost_aware | 3 | paired | +0.00116 | +0.00115 |
| 1 | diversity_selection | 3 | paired | +0.00116 | +0.00115 |
| 1 | dynamic_selection | 3 | paired | +0.04798 | +0.04828 |
| 1 | equal_weights | 3 | paired | -0.37962 | -0.30254 |
| 1 | exhaustive_selection | 3 | paired | +0.00116 | +0.00115 |
| 1 | forward_selection | 3 | paired | +0.00116 | +0.00115 |
| 1 | learned_weights | 3 | paired | +0.00116 | +0.00115 |
| 1 | stacking | 3 | paired | +0.04822 | +0.04852 |
| 1 | threshold | 3 | paired | +0.00116 | +0.00115 |
| 1 | top_k | 3 | paired | +0.00116 | +0.00115 |
| 2 | – | 9 | paired | -0.00128 | -0.00127 |
| 4 | backward_elimination | 9 | paired | -0.00128 | -0.00127 |
| 4 | best_party | 9 | paired | -0.00128 | -0.00127 |
| 4 | cost_aware | 9 | paired | -0.00128 | -0.00127 |
| 4 | diversity_selection | 9 | paired | -0.00128 | -0.00127 |
| 4 | dynamic_selection | 9 | paired | +0.04918 | +0.04949 |
| 4 | equal_weights | 9 | paired | -0.37812 | -0.30150 |
| 4 | exhaustive_selection | 9 | paired | -0.00128 | -0.00127 |
| 4 | forward_selection | 9 | paired | -0.00128 | -0.00127 |
| 4 | learned_weights | 9 | paired | -0.00128 | -0.00127 |
| 4 | stacking | 9 | paired | +0.04926 | +0.04958 |
| 4 | threshold | 9 | paired | -0.00128 | -0.00127 |
| 4 | top_k | 9 | paired | -0.00128 | -0.00127 |
| 5 | – | 8 | paired | -0.00200 | -0.00198 |
| 6 | – | 3 | paired | -0.30592 | -0.25542 |
| 7 | backward_elimination | 8 | paired | -0.00200 | -0.00198 |
| 7 | best_party | 8 | paired | -0.00200 | -0.00198 |
| 7 | cost_aware | 8 | paired | -0.00200 | -0.00198 |
| 7 | diversity_selection | 8 | paired | -0.00200 | -0.00198 |
| 7 | dynamic_selection | 8 | paired | +0.04732 | +0.04759 |
| 7 | equal_weights | 8 | paired | -0.37727 | -0.30098 |
| 7 | exhaustive_selection | 8 | paired | -0.00200 | -0.00198 |
| 7 | forward_selection | 8 | paired | -0.00200 | -0.00198 |
| 7 | learned_weights | 8 | paired | -0.00200 | -0.00198 |
| 7 | stacking | 8 | paired | +0.04732 | +0.04759 |
| 7 | threshold | 8 | paired | -0.00200 | -0.00198 |
| 7 | top_k | 8 | paired | -0.00200 | -0.00198 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.10307 | -0.08622 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04816 | +0.04845 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.37834 | -0.30167 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04827 | +0.04856 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00071 | -0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8662 | – | backward_elimination 2.8514, best_party 1.9215, cost_aware 1.8320, diversity_selection 2.0919, dynamic_selection 4.4294, equal_weights 3.9129, exhaustive_selection 2.5692, forward_selection 1.8826, learned_weights 3.9753, stacking 3.7736, threshold 1.8154, top_k 2.1015 | 25853952 | – |
| 2 | – | – | 0.1210 | 2.2461 | – | 4575232 | – |
| 3 | – | – | 1.7148 | 2.8286 | – | – | – |
| 4 | – | – | 1.0152 | – | backward_elimination 2.0630, best_party 2.1021, cost_aware 2.0923, diversity_selection 1.9539, dynamic_selection 3.6457, equal_weights 3.5881, exhaustive_selection 1.9044, forward_selection 1.7178, learned_weights 3.5704, stacking 3.7590, threshold 2.0974, top_k 2.0522 | 26685440 | – |
| 5 | – | – | 0.0807 | 2.4503 | – | 4308992 | – |
| 6 | – | – | 0.0664 | 2.0245 | – | 4444160 | – |
| 7 | – | – | 0.7741 | – | backward_elimination 1.5747, best_party 1.8887, cost_aware 2.1080, diversity_selection 2.1955, dynamic_selection 3.8388, equal_weights 4.4587, exhaustive_selection 1.8298, forward_selection 2.3796, learned_weights 4.2510, stacking 4.1273, threshold 1.7719, top_k 1.7765 | 25505792 | – |
| 8 | – | – | 0.8756 | 2.6452 | – | – | – |
| 9 | – | – | 1.2761 | 3.0826 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
