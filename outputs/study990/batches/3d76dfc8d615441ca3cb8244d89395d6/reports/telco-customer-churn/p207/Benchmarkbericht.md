# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 3 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65057 | 0.76863 |
| 3 | telco-customer-churn | knn | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 3 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 3 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 3 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60558 | 0.76224 |
| 3 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65057 | 0.76863 |
| 3 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 3 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 3 | telco-customer-churn | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66904 | 0.78141 |
| 3 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69128 | 0.78637 |
| 3 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64830 | 0.77005 |
| 3 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70613 | 0.78566 |
| 4 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58822 | 0.73527 |
| 5 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 6 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63747 | 0.73882 |
| 7 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67716 | 0.75302 |
| 8 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70828 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69149 | 0.77005 |
| 8 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70424 | 0.79418 |
| 8 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71457 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67908 | 0.79560 |
| 8 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70828 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71457 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71457 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71425 | 0.79915 |
| 8 | telco-customer-churn | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71759 | 0.80128 |
| 8 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70828 | 0.79631 |
| 8 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70424 | 0.79418 |
| 9 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64820 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60541 | 0.77218 |
| 9 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64820 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |
| 9 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67352 | 0.78708 |
| 9 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68616 | 0.78708 |
| 9 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66395 | 0.78141 |
| 9 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69902 | 0.78070 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 5 | paired | -0.05788 | -0.00994 |
| 3 | best_party | 5 | paired | -0.00231 | +0.00710 |
| 3 | cost_aware | 5 | paired | -0.00231 | +0.00710 |
| 3 | diversity_selection | 5 | paired | -0.00231 | +0.00710 |
| 3 | dynamic_selection | 5 | paired | -0.10286 | -0.01632 |
| 3 | equal_weights | 5 | paired | -0.05788 | -0.00994 |
| 3 | exhaustive_selection | 5 | paired | -0.00231 | +0.00710 |
| 3 | forward_selection | 5 | paired | -0.00231 | +0.00710 |
| 3 | learned_weights | 5 | paired | -0.03941 | +0.00284 |
| 3 | stacking | 5 | paired | -0.01717 | +0.00781 |
| 3 | threshold | 5 | paired | -0.06014 | -0.00852 |
| 3 | top_k | 5 | paired | -0.00231 | +0.00710 |
| 4 | – | 1 | paired | -0.10757 | -0.02910 |
| 6 | – | 5 | paired | -0.07097 | -0.03974 |
| 7 | – | 2 | paired | -0.02480 | -0.02271 |
| 8 | backward_elimination | 2 | paired | +0.00633 | +0.02058 |
| 8 | best_party | 2 | paired | -0.01046 | -0.00568 |
| 8 | cost_aware | 2 | paired | +0.00228 | +0.01845 |
| 8 | diversity_selection | 2 | paired | +0.01262 | +0.02058 |
| 8 | dynamic_selection | 2 | paired | -0.02287 | +0.01987 |
| 8 | equal_weights | 2 | paired | +0.00633 | +0.02058 |
| 8 | exhaustive_selection | 2 | paired | +0.01262 | +0.02058 |
| 8 | forward_selection | 2 | paired | +0.01262 | +0.02058 |
| 8 | learned_weights | 2 | paired | +0.01230 | +0.02342 |
| 8 | stacking | 2 | paired | +0.01564 | +0.02555 |
| 8 | threshold | 2 | paired | +0.00633 | +0.02058 |
| 8 | top_k | 2 | paired | +0.00228 | +0.01845 |
| 9 | backward_elimination | 1 | paired | -0.04759 | +0.01703 |
| 9 | best_party | 1 | paired | +0.00322 | +0.01632 |
| 9 | cost_aware | 1 | paired | +0.00322 | +0.01632 |
| 9 | diversity_selection | 1 | paired | +0.00322 | +0.01632 |
| 9 | dynamic_selection | 1 | paired | -0.09038 | +0.00781 |
| 9 | equal_weights | 1 | paired | -0.04759 | +0.01703 |
| 9 | exhaustive_selection | 1 | paired | +0.00322 | +0.01632 |
| 9 | forward_selection | 1 | paired | +0.00322 | +0.01632 |
| 9 | learned_weights | 1 | paired | -0.02227 | +0.02271 |
| 9 | stacking | 1 | paired | -0.00963 | +0.02271 |
| 9 | threshold | 1 | paired | -0.03184 | +0.01703 |
| 9 | top_k | 1 | paired | +0.00322 | +0.01632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00107 | +0.01396 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03305 | +0.00923 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06778 | -0.03052 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01646 | +0.01632 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00451 | +0.01467 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00318 | +0.00591 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00451 | +0.01467 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02855 | +0.00970 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00372 | +0.01869 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03305 | +0.00923 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00451 | +0.01467 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07204 | +0.00379 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00107 | +0.01396 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1482 | 0.0604 | – | – | – |
| 2 | – | – | 0.1460 | 0.0841 | – | – | – |
| 3 | – | – | 0.3508 | – | backward_elimination 0.1650, best_party 0.0272, cost_aware 0.0349, diversity_selection 0.0357, dynamic_selection 0.1484, equal_weights 0.1483, exhaustive_selection 0.0246, forward_selection 0.0250, learned_weights 0.1486, stacking 0.2046, threshold 0.1556, top_k 0.0297 | 6377472 | – |
| 4 | – | – | 0.0202 | 0.0560 | – | 32768 | – |
| 5 | – | – | 0.1087 | 0.0614 | – | – | – |
| 6 | – | – | 0.0194 | 0.0573 | – | 24576 | – |
| 7 | – | – | 0.0390 | 0.0613 | – | 106496 | – |
| 8 | – | – | 0.4463 | – | backward_elimination 0.3332, best_party 0.0574, cost_aware 0.1070, diversity_selection 0.2043, dynamic_selection 0.3624, equal_weights 0.3249, exhaustive_selection 0.1742, forward_selection 0.1390, learned_weights 0.2345, stacking 0.3031, threshold 0.2336, top_k 0.0699 | 6279168 | – |
| 9 | – | – | 0.2834 | – | backward_elimination 0.1869, best_party 0.0281, cost_aware 0.0271, diversity_selection 0.0290, dynamic_selection 0.2287, equal_weights 0.3643, exhaustive_selection 0.0744, forward_selection 0.0555, learned_weights 0.2691, stacking 0.3366, threshold 0.1198, top_k 0.0795 | 6660096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
