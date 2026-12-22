# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71687 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70200 | 0.78779 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71687 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72577 | 0.80767 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68285 | 0.80128 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70988 | 0.80341 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71687 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71687 | 0.79560 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72384 | 0.80696 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.73574 | 0.81121 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72545 | 0.80554 |
| 2 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71687 | 0.79560 |
| 3 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62758 | 0.74734 |
| 4 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 5 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 6 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65606 | 0.76011 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69171 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68607 | 0.77502 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68607 | 0.77502 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69742 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62641 | 0.77715 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67451 | 0.78637 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69742 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69742 | 0.79134 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69401 | 0.78850 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70069 | 0.78708 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67451 | 0.78637 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69742 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63960 | 0.77076 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.66605 | 0.77999 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69199 | 0.77857 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69199 | 0.77857 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69016 | 0.79205 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62485 | 0.77928 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67615 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69016 | 0.79205 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69016 | 0.79205 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67790 | 0.78566 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70221 | 0.79347 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.67615 | 0.78637 |
| 9 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68149 | 0.78779 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.00187 | -0.00497 |
| 2 | best_party | 5 | paired | -0.01673 | -0.01278 |
| 2 | cost_aware | 5 | paired | -0.00187 | -0.00497 |
| 2 | diversity_selection | 5 | paired | +0.00703 | +0.00710 |
| 2 | dynamic_selection | 5 | paired | -0.03589 | +0.00071 |
| 2 | equal_weights | 5 | paired | -0.00886 | +0.00284 |
| 2 | exhaustive_selection | 5 | paired | -0.00187 | -0.00497 |
| 2 | forward_selection | 5 | paired | -0.00187 | -0.00497 |
| 2 | learned_weights | 5 | paired | +0.00510 | +0.00639 |
| 2 | stacking | 5 | paired | +0.01700 | +0.01065 |
| 2 | threshold | 5 | paired | +0.00671 | +0.00497 |
| 2 | top_k | 5 | paired | -0.00187 | -0.00497 |
| 3 | – | 1 | paired | -0.08226 | -0.04471 |
| 6 | – | 4 | paired | -0.05398 | -0.03407 |
| 7 | backward_elimination | 1 | paired | -0.01813 | -0.00071 |
| 7 | best_party | 1 | paired | -0.02377 | -0.01703 |
| 7 | cost_aware | 1 | paired | -0.02377 | -0.01703 |
| 7 | diversity_selection | 1 | paired | -0.01242 | -0.00071 |
| 7 | dynamic_selection | 1 | paired | -0.08343 | -0.01490 |
| 7 | equal_weights | 1 | paired | -0.03532 | -0.00568 |
| 7 | exhaustive_selection | 1 | paired | -0.01242 | -0.00071 |
| 7 | forward_selection | 1 | paired | -0.01242 | -0.00071 |
| 7 | learned_weights | 1 | paired | -0.01583 | -0.00355 |
| 7 | stacking | 1 | paired | -0.00915 | -0.00497 |
| 7 | threshold | 1 | paired | -0.03532 | -0.00568 |
| 7 | top_k | 1 | paired | -0.01242 | -0.00071 |
| 8 | – | 5 | paired | -0.07914 | -0.02981 |
| 9 | backward_elimination | 4 | paired | -0.04399 | -0.01419 |
| 9 | best_party | 4 | paired | -0.01805 | -0.01561 |
| 9 | cost_aware | 4 | paired | -0.01805 | -0.01561 |
| 9 | diversity_selection | 4 | paired | -0.01988 | -0.00213 |
| 9 | dynamic_selection | 4 | paired | -0.08519 | -0.01490 |
| 9 | equal_weights | 4 | paired | -0.03389 | -0.00781 |
| 9 | exhaustive_selection | 4 | paired | -0.01988 | -0.00213 |
| 9 | forward_selection | 4 | paired | -0.01988 | -0.00213 |
| 9 | learned_weights | 4 | paired | -0.03215 | -0.00852 |
| 9 | stacking | 4 | paired | -0.00783 | -0.00071 |
| 9 | threshold | 4 | paired | -0.03389 | -0.00781 |
| 9 | top_k | 4 | paired | -0.02855 | -0.00639 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02602 | -0.00355 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01428 | -0.00402 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01456 | -0.01254 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06817 | -0.00970 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01139 | -0.00260 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02133 | -0.00662 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01429 | -0.00189 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01952 | -0.01514 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00842 | +0.00142 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07179 | -0.03620 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01139 | -0.00260 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00001 | +0.00166 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02083 | -0.00284 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2274 | 0.0214 | – | – | – |
| 2 | – | – | 0.8556 | – | backward_elimination 0.0347, best_party 0.0164, cost_aware 0.0332, diversity_selection 0.0483, dynamic_selection 0.0742, equal_weights 0.0741, exhaustive_selection 0.0460, forward_selection 0.0345, learned_weights 0.0747, stacking 0.0730, threshold 0.0606, top_k 0.0335 | – | – |
| 3 | – | – | 0.0109 | 0.0148 | – | – | – |
| 4 | – | – | 0.2782 | 0.0250 | – | – | – |
| 5 | – | – | 0.2275 | 0.0213 | – | – | – |
| 6 | – | – | 0.0116 | 0.0149 | – | – | – |
| 7 | – | – | 0.8421 | – | backward_elimination 0.0458, best_party 0.0165, cost_aware 0.0165, diversity_selection 0.0304, dynamic_selection 0.0747, equal_weights 0.0725, exhaustive_selection 0.0298, forward_selection 0.0299, learned_weights 0.0712, stacking 0.0709, threshold 0.0709, top_k 0.0318 | – | – |
| 8 | – | – | 0.0107 | 0.0143 | – | – | – |
| 9 | – | – | 0.8976 | – | backward_elimination 0.0617, best_party 0.0174, cost_aware 0.0177, diversity_selection 0.0329, dynamic_selection 0.0800, equal_weights 0.0746, exhaustive_selection 0.0300, forward_selection 0.0328, learned_weights 0.0743, stacking 0.0795, threshold 0.0762, top_k 0.0448 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
