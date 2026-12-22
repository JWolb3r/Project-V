# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89861 | 0.90805 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87804 | 0.88742 |
| 3 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 4 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 5 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87475 | 0.88704 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89348 | 0.90324 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89910 | 0.90863 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90006 | 0.90949 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89844 | 0.90713 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89998 | 0.90843 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90006 | 0.90949 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89933 | 0.90785 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89161 | 0.90080 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87804 | 0.88742 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87804 | 0.88742 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89161 | 0.90080 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89736 | 0.90746 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89613 | 0.90619 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89161 | 0.90080 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89161 | 0.90080 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88165 | 0.89058 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89261 | 0.90149 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89613 | 0.90619 |
| 7 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89161 | 0.90080 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89960 | 0.90805 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89861 | 0.90805 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89741 | 0.90633 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89960 | 0.90805 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90073 | 0.91028 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90049 | 0.90975 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89960 | 0.90805 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89960 | 0.90805 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89512 | 0.90387 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90128 | 0.90963 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90049 | 0.90975 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89960 | 0.90805 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.00554 | +0.00678 |
| 2 | – | 9 | paired | -0.01492 | -0.01373 |
| 5 | – | 3 | paired | -0.01745 | -0.01330 |
| 6 | backward_elimination | 3 | paired | +0.00714 | +0.00752 |
| 6 | best_party | 3 | paired | +0.00129 | +0.00290 |
| 6 | cost_aware | 3 | paired | +0.00714 | +0.00752 |
| 6 | diversity_selection | 3 | paired | +0.00714 | +0.00752 |
| 6 | dynamic_selection | 3 | paired | +0.00690 | +0.00829 |
| 6 | equal_weights | 3 | paired | +0.00787 | +0.00915 |
| 6 | exhaustive_selection | 3 | paired | +0.00714 | +0.00752 |
| 6 | forward_selection | 3 | paired | +0.00714 | +0.00752 |
| 6 | learned_weights | 3 | paired | +0.00625 | +0.00679 |
| 6 | stacking | 3 | paired | +0.00779 | +0.00809 |
| 6 | threshold | 3 | paired | +0.00787 | +0.00915 |
| 6 | top_k | 3 | paired | +0.00714 | +0.00752 |
| 7 | backward_elimination | 9 | paired | -0.00134 | -0.00035 |
| 7 | best_party | 9 | paired | -0.01492 | -0.01373 |
| 7 | cost_aware | 9 | paired | -0.01492 | -0.01373 |
| 7 | diversity_selection | 9 | paired | -0.00134 | -0.00035 |
| 7 | dynamic_selection | 9 | paired | +0.00440 | +0.00631 |
| 7 | equal_weights | 9 | paired | +0.00317 | +0.00504 |
| 7 | exhaustive_selection | 9 | paired | -0.00134 | -0.00035 |
| 7 | forward_selection | 9 | paired | -0.00134 | -0.00035 |
| 7 | learned_weights | 9 | paired | -0.01131 | -0.01057 |
| 7 | stacking | 9 | paired | -0.00034 | +0.00034 |
| 7 | threshold | 9 | paired | +0.00317 | +0.00504 |
| 7 | top_k | 9 | paired | -0.00134 | -0.00035 |
| 8 | backward_elimination | 4 | paired | +0.00652 | +0.00678 |
| 8 | best_party | 4 | paired | +0.00554 | +0.00678 |
| 8 | cost_aware | 4 | paired | +0.00433 | +0.00506 |
| 8 | diversity_selection | 4 | paired | +0.00652 | +0.00678 |
| 8 | dynamic_selection | 4 | paired | +0.00766 | +0.00901 |
| 8 | equal_weights | 4 | paired | +0.00741 | +0.00848 |
| 8 | exhaustive_selection | 4 | paired | +0.00652 | +0.00678 |
| 8 | forward_selection | 4 | paired | +0.00652 | +0.00678 |
| 8 | learned_weights | 4 | paired | +0.00204 | +0.00261 |
| 8 | stacking | 4 | paired | +0.00820 | +0.00836 |
| 8 | threshold | 4 | paired | +0.00741 | +0.00848 |
| 8 | top_k | 4 | paired | +0.00652 | +0.00678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00115 | -0.00039 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00101 | -0.00039 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00410 | +0.00465 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00522 | +0.00560 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00615 | +0.00756 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00410 | +0.00465 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00410 | +0.00465 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00410 | +0.00465 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00894 | -0.00675 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00632 | +0.00787 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00410 | +0.00465 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00270 | -0.00135 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00615 | +0.00756 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0266 | 0.7395 | – | – | – |
| 2 | – | – | 0.0207 | 0.7238 | – | – | – |
| 3 | – | – | 3.7087 | 0.8769 | – | – | – |
| 4 | – | – | 3.4915 | 0.9073 | – | – | – |
| 5 | – | – | 0.0218 | 0.8281 | – | – | – |
| 6 | – | – | 10.4684 | – | backward_elimination 1.2489, best_party 0.6036, cost_aware 1.0998, diversity_selection 1.1644, dynamic_selection 3.1187, equal_weights 3.0972, exhaustive_selection 1.1644, forward_selection 1.1739, learned_weights 3.2137, stacking 3.2171, threshold 3.1265, top_k 1.1757 | – | – |
| 7 | – | – | 9.4827 | – | backward_elimination 1.9952, best_party 0.6393, cost_aware 0.6411, diversity_selection 1.9776, dynamic_selection 3.2763, equal_weights 3.3136, exhaustive_selection 2.0400, forward_selection 1.9757, learned_weights 3.3216, stacking 3.3269, threshold 3.3404, top_k 2.0589 | – | – |
| 8 | – | – | 10.4693 | – | backward_elimination 2.0110, best_party 0.6123, cost_aware 1.2947, diversity_selection 2.0180, dynamic_selection 3.3116, equal_weights 3.4285, exhaustive_selection 1.9869, forward_selection 2.0321, learned_weights 3.3531, stacking 3.3218, threshold 3.2989, top_k 2.0289 | – | – |
| 9 | – | – | 3.7697 | 0.8139 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
