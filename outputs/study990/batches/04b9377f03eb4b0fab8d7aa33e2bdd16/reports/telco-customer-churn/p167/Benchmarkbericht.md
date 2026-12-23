# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69876 | 0.76934 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.69876 | 0.76934 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51079 | 0.75231 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61279 | 0.77644 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70216 | 0.79134 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.70966 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.71543 | 0.79844 |
| 3 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66218 | 0.77218 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66213 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68998 | 0.77573 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66748 | 0.76295 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.66216 | 0.76437 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.68578 | 0.76579 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00237 | +0.03052 |
| 2 | backward_elimination | 9 | paired | +0.03783 | +0.03478 |
| 2 | best_party | 9 | paired | +0.02117 | +0.00568 |
| 2 | cost_aware | 9 | paired | +0.02117 | +0.00568 |
| 2 | diversity_selection | 9 | paired | +0.03783 | +0.03478 |
| 2 | dynamic_selection | 9 | paired | -0.16680 | -0.01136 |
| 2 | equal_weights | 9 | paired | -0.06481 | +0.01278 |
| 2 | exhaustive_selection | 9 | paired | +0.03783 | +0.03478 |
| 2 | forward_selection | 9 | paired | +0.03783 | +0.03478 |
| 2 | learned_weights | 9 | paired | +0.02457 | +0.02768 |
| 2 | stacking | 9 | paired | +0.03207 | +0.03407 |
| 2 | threshold | 9 | paired | +0.03783 | +0.03478 |
| 2 | top_k | 9 | paired | +0.03783 | +0.03478 |
| 3 | – | 9 | paired | -0.25411 | -0.02910 |
| 4 | – | 7 | paired | -0.31781 | -0.07523 |
| 6 | backward_elimination | 5 | paired | -0.00237 | +0.03052 |
| 6 | best_party | 5 | paired | -0.00237 | +0.03052 |
| 6 | cost_aware | 5 | paired | -0.00237 | +0.03052 |
| 6 | diversity_selection | 5 | paired | -0.00237 | +0.03052 |
| 6 | dynamic_selection | 5 | paired | -0.26887 | -0.01065 |
| 6 | equal_weights | 5 | paired | -0.26887 | -0.01065 |
| 6 | exhaustive_selection | 5 | paired | -0.00237 | +0.03052 |
| 6 | forward_selection | 5 | paired | -0.00237 | +0.03052 |
| 6 | learned_weights | 5 | paired | -0.03017 | +0.02697 |
| 6 | stacking | 5 | paired | -0.03023 | +0.03052 |
| 6 | threshold | 5 | paired | -0.00237 | +0.03052 |
| 6 | top_k | 5 | paired | -0.00237 | +0.03052 |
| 8 | backward_elimination | 7 | paired | -0.05552 | -0.04400 |
| 8 | best_party | 7 | paired | -0.05552 | -0.04400 |
| 8 | cost_aware | 7 | paired | -0.05552 | -0.04400 |
| 8 | diversity_selection | 7 | paired | -0.05552 | -0.04400 |
| 8 | dynamic_selection | 7 | paired | -0.31781 | -0.07523 |
| 8 | equal_weights | 7 | paired | -0.31781 | -0.07523 |
| 8 | exhaustive_selection | 7 | paired | -0.05552 | -0.04400 |
| 8 | forward_selection | 7 | paired | -0.05552 | -0.04400 |
| 8 | learned_weights | 7 | paired | -0.07382 | -0.04684 |
| 8 | stacking | 7 | paired | -0.07914 | -0.04542 |
| 8 | threshold | 7 | paired | -0.05552 | -0.04400 |
| 8 | top_k | 7 | paired | -0.05552 | -0.04400 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.21717 | -0.02437 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.25116 | -0.03241 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01224 | -0.00260 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02648 | +0.00260 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.19143 | -0.02460 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01224 | -0.00260 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02577 | +0.00639 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00669 | +0.00710 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0239 | 0.0591 | – | 28672 | – |
| 2 | – | – | 9.7732 | – | backward_elimination 0.1055, best_party 0.0592, cost_aware 0.0450, diversity_selection 0.1074, dynamic_selection 0.1662, equal_weights 0.1722, exhaustive_selection 0.1041, forward_selection 0.0891, learned_weights 0.1380, stacking 0.1568, threshold 0.0291, top_k 0.0300 | 4788224 | – |
| 3 | – | – | 0.0240 | 0.0422 | – | 77824 | – |
| 4 | – | – | 0.0227 | 0.0599 | – | 20480 | – |
| 5 | – | – | 5.5149 | 0.0520 | – | – | – |
| 6 | – | – | 5.3164 | – | backward_elimination 0.0175, best_party 0.0216, cost_aware 0.0175, diversity_selection 0.0202, dynamic_selection 0.0524, equal_weights 0.2041, exhaustive_selection 0.0775, forward_selection 0.0720, learned_weights 0.1578, stacking 0.1877, threshold 0.0648, top_k 0.0528 | 6549504 | – |
| 7 | – | – | 7.0879 | 0.0546 | – | – | – |
| 8 | – | – | 7.2733 | – | backward_elimination 0.0525, best_party 0.0682, cost_aware 0.0611, diversity_selection 0.0558, dynamic_selection 0.1378, equal_weights 0.0753, exhaustive_selection 0.0290, forward_selection 0.0279, learned_weights 0.0762, stacking 0.0764, threshold 0.0208, top_k 0.0192 | 5476352 | – |
| 9 | – | – | 4.7075 | 0.0357 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
