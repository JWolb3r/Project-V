# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44320 | 0.73385 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45645 | 0.73243 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58864 | 0.72392 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70068 | 0.77928 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70068 | 0.77928 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57227 | 0.76508 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63875 | 0.77999 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70751 | 0.79418 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69597 | 0.79276 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70779 | 0.78992 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63995 | 0.76579 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64641 | 0.76011 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 7 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64995 | 0.75586 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.31781 | -0.07523 |
| 2 | – | 9 | paired | -0.25411 | -0.02910 |
| 3 | backward_elimination | 8 | paired | -0.15266 | -0.08588 |
| 3 | best_party | 8 | paired | -0.15266 | -0.08588 |
| 3 | cost_aware | 8 | paired | -0.15266 | -0.08588 |
| 3 | diversity_selection | 8 | paired | -0.15266 | -0.08588 |
| 3 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 3 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 3 | exhaustive_selection | 8 | paired | -0.15266 | -0.08588 |
| 3 | forward_selection | 8 | paired | -0.15266 | -0.08588 |
| 3 | learned_weights | 8 | paired | -0.29810 | -0.07594 |
| 3 | stacking | 8 | paired | -0.28485 | -0.07736 |
| 3 | threshold | 8 | paired | -0.15266 | -0.08588 |
| 3 | top_k | 8 | paired | -0.15266 | -0.08588 |
| 5 | – | 4 | paired | -0.04241 | +0.01065 |
| 6 | backward_elimination | 9 | paired | +0.03020 | +0.02626 |
| 6 | best_party | 9 | paired | +0.02309 | +0.01561 |
| 6 | cost_aware | 9 | paired | +0.02309 | +0.01561 |
| 6 | diversity_selection | 9 | paired | +0.03020 | +0.02626 |
| 6 | dynamic_selection | 9 | paired | -0.10532 | +0.00142 |
| 6 | equal_weights | 9 | paired | -0.03884 | +0.01632 |
| 6 | exhaustive_selection | 9 | paired | +0.03020 | +0.02626 |
| 6 | forward_selection | 9 | paired | +0.03020 | +0.02626 |
| 6 | learned_weights | 9 | paired | +0.02991 | +0.03052 |
| 6 | stacking | 9 | paired | +0.01838 | +0.02910 |
| 6 | threshold | 9 | paired | +0.03020 | +0.02626 |
| 6 | top_k | 9 | paired | +0.03020 | +0.02626 |
| 7 | backward_elimination | 4 | paired | -0.04241 | +0.01065 |
| 7 | best_party | 4 | paired | -0.04241 | +0.01065 |
| 7 | cost_aware | 4 | paired | -0.04241 | +0.01065 |
| 7 | diversity_selection | 4 | paired | -0.04241 | +0.01065 |
| 7 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 7 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 7 | exhaustive_selection | 4 | paired | -0.04241 | +0.01065 |
| 7 | forward_selection | 4 | paired | -0.04241 | +0.01065 |
| 7 | learned_weights | 4 | paired | -0.05241 | +0.02058 |
| 7 | stacking | 4 | paired | -0.04595 | +0.01490 |
| 7 | threshold | 4 | paired | -0.04241 | +0.01065 |
| 7 | top_k | 4 | paired | -0.04241 | +0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20478 | -0.03123 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05733 | -0.01987 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05733 | -0.01987 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10686 | -0.00828 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10414 | -0.01112 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.23067 | -0.02815 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05496 | -0.01632 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20851 | -0.02318 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0165 | 0.0186 | – | 20480 | – |
| 2 | – | – | 0.0161 | 0.0316 | – | 53248 | – |
| 3 | – | – | 3.9471 | – | backward_elimination 0.0422, best_party 0.0614, cost_aware 0.0388, diversity_selection 0.0335, dynamic_selection 0.0941, equal_weights 0.0879, exhaustive_selection 0.0190, forward_selection 0.0199, learned_weights 0.0509, stacking 0.0510, threshold 0.0177, top_k 0.0346 | 5066752 | – |
| 4 | – | – | 4.4361 | 0.0326 | – | – | – |
| 5 | – | – | 0.0316 | 0.0358 | – | 192512 | – |
| 6 | – | – | 8.3745 | – | backward_elimination 0.0938, best_party 0.0488, cost_aware 0.0453, diversity_selection 0.0944, dynamic_selection 0.1287, equal_weights 0.1228, exhaustive_selection 0.0589, forward_selection 0.0578, learned_weights 0.0840, stacking 0.1651, threshold 0.0998, top_k 0.0975 | 4694016 | – |
| 7 | – | – | 4.8281 | – | backward_elimination 0.0458, best_party 0.0281, cost_aware 0.0338, diversity_selection 0.0259, dynamic_selection 0.0755, equal_weights 0.0665, exhaustive_selection 0.0269, forward_selection 0.0289, learned_weights 0.0694, stacking 0.0720, threshold 0.0292, top_k 0.0287 | 6479872 | – |
| 8 | – | – | 4.8865 | 0.0682 | – | – | – |
| 9 | – | – | 5.3196 | 0.0406 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
