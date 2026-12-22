# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40283 | 0.73440 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40283 | 0.73440 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30823 | 0.67530 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34727 | 0.71231 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.38147 | 0.72491 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42823 | 0.75286 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 1 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35036 | 0.70909 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37247 | 0.72168 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30302 | 0.67721 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.33959 | 0.70810 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42205 | 0.75423 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42770 | 0.75481 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42469 | 0.75518 |
| 3 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31918 | 0.67305 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31427 | 0.68114 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.36080 | 0.72680 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40947 | 0.73550 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.43680 | 0.76358 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 7 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.40808 | 0.73342 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.31912 | 0.67670 |
| 9 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.03997 | -0.03651 |
| 1 | best_party | 3 | paired | +0.01250 | -0.01120 |
| 1 | cost_aware | 3 | paired | +0.01250 | -0.01120 |
| 1 | diversity_selection | 3 | paired | -0.03997 | -0.03651 |
| 1 | dynamic_selection | 3 | paired | -0.08209 | -0.07030 |
| 1 | equal_weights | 3 | paired | -0.04305 | -0.03329 |
| 1 | exhaustive_selection | 3 | paired | -0.03997 | -0.03651 |
| 1 | forward_selection | 3 | paired | -0.03997 | -0.03651 |
| 1 | learned_weights | 3 | paired | -0.00885 | -0.02069 |
| 1 | stacking | 3 | paired | +0.03790 | +0.00726 |
| 1 | threshold | 3 | paired | -0.03997 | -0.03651 |
| 1 | top_k | 3 | paired | -0.03997 | -0.03651 |
| 2 | backward_elimination | 6 | paired | +0.04926 | +0.01046 |
| 2 | best_party | 6 | paired | +0.04926 | +0.01046 |
| 2 | cost_aware | 6 | paired | +0.04926 | +0.01046 |
| 2 | diversity_selection | 6 | paired | -0.00296 | -0.02304 |
| 2 | dynamic_selection | 6 | paired | -0.07241 | -0.06751 |
| 2 | equal_weights | 6 | paired | -0.03584 | -0.03662 |
| 2 | exhaustive_selection | 6 | paired | +0.04926 | +0.01046 |
| 2 | forward_selection | 6 | paired | +0.04926 | +0.01046 |
| 2 | learned_weights | 6 | paired | +0.04662 | +0.00951 |
| 2 | stacking | 6 | paired | +0.05227 | +0.01009 |
| 2 | threshold | 6 | paired | +0.04926 | +0.01046 |
| 2 | top_k | 6 | paired | +0.04926 | +0.01046 |
| 4 | – | 9 | paired | +0.02203 | -0.01033 |
| 5 | – | 6 | paired | -0.05625 | -0.07167 |
| 7 | backward_elimination | 9 | paired | +0.02203 | -0.01033 |
| 7 | best_party | 9 | paired | +0.02203 | -0.01033 |
| 7 | cost_aware | 9 | paired | +0.02203 | -0.01033 |
| 7 | diversity_selection | 9 | paired | +0.02203 | -0.01033 |
| 7 | dynamic_selection | 9 | paired | -0.07178 | -0.06260 |
| 7 | equal_weights | 9 | paired | -0.02525 | -0.01694 |
| 7 | exhaustive_selection | 9 | paired | +0.02203 | -0.01033 |
| 7 | forward_selection | 9 | paired | +0.02203 | -0.01033 |
| 7 | learned_weights | 9 | paired | +0.02342 | -0.00824 |
| 7 | stacking | 9 | paired | +0.05075 | +0.01984 |
| 7 | threshold | 9 | paired | +0.02203 | -0.01033 |
| 7 | top_k | 9 | paired | +0.02203 | -0.01033 |
| 8 | – | 3 | paired | -0.07120 | -0.06889 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01044 | -0.01212 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01044 | -0.01212 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03471 | -0.02895 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03514 | -0.05030 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02039 | -0.00647 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01044 | -0.01212 |
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01044 | -0.01212 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01044 | -0.01212 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04697 | +0.01239 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02793 | -0.00369 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07543 | -0.06681 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02793 | -0.00369 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00697 | -0.02329 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.3888 | – | backward_elimination 1.9308, best_party 0.9359, cost_aware 0.9651, diversity_selection 1.8946, dynamic_selection 4.9088, equal_weights 4.6119, exhaustive_selection 1.8788, forward_selection 1.8520, learned_weights 4.7391, stacking 4.5842, threshold 1.8506, top_k 1.8342 | – | – |
| 2 | – | – | 17.5468 | – | backward_elimination 0.9695, best_party 0.9499, cost_aware 0.9725, diversity_selection 1.7877, dynamic_selection 4.5720, equal_weights 4.6005, exhaustive_selection 1.0171, forward_selection 1.1428, learned_weights 4.9221, stacking 4.6480, threshold 1.0039, top_k 1.0575 | – | – |
| 3 | – | – | 5.5717 | 1.1869 | – | – | – |
| 4 | – | – | 0.0496 | 0.9859 | – | – | – |
| 5 | – | – | 0.0430 | 0.9294 | – | – | – |
| 6 | – | – | 5.3290 | 1.1504 | – | – | – |
| 7 | – | – | 18.1422 | – | backward_elimination 0.8778, best_party 0.8812, cost_aware 0.8751, diversity_selection 0.8347, dynamic_selection 4.8760, equal_weights 4.7593, exhaustive_selection 0.9099, forward_selection 0.9413, learned_weights 4.4707, stacking 4.8238, threshold 0.8266, top_k 0.8606 | – | – |
| 8 | – | – | 0.0550 | 0.9848 | – | – | – |
| 9 | – | – | 5.7170 | 1.2223 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
