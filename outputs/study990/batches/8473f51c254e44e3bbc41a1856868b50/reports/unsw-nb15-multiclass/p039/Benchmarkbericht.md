# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20680 | 0.50459 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20680 | 0.50459 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19094 | 0.51272 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20686 | 0.50478 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24861 | 0.63415 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19995 | 0.51351 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19487 | 0.51776 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19487 | 0.51776 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.17517 | 0.48020 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19487 | 0.51776 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25239 | 0.63412 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19487 | 0.51776 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20010 | 0.51998 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19487 | 0.51776 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.17520 | 0.42787 |
| 7 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.18045 | 0.44650 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.17520 | 0.42787 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.19369 | 0.51128 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.18254 | 0.43351 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24554 | 0.63777 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.20778 | 0.51528 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01341 | -0.01222 |
| 2 | best_party | 1 | paired | -0.00656 | -0.02114 |
| 2 | cost_aware | 1 | paired | -0.00656 | -0.02114 |
| 2 | diversity_selection | 1 | paired | -0.01341 | -0.01222 |
| 2 | dynamic_selection | 1 | paired | -0.02242 | -0.01301 |
| 2 | equal_weights | 1 | paired | -0.01341 | -0.01222 |
| 2 | exhaustive_selection | 1 | paired | -0.01341 | -0.01222 |
| 2 | forward_selection | 1 | paired | -0.01341 | -0.01222 |
| 2 | learned_weights | 1 | paired | -0.00649 | -0.02095 |
| 2 | stacking | 1 | paired | +0.03525 | +0.10842 |
| 2 | threshold | 1 | paired | -0.01341 | -0.01222 |
| 2 | top_k | 1 | paired | -0.01341 | -0.01222 |
| 4 | backward_elimination | 9 | paired | -0.01118 | -0.00893 |
| 4 | best_party | 9 | paired | -0.01642 | -0.01115 |
| 4 | cost_aware | 9 | paired | -0.01642 | -0.01115 |
| 4 | diversity_selection | 9 | paired | -0.01118 | -0.00893 |
| 4 | dynamic_selection | 9 | paired | -0.03612 | -0.04871 |
| 4 | equal_weights | 9 | paired | -0.01118 | -0.00893 |
| 4 | exhaustive_selection | 9 | paired | -0.01118 | -0.00893 |
| 4 | forward_selection | 9 | paired | -0.01118 | -0.00893 |
| 4 | learned_weights | 9 | paired | -0.01642 | -0.01116 |
| 4 | stacking | 9 | paired | +0.04110 | +0.10521 |
| 4 | threshold | 9 | paired | -0.01642 | -0.01115 |
| 4 | top_k | 9 | paired | -0.01118 | -0.00893 |
| 5 | – | 9 | paired | -0.01642 | -0.01115 |
| 6 | – | 3 | paired | -0.03669 | -0.09736 |
| 7 | – | 1 | paired | -0.03291 | -0.07923 |
| 8 | backward_elimination | 3 | paired | -0.00412 | -0.00995 |
| 8 | best_party | 3 | paired | -0.03669 | -0.09736 |
| 8 | cost_aware | 3 | paired | -0.00412 | -0.00995 |
| 8 | diversity_selection | 3 | paired | -0.00412 | -0.00995 |
| 8 | dynamic_selection | 3 | paired | -0.01821 | -0.01396 |
| 8 | equal_weights | 3 | paired | -0.00412 | -0.00995 |
| 8 | exhaustive_selection | 3 | paired | -0.00412 | -0.00995 |
| 8 | forward_selection | 3 | paired | -0.00412 | -0.00995 |
| 8 | learned_weights | 3 | paired | -0.02936 | -0.09172 |
| 8 | stacking | 3 | paired | +0.03364 | +0.11254 |
| 8 | threshold | 3 | paired | -0.00412 | -0.00995 |
| 8 | top_k | 3 | paired | -0.00412 | -0.00995 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01132 | -0.01111 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00903 | -0.01408 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01742 | -0.04128 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02558 | -0.02523 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03666 | +0.10872 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01989 | -0.04322 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00957 | -0.01037 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02868 | -0.06258 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6376 | 10.5196 | – | – | – |
| 2 | – | – | 1.4222 | – | backward_elimination 11.6748, best_party 4.8395, cost_aware 5.3282, diversity_selection 11.0217, dynamic_selection 11.3010, equal_weights 11.3815, exhaustive_selection 10.9981, forward_selection 11.7997, learned_weights 9.7199, stacking 10.8417, threshold 11.7200, top_k 11.5769 | 23781376 | – |
| 3 | – | – | 1.0768 | 9.8707 | – | – | – |
| 4 | – | – | 1.4215 | – | backward_elimination 10.9736, best_party 6.1407, cost_aware 5.6089, diversity_selection 10.7928, dynamic_selection 10.7052, equal_weights 8.3261, exhaustive_selection 10.2308, forward_selection 10.7497, learned_weights 10.6092, stacking 10.3375, threshold 5.3259, top_k 11.4089 | 27148288 | – |
| 5 | – | – | 0.1056 | 5.5433 | – | 3559424 | – |
| 6 | – | – | 0.2627 | 4.8765 | – | 4145152 | – |
| 7 | – | – | 0.0507 | 5.4661 | – | 3297280 | – |
| 8 | – | – | 1.4451 | – | backward_elimination 10.2233, best_party 5.0528, cost_aware 11.0530, diversity_selection 9.4243, dynamic_selection 10.4317, equal_weights 10.8976, exhaustive_selection 9.1801, forward_selection 11.1245, learned_weights 9.2152, stacking 8.0932, threshold 9.6786, top_k 10.5395 | 24788992 | – |
| 9 | – | – | 1.0879 | 10.3969 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
