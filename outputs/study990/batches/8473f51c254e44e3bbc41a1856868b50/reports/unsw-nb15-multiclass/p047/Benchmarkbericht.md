# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19448 | 0.47616 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19016 | 0.52026 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19324 | 0.47653 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19384 | 0.47786 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25419 | 0.63800 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19324 | 0.47653 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20335 | 0.51654 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19448 | 0.47616 |
| 4 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.14788 | 0.36345 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.15105 | 0.36373 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20240 | 0.51278 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19954 | 0.48499 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20240 | 0.51278 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20240 | 0.51278 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.18775 | 0.52041 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.18481 | 0.43966 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20240 | 0.51278 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20240 | 0.51278 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17815 | 0.43847 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24896 | 0.64175 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20378 | 0.50737 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20378 | 0.50737 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20101 | 0.50779 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.18949 | 0.52142 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17657 | 0.45230 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19973 | 0.50004 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24702 | 0.62504 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19945 | 0.49992 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00855 | -0.00870 |
| 2 | best_party | 6 | paired | -0.01742 | -0.04907 |
| 2 | cost_aware | 6 | paired | -0.00855 | -0.00870 |
| 2 | diversity_selection | 6 | paired | -0.00855 | -0.00870 |
| 2 | dynamic_selection | 6 | paired | -0.02173 | -0.00497 |
| 2 | equal_weights | 6 | paired | -0.01866 | -0.04871 |
| 2 | exhaustive_selection | 6 | paired | -0.00855 | -0.00870 |
| 2 | forward_selection | 6 | paired | -0.00855 | -0.00870 |
| 2 | learned_weights | 6 | paired | -0.01806 | -0.04737 |
| 2 | stacking | 6 | paired | +0.04229 | +0.11277 |
| 2 | threshold | 6 | paired | -0.01866 | -0.04871 |
| 2 | top_k | 6 | paired | -0.00855 | -0.00870 |
| 3 | – | 6 | paired | -0.01742 | -0.04907 |
| 4 | – | 1 | paired | -0.06548 | -0.16228 |
| 5 | – | 9 | paired | -0.06024 | -0.16518 |
| 7 | backward_elimination | 1 | paired | -0.01096 | -0.01295 |
| 7 | best_party | 1 | paired | -0.01381 | -0.04074 |
| 7 | cost_aware | 1 | paired | -0.01096 | -0.01295 |
| 7 | diversity_selection | 1 | paired | -0.01096 | -0.01295 |
| 7 | dynamic_selection | 1 | paired | -0.02561 | -0.00532 |
| 7 | equal_weights | 1 | paired | -0.02855 | -0.08607 |
| 7 | exhaustive_selection | 1 | paired | -0.01096 | -0.01295 |
| 7 | forward_selection | 1 | paired | -0.01096 | -0.01295 |
| 7 | learned_weights | 1 | paired | -0.03521 | -0.08726 |
| 7 | stacking | 1 | paired | +0.03561 | +0.11602 |
| 7 | threshold | 1 | paired | -0.00958 | -0.01836 |
| 7 | top_k | 1 | paired | -0.00958 | -0.01836 |
| 8 | backward_elimination | 9 | paired | -0.01183 | -0.02899 |
| 8 | best_party | 9 | paired | -0.01183 | -0.02899 |
| 8 | cost_aware | 9 | paired | -0.01183 | -0.02899 |
| 8 | diversity_selection | 9 | paired | -0.01028 | -0.02112 |
| 8 | dynamic_selection | 9 | paired | -0.02179 | -0.00749 |
| 8 | equal_weights | 9 | paired | -0.03471 | -0.07661 |
| 8 | exhaustive_selection | 9 | paired | -0.01183 | -0.02899 |
| 8 | forward_selection | 9 | paired | -0.01183 | -0.02899 |
| 8 | learned_weights | 9 | paired | -0.01156 | -0.02888 |
| 8 | stacking | 9 | paired | +0.03573 | +0.09613 |
| 8 | threshold | 9 | paired | -0.01183 | -0.02899 |
| 8 | top_k | 9 | paired | -0.01183 | -0.02899 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02731 | -0.07046 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04771 | -0.12551 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01045 | -0.01688 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.03788 | +0.10831 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02305 | -0.00593 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00993 | -0.01426 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00999 | -0.01868 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01336 | -0.03202 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02161 | -0.05450 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01045 | -0.01688 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01436 | -0.03960 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01045 | -0.01688 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01045 | -0.01688 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3710 | 9.8717 | – | – | – |
| 2 | – | – | 1.3399 | – | backward_elimination 7.8558, best_party 3.7307, cost_aware 7.0447, diversity_selection 6.7248, dynamic_selection 11.5751, equal_weights 10.0181, exhaustive_selection 8.2551, forward_selection 8.4323, learned_weights 10.0455, stacking 11.3676, threshold 10.0511, top_k 6.9643 | 24391680 | – |
| 3 | – | – | 0.0625 | 3.8742 | – | 4866048 | – |
| 4 | – | – | 0.1347 | 4.5550 | – | 3805184 | – |
| 5 | – | – | 0.0775 | 4.0505 | – | 2990080 | – |
| 6 | – | – | 1.0076 | 9.6455 | – | – | – |
| 7 | – | – | 1.7041 | – | backward_elimination 8.2177, best_party 3.1672, cost_aware 7.3050, diversity_selection 6.5493, dynamic_selection 11.5371, equal_weights 10.7691, exhaustive_selection 6.4535, forward_selection 8.1520, learned_weights 10.5197, stacking 9.7853, threshold 6.4672, top_k 7.2943 | 24297472 | – |
| 8 | – | – | 1.5351 | – | backward_elimination 4.1391, best_party 4.2637, cost_aware 3.9713, diversity_selection 7.6465, dynamic_selection 12.0256, equal_weights 12.2785, exhaustive_selection 4.0947, forward_selection 4.1374, learned_weights 11.3264, stacking 11.7813, threshold 3.1865, top_k 3.8884 | 25722880 | – |
| 9 | – | – | 1.0563 | 7.9017 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
