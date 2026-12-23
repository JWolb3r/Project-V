# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 2 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 2 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 2 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70929 | 0.79276 |
| 2 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70707 | 0.79986 |
| 2 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70929 | 0.79276 |
| 2 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 2 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 2 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71855 | 0.78921 |
| 2 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70929 | 0.79276 |
| 2 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70929 | 0.79276 |
| 2 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71659 | 0.78495 |
| 3 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69472 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65959 | 0.77857 |
| 6 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69472 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 6 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70579 | 0.78282 |
| 6 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68435 | 0.78282 |
| 6 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69472 | 0.78424 |
| 6 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68917 | 0.77147 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70405 | 0.77857 |
| 9 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65537 | 0.77786 |
| 9 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67940 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |
| 9 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.68662 | 0.77005 |
| 9 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67456 | 0.78211 |
| 9 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67940 | 0.78070 |
| 9 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69480 | 0.76863 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.00815 | +0.00639 |
| 2 | best_party | 7 | paired | +0.00815 | +0.00639 |
| 2 | cost_aware | 7 | paired | +0.00815 | +0.00639 |
| 2 | diversity_selection | 7 | paired | +0.00085 | +0.01419 |
| 2 | dynamic_selection | 7 | paired | -0.00137 | +0.02129 |
| 2 | equal_weights | 7 | paired | +0.00085 | +0.01419 |
| 2 | exhaustive_selection | 7 | paired | +0.00815 | +0.00639 |
| 2 | forward_selection | 7 | paired | +0.00815 | +0.00639 |
| 2 | learned_weights | 7 | paired | +0.01011 | +0.01065 |
| 2 | stacking | 7 | paired | +0.00085 | +0.01419 |
| 2 | threshold | 7 | paired | +0.00085 | +0.01419 |
| 2 | top_k | 7 | paired | +0.00815 | +0.00639 |
| 3 | – | 4 | paired | -0.00715 | -0.00710 |
| 5 | – | 1 | paired | -0.00662 | +0.00710 |
| 6 | backward_elimination | 1 | paired | -0.00662 | +0.00710 |
| 6 | best_party | 1 | paired | -0.00662 | +0.00710 |
| 6 | cost_aware | 1 | paired | -0.00662 | +0.00710 |
| 6 | diversity_selection | 1 | paired | -0.00107 | +0.01987 |
| 6 | dynamic_selection | 1 | paired | -0.03621 | +0.01419 |
| 6 | equal_weights | 1 | paired | -0.00107 | +0.01987 |
| 6 | exhaustive_selection | 1 | paired | -0.00662 | +0.00710 |
| 6 | forward_selection | 1 | paired | -0.00662 | +0.00710 |
| 6 | learned_weights | 1 | paired | +0.00999 | +0.01845 |
| 6 | stacking | 1 | paired | -0.01144 | +0.01845 |
| 6 | threshold | 1 | paired | -0.00107 | +0.01987 |
| 6 | top_k | 1 | paired | -0.00662 | +0.00710 |
| 8 | – | 7 | paired | -0.00439 | +0.00000 |
| 9 | backward_elimination | 4 | paired | -0.00715 | -0.00710 |
| 9 | best_party | 4 | paired | -0.00715 | -0.00710 |
| 9 | cost_aware | 4 | paired | -0.00715 | -0.00710 |
| 9 | diversity_selection | 4 | paired | -0.00715 | -0.00710 |
| 9 | dynamic_selection | 4 | paired | -0.04659 | +0.00213 |
| 9 | equal_weights | 4 | paired | -0.02256 | +0.00497 |
| 9 | exhaustive_selection | 4 | paired | -0.00715 | -0.00710 |
| 9 | forward_selection | 4 | paired | -0.00715 | -0.00710 |
| 9 | learned_weights | 4 | paired | -0.01533 | -0.00568 |
| 9 | stacking | 4 | paired | -0.02739 | +0.00639 |
| 9 | threshold | 4 | paired | -0.02256 | +0.00497 |
| 9 | top_k | 4 | paired | -0.00715 | -0.00710 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00605 | +0.00000 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00759 | +0.01301 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00159 | +0.00781 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01266 | +0.01301 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02805 | +0.01254 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00759 | +0.01301 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00187 | +0.00213 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00246 | +0.00899 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0833 | 0.0666 | – | – | – |
| 2 | – | – | 0.0977 | – | backward_elimination 0.1996, best_party 0.0488, cost_aware 0.0464, diversity_selection 0.1362, dynamic_selection 0.1342, equal_weights 0.1353, exhaustive_selection 0.0674, forward_selection 0.0665, learned_weights 0.1383, stacking 0.1330, threshold 0.1373, top_k 0.0624 | 6414336 | – |
| 3 | – | – | 0.0171 | 0.0483 | – | 204800 | – |
| 4 | – | – | 0.0867 | 0.1028 | – | – | – |
| 5 | – | – | 0.0173 | 0.0488 | – | 90112 | – |
| 6 | – | – | 0.0839 | – | backward_elimination 0.0496, best_party 0.0466, cost_aware 0.0500, diversity_selection 0.0977, dynamic_selection 0.0942, equal_weights 0.0901, exhaustive_selection 0.0466, forward_selection 0.0495, learned_weights 0.1019, stacking 0.1411, threshold 0.1334, top_k 0.0652 | 6889472 | – |
| 7 | – | – | 0.0792 | 0.0624 | – | – | – |
| 8 | – | – | 0.0191 | 0.0590 | – | 36864 | – |
| 9 | – | – | 0.0719 | – | backward_elimination 0.0683, best_party 0.0766, cost_aware 0.0663, diversity_selection 0.0483, dynamic_selection 0.0911, equal_weights 0.0996, exhaustive_selection 0.0480, forward_selection 0.0462, learned_weights 0.0988, stacking 0.0894, threshold 0.1476, top_k 0.0832 | 6520832 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
