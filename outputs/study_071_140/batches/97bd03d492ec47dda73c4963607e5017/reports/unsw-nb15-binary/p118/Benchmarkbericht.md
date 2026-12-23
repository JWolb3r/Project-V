# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82407 | 0.83924 |
| 2 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80046 | 0.81055 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78515 | 0.79514 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79203 | 0.80337 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79203 | 0.80337 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79958 | 0.80922 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77935 | 0.78731 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80046 | 0.81055 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80046 | 0.81055 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78493 | 0.79483 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82163 | 0.83383 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79223 | 0.80102 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80018 | 0.81001 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84057 | 0.85252 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82407 | 0.83924 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82407 | 0.83924 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84057 | 0.85252 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81326 | 0.82329 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80031 | 0.80957 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84057 | 0.85252 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84057 | 0.85252 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82556 | 0.84348 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82662 | 0.84144 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82204 | 0.83977 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82407 | 0.83924 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.66404 | 0.66756 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78515 | 0.79514 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79296 | 0.81037 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79984 | 0.80957 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77938 | 0.78792 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80460 | 0.81543 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81312 | 0.82621 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77938 | 0.78792 |
| 9 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79383 | 0.80420 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04177 | -0.03590 |
| 4 | backward_elimination | 3 | paired | -0.06555 | -0.06464 |
| 4 | best_party | 3 | paired | -0.08085 | -0.08006 |
| 4 | cost_aware | 3 | paired | -0.07398 | -0.07182 |
| 4 | diversity_selection | 3 | paired | -0.07398 | -0.07182 |
| 4 | dynamic_selection | 3 | paired | -0.06643 | -0.06597 |
| 4 | equal_weights | 3 | paired | -0.08666 | -0.08789 |
| 4 | exhaustive_selection | 3 | paired | -0.06555 | -0.06464 |
| 4 | forward_selection | 3 | paired | -0.06555 | -0.06464 |
| 4 | learned_weights | 3 | paired | -0.08108 | -0.08036 |
| 4 | stacking | 3 | paired | -0.04438 | -0.04137 |
| 4 | threshold | 3 | paired | -0.07378 | -0.07417 |
| 4 | top_k | 3 | paired | -0.06583 | -0.06518 |
| 5 | backward_elimination | 6 | paired | -0.02527 | -0.02262 |
| 5 | best_party | 6 | paired | -0.04177 | -0.03590 |
| 5 | cost_aware | 6 | paired | -0.04177 | -0.03590 |
| 5 | diversity_selection | 6 | paired | -0.02527 | -0.02262 |
| 5 | dynamic_selection | 6 | paired | -0.05258 | -0.05185 |
| 5 | equal_weights | 6 | paired | -0.06554 | -0.06558 |
| 5 | exhaustive_selection | 6 | paired | -0.02527 | -0.02262 |
| 5 | forward_selection | 6 | paired | -0.02527 | -0.02262 |
| 5 | learned_weights | 6 | paired | -0.04028 | -0.03166 |
| 5 | stacking | 6 | paired | -0.03922 | -0.03370 |
| 5 | threshold | 6 | paired | -0.04381 | -0.03537 |
| 5 | top_k | 6 | paired | -0.04177 | -0.03590 |
| 7 | – | 2 | paired | -0.20214 | -0.20784 |
| 8 | – | 3 | paired | -0.08085 | -0.08006 |
| 9 | backward_elimination | 2 | paired | -0.07235 | -0.07119 |
| 9 | best_party | 2 | paired | -0.07322 | -0.06502 |
| 9 | cost_aware | 2 | paired | -0.07235 | -0.07119 |
| 9 | diversity_selection | 2 | paired | -0.07235 | -0.07119 |
| 9 | dynamic_selection | 2 | paired | -0.06634 | -0.06583 |
| 9 | equal_weights | 2 | paired | -0.08680 | -0.08747 |
| 9 | exhaustive_selection | 2 | paired | -0.07235 | -0.07119 |
| 9 | forward_selection | 2 | paired | -0.07235 | -0.07119 |
| 9 | learned_weights | 2 | paired | -0.06158 | -0.05996 |
| 9 | stacking | 2 | paired | -0.05306 | -0.04918 |
| 9 | threshold | 2 | paired | -0.08680 | -0.08747 |
| 9 | top_k | 2 | paired | -0.07235 | -0.07119 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05720 | -0.05521 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10826 | -0.10793 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05439 | -0.05282 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04555 | -0.04142 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07967 | -0.08031 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06528 | -0.06033 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06178 | -0.06122 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06098 | -0.05733 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06813 | -0.06567 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05439 | -0.05282 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05439 | -0.05282 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05998 | -0.05743 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06270 | -0.05964 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0075 | 0.1589 | – | – | – |
| 2 | – | – | 11.3204 | 0.4587 | – | – | – |
| 3 | – | – | 5.9997 | 0.5627 | – | – | – |
| 4 | – | – | 2.0541 | – | backward_elimination 0.6019, best_party 0.1782, cost_aware 0.2542, diversity_selection 0.2523, dynamic_selection 0.7451, equal_weights 0.7279, exhaustive_selection 0.4561, forward_selection 0.5138, learned_weights 0.7477, stacking 0.6975, threshold 0.5017, top_k 0.5117 | – | – |
| 5 | – | – | 2.3283 | – | backward_elimination 0.5240, best_party 0.1366, cost_aware 0.1378, diversity_selection 0.4719, dynamic_selection 0.6803, equal_weights 0.6237, exhaustive_selection 0.4854, forward_selection 0.4415, learned_weights 0.6172, stacking 0.6810, threshold 0.2164, top_k 0.1224 | – | – |
| 6 | – | – | 11.2782 | 0.4757 | – | – | – |
| 7 | – | – | 0.0079 | 0.1451 | – | – | – |
| 8 | – | – | 0.0094 | 0.2020 | – | – | – |
| 9 | – | – | 2.0908 | – | backward_elimination 0.2675, best_party 0.1480, cost_aware 0.2554, diversity_selection 0.2326, dynamic_selection 0.7187, equal_weights 0.7590, exhaustive_selection 0.2326, forward_selection 0.2348, learned_weights 0.6098, stacking 0.6385, threshold 0.6235, top_k 0.2422 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
