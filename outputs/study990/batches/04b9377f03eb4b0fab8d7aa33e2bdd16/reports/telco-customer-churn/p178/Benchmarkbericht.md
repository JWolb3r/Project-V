# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.67260 | 0.74663 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64424 | 0.76650 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.65315 | 0.76863 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64424 | 0.76650 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66442 | 0.75798 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66390 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66455 | 0.77928 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 5 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66558 | 0.77857 |
| 6 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.44553 | 0.73953 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.48856 | 0.74876 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66498 | 0.78921 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.72447 | 0.79702 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62865 | 0.77715 |
| 8 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.68792 | 0.78282 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.25411 | -0.02910 |
| 2 | – | 6 | paired | -0.26887 | -0.01065 |
| 3 | – | 7 | paired | -0.06870 | -0.06317 |
| 4 | backward_elimination | 6 | paired | -0.02794 | +0.01278 |
| 4 | best_party | 6 | paired | -0.02794 | +0.01278 |
| 4 | cost_aware | 6 | paired | -0.02794 | +0.01278 |
| 4 | diversity_selection | 6 | paired | -0.02794 | +0.01278 |
| 4 | dynamic_selection | 6 | paired | -0.26887 | -0.01065 |
| 4 | equal_weights | 6 | paired | -0.26887 | -0.01065 |
| 4 | exhaustive_selection | 6 | paired | -0.02794 | +0.01278 |
| 4 | forward_selection | 6 | paired | -0.02794 | +0.01278 |
| 4 | learned_weights | 6 | paired | -0.04812 | +0.02129 |
| 4 | stacking | 6 | paired | -0.03921 | +0.02342 |
| 4 | threshold | 6 | paired | -0.04812 | +0.02129 |
| 4 | top_k | 6 | paired | -0.02794 | +0.01278 |
| 5 | backward_elimination | 9 | paired | -0.25411 | -0.02910 |
| 5 | best_party | 9 | paired | -0.01202 | +0.01490 |
| 5 | cost_aware | 9 | paired | -0.01202 | +0.01490 |
| 5 | diversity_selection | 9 | paired | -0.01202 | +0.01490 |
| 5 | dynamic_selection | 9 | paired | -0.25411 | -0.02910 |
| 5 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 5 | exhaustive_selection | 9 | paired | -0.01202 | +0.01490 |
| 5 | forward_selection | 9 | paired | -0.01202 | +0.01490 |
| 5 | learned_weights | 9 | paired | -0.01370 | +0.01490 |
| 5 | stacking | 9 | paired | -0.01304 | +0.01561 |
| 5 | threshold | 9 | paired | -0.01202 | +0.01490 |
| 5 | top_k | 9 | paired | -0.01202 | +0.01490 |
| 8 | backward_elimination | 7 | paired | -0.05338 | -0.02697 |
| 8 | best_party | 7 | paired | -0.05338 | -0.02697 |
| 8 | cost_aware | 7 | paired | -0.05338 | -0.02697 |
| 8 | diversity_selection | 7 | paired | -0.05338 | -0.02697 |
| 8 | dynamic_selection | 7 | paired | -0.29577 | -0.07026 |
| 8 | equal_weights | 7 | paired | -0.25274 | -0.06104 |
| 8 | exhaustive_selection | 7 | paired | -0.05338 | -0.02697 |
| 8 | forward_selection | 7 | paired | -0.05338 | -0.02697 |
| 8 | learned_weights | 7 | paired | -0.07632 | -0.02058 |
| 8 | stacking | 7 | paired | -0.01683 | -0.01278 |
| 8 | threshold | 7 | paired | -0.11265 | -0.03265 |
| 8 | top_k | 7 | paired | -0.05338 | -0.02697 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.25857 | -0.03359 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.19723 | -0.03430 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05760 | +0.00118 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02303 | +0.00875 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04605 | +0.00520 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.27292 | -0.03667 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.11181 | -0.01443 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03111 | +0.00024 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0223 | 0.0144 | – | 16384 | – |
| 2 | – | – | 0.0154 | 0.0154 | – | 40960 | – |
| 3 | – | – | 0.0159 | 0.0166 | – | 176128 | – |
| 4 | – | – | 8.6754 | – | backward_elimination 0.0171, best_party 0.0177, cost_aware 0.0213, diversity_selection 0.0121, dynamic_selection 0.0611, equal_weights 0.0527, exhaustive_selection 0.0100, forward_selection 0.0137, learned_weights 0.0455, stacking 0.0429, threshold 0.0180, top_k 0.0099 | 6705152 | – |
| 5 | – | – | 4.8954 | – | backward_elimination 0.0110, best_party 0.0155, cost_aware 0.0091, diversity_selection 0.0227, dynamic_selection 0.1071, equal_weights 0.0893, exhaustive_selection 0.0190, forward_selection 0.0293, learned_weights 0.1196, stacking 0.1017, threshold 0.0246, top_k 0.0275 | 5005312 | – |
| 6 | – | – | 5.4321 | 0.0580 | – | – | – |
| 7 | – | – | 5.8468 | 0.0351 | – | – | – |
| 8 | – | – | 12.1073 | – | backward_elimination 0.0207, best_party 0.0180, cost_aware 0.0193, diversity_selection 0.0186, dynamic_selection 0.0784, equal_weights 0.0803, exhaustive_selection 0.0177, forward_selection 0.0176, learned_weights 0.0689, stacking 0.0775, threshold 0.0550, top_k 0.0176 | 6443008 | – |
| 9 | – | – | 4.8762 | 0.0696 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
