# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67799 | 0.77999 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67998 | 0.78211 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 1 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52845 | 0.75656 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56522 | 0.76579 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68905 | 0.78779 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69805 | 0.79418 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.70621 | 0.78637 |
| 6 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.68662 | 0.78070 |
| 7 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00574 | +0.03549 |
| 1 | best_party | 3 | paired | -0.00574 | +0.03549 |
| 1 | cost_aware | 3 | paired | -0.00574 | +0.03549 |
| 1 | diversity_selection | 3 | paired | -0.00574 | +0.03549 |
| 1 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 1 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 1 | exhaustive_selection | 3 | paired | -0.00574 | +0.03549 |
| 1 | forward_selection | 3 | paired | -0.00574 | +0.03549 |
| 1 | learned_weights | 3 | paired | -0.01437 | +0.03478 |
| 1 | stacking | 3 | paired | -0.01238 | +0.03691 |
| 1 | threshold | 3 | paired | -0.00574 | +0.03549 |
| 1 | top_k | 3 | paired | -0.00574 | +0.03549 |
| 2 | backward_elimination | 9 | paired | +0.02862 | +0.02271 |
| 2 | best_party | 9 | paired | +0.02862 | +0.02271 |
| 2 | cost_aware | 9 | paired | +0.02862 | +0.02271 |
| 2 | diversity_selection | 9 | paired | +0.02862 | +0.02271 |
| 2 | dynamic_selection | 9 | paired | -0.14915 | -0.00710 |
| 2 | equal_weights | 9 | paired | -0.11238 | +0.00213 |
| 2 | exhaustive_selection | 9 | paired | +0.02862 | +0.02271 |
| 2 | forward_selection | 9 | paired | +0.02862 | +0.02271 |
| 2 | learned_weights | 9 | paired | +0.01145 | +0.02413 |
| 2 | stacking | 9 | paired | +0.02046 | +0.03052 |
| 2 | threshold | 9 | paired | +0.02862 | +0.02271 |
| 2 | top_k | 9 | paired | +0.02862 | +0.02271 |
| 4 | backward_elimination | 8 | paired | -0.31781 | -0.07523 |
| 4 | best_party | 8 | paired | -0.31781 | -0.07523 |
| 4 | cost_aware | 8 | paired | -0.31781 | -0.07523 |
| 4 | diversity_selection | 8 | paired | -0.31781 | -0.07523 |
| 4 | dynamic_selection | 8 | paired | -0.31781 | -0.07523 |
| 4 | equal_weights | 8 | paired | -0.31781 | -0.07523 |
| 4 | exhaustive_selection | 8 | paired | -0.31781 | -0.07523 |
| 4 | forward_selection | 8 | paired | -0.31781 | -0.07523 |
| 4 | learned_weights | 8 | paired | -0.31781 | -0.07523 |
| 4 | stacking | 8 | paired | -0.31781 | -0.07523 |
| 4 | threshold | 8 | paired | -0.31781 | -0.07523 |
| 4 | top_k | 8 | paired | -0.31781 | -0.07523 |
| 5 | – | 9 | paired | +0.02862 | +0.02271 |
| 6 | – | 3 | paired | -0.00574 | +0.03549 |
| 7 | – | 8 | paired | -0.31781 | -0.07523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10325 | -0.00260 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23302 | -0.02792 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24528 | -0.03099 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10691 | -0.00544 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09831 | -0.00568 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0478 | – | backward_elimination 0.0290, best_party 0.0238, cost_aware 0.0249, diversity_selection 0.0271, dynamic_selection 0.1168, equal_weights 0.1341, exhaustive_selection 0.0447, forward_selection 0.0340, learned_weights 0.1287, stacking 0.1408, threshold 0.0486, top_k 0.0182 | 6647808 | – |
| 2 | – | – | 9.6394 | – | backward_elimination 0.0138, best_party 0.0119, cost_aware 0.0173, diversity_selection 0.0226, dynamic_selection 0.0454, equal_weights 0.0444, exhaustive_selection 0.0373, forward_selection 0.0374, learned_weights 0.1268, stacking 0.1156, threshold 0.0577, top_k 0.0392 | 5984256 | – |
| 3 | – | – | 6.3293 | 0.1098 | – | – | – |
| 4 | – | – | 0.4269 | – | backward_elimination 0.0427, best_party 0.0248, cost_aware 0.0356, diversity_selection 0.0225, dynamic_selection 0.0665, equal_weights 0.0524, exhaustive_selection 0.0276, forward_selection 0.0242, learned_weights 0.0766, stacking 0.0549, threshold 0.1050, top_k 0.0527 | 6344704 | – |
| 5 | – | – | 0.0218 | 0.0299 | – | 16384 | – |
| 6 | – | – | 0.0317 | 0.0274 | – | 258048 | – |
| 7 | – | – | 0.0309 | 0.0331 | – | 16384 | – |
| 8 | – | – | 7.1467 | 0.0552 | – | – | – |
| 9 | – | – | 6.5116 | 0.0607 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
