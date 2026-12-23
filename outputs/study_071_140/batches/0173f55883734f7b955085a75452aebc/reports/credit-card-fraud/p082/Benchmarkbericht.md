# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81175 | 0.99928 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.81801 | 0.99930 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87385 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 1 | credit-card-fraud | random_forest | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79888 | 0.99925 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.79226 | 0.99923 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.82415 | 0.99932 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87890 | 0.99947 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86349 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.85279 | 0.99939 |
| 4 | credit-card-fraud | random_forest | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88199 | 0.99949 |
| 5 | credit-card-fraud | random_forest | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.87971 | 0.99946 |
| 6 | credit-card-fraud | random_forest | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88623 | 0.99947 |
| 7 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 8 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |
| 9 | credit-card-fraud | random_forest | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69975 | 0.99900 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01298 | -0.00005 |
| 1 | best_party | 7 | paired | -0.01217 | -0.00007 |
| 1 | cost_aware | 7 | paired | -0.01217 | -0.00007 |
| 1 | diversity_selection | 7 | paired | -0.01298 | -0.00005 |
| 1 | dynamic_selection | 7 | paired | -0.08013 | -0.00025 |
| 1 | equal_weights | 7 | paired | -0.07388 | -0.00023 |
| 1 | exhaustive_selection | 7 | paired | -0.01298 | -0.00005 |
| 1 | forward_selection | 7 | paired | -0.01298 | -0.00005 |
| 1 | learned_weights | 7 | paired | -0.02012 | -0.00007 |
| 1 | stacking | 7 | paired | -0.01803 | -0.00007 |
| 1 | threshold | 7 | paired | -0.01298 | -0.00005 |
| 1 | top_k | 7 | paired | -0.01298 | -0.00005 |
| 3 | backward_elimination | 8 | paired | -0.01048 | -0.00007 |
| 3 | best_party | 8 | paired | -0.01048 | -0.00007 |
| 3 | cost_aware | 8 | paired | -0.01048 | -0.00007 |
| 3 | diversity_selection | 8 | paired | -0.01048 | -0.00007 |
| 3 | dynamic_selection | 8 | paired | -0.09783 | -0.00030 |
| 3 | equal_weights | 8 | paired | -0.09783 | -0.00030 |
| 3 | exhaustive_selection | 8 | paired | -0.01048 | -0.00007 |
| 3 | forward_selection | 8 | paired | -0.01048 | -0.00007 |
| 3 | learned_weights | 8 | paired | -0.01700 | -0.00009 |
| 3 | stacking | 8 | paired | -0.02495 | -0.00009 |
| 3 | threshold | 8 | paired | -0.01048 | -0.00007 |
| 3 | top_k | 8 | paired | -0.01048 | -0.00007 |
| 4 | backward_elimination | 2 | paired | -0.04868 | -0.00018 |
| 4 | best_party | 2 | paired | -0.01948 | -0.00007 |
| 4 | cost_aware | 2 | paired | -0.01948 | -0.00007 |
| 4 | diversity_selection | 2 | paired | -0.01948 | -0.00007 |
| 4 | dynamic_selection | 2 | paired | -0.10921 | -0.00033 |
| 4 | equal_weights | 2 | paired | -0.07731 | -0.00025 |
| 4 | exhaustive_selection | 2 | paired | -0.01948 | -0.00007 |
| 4 | forward_selection | 2 | paired | -0.01948 | -0.00007 |
| 4 | learned_weights | 2 | paired | -0.02256 | -0.00009 |
| 4 | stacking | 2 | paired | -0.03797 | -0.00014 |
| 4 | threshold | 2 | paired | -0.04868 | -0.00018 |
| 4 | top_k | 2 | paired | -0.01948 | -0.00007 |
| 5 | – | 7 | paired | -0.01217 | -0.00007 |
| 6 | – | 8 | paired | -0.01048 | -0.00007 |
| 9 | – | 2 | paired | -0.20172 | -0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | -0.00010 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01989 | -0.00008 |
| random_forest | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01404 | -0.00007 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02405 | -0.00010 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01404 | -0.00007 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08301 | -0.00026 |
| random_forest | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02698 | -0.00010 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01431 | -0.00006 |
| random_forest | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07479 | -0.00023 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09572 | -0.00029 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 143.6079 | – | backward_elimination 0.3816, best_party 0.1984, cost_aware 0.1987, diversity_selection 0.3673, dynamic_selection 0.9488, equal_weights 0.9215, exhaustive_selection 0.3653, forward_selection 0.3629, learned_weights 0.9320, stacking 0.9436, threshold 0.3662, top_k 0.3696 | – | – |
| 2 | – | – | 70.7340 | 0.2316 | – | – | – |
| 3 | – | – | 138.5423 | – | backward_elimination 0.1859, best_party 0.1824, cost_aware 0.1861, diversity_selection 0.1821, dynamic_selection 0.9515, equal_weights 0.9510, exhaustive_selection 0.1835, forward_selection 0.1861, learned_weights 0.9441, stacking 0.9495, threshold 0.1826, top_k 0.1844 | – | – |
| 4 | – | – | 154.3252 | – | backward_elimination 0.6044, best_party 0.2054, cost_aware 0.2026, diversity_selection 0.2080, dynamic_selection 0.9291, equal_weights 0.9286, exhaustive_selection 0.2050, forward_selection 0.2092, learned_weights 0.9181, stacking 1.0045, threshold 0.7326, top_k 0.2585 | – | – |
| 5 | – | – | 0.0241 | 0.2386 | – | – | – |
| 6 | – | – | 0.0216 | 0.2288 | – | – | – |
| 7 | – | – | 68.6557 | 0.2175 | – | – | – |
| 8 | – | – | 68.1964 | 0.2309 | – | – | – |
| 9 | – | – | 0.0220 | 0.2252 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
