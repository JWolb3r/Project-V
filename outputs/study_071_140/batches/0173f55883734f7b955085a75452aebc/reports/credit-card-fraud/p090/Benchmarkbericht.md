# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69330 | 0.99900 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77164 | 0.99917 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88199 | 0.99949 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70188 | 0.99902 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77164 | 0.99917 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 3 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80891 | 0.99926 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69330 | 0.99900 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.77164 | 0.99917 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.85027 | 0.99939 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.79610 | 0.99923 |
| 4 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89832 | 0.99954 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00153 | +0.00000 |
| 2 | best_party | 1 | paired | +0.00153 | +0.00000 |
| 2 | cost_aware | 1 | paired | +0.00153 | +0.00000 |
| 2 | diversity_selection | 1 | paired | +0.00153 | +0.00000 |
| 2 | dynamic_selection | 1 | paired | -0.20817 | -0.00056 |
| 2 | equal_weights | 1 | paired | -0.12983 | -0.00039 |
| 2 | exhaustive_selection | 1 | paired | +0.00153 | +0.00000 |
| 2 | forward_selection | 1 | paired | +0.00153 | +0.00000 |
| 2 | learned_weights | 1 | paired | +0.00153 | +0.00000 |
| 2 | stacking | 1 | paired | -0.01948 | -0.00007 |
| 2 | threshold | 1 | paired | +0.00153 | +0.00000 |
| 2 | top_k | 1 | paired | +0.00153 | +0.00000 |
| 3 | backward_elimination | 9 | paired | +0.00161 | +0.00000 |
| 3 | best_party | 9 | paired | +0.00161 | +0.00000 |
| 3 | cost_aware | 9 | paired | +0.00161 | +0.00000 |
| 3 | diversity_selection | 9 | paired | +0.00161 | +0.00000 |
| 3 | dynamic_selection | 9 | paired | -0.19483 | -0.00053 |
| 3 | equal_weights | 9 | paired | -0.12507 | -0.00037 |
| 3 | exhaustive_selection | 9 | paired | +0.00161 | +0.00000 |
| 3 | forward_selection | 9 | paired | +0.00161 | +0.00000 |
| 3 | learned_weights | 9 | paired | +0.00161 | +0.00000 |
| 3 | stacking | 9 | paired | -0.05204 | -0.00018 |
| 3 | threshold | 9 | paired | +0.00161 | +0.00000 |
| 3 | top_k | 9 | paired | +0.00161 | +0.00000 |
| 4 | backward_elimination | 8 | paired | -0.08297 | -0.00026 |
| 4 | best_party | 8 | paired | -0.04993 | -0.00016 |
| 4 | cost_aware | 8 | paired | -0.04993 | -0.00016 |
| 4 | diversity_selection | 8 | paired | -0.04993 | -0.00016 |
| 4 | dynamic_selection | 8 | paired | -0.19858 | -0.00053 |
| 4 | equal_weights | 8 | paired | -0.12024 | -0.00035 |
| 4 | exhaustive_selection | 8 | paired | -0.04993 | -0.00016 |
| 4 | forward_selection | 8 | paired | -0.04993 | -0.00016 |
| 4 | learned_weights | 8 | paired | -0.04421 | -0.00014 |
| 4 | stacking | 8 | paired | -0.04161 | -0.00014 |
| 4 | threshold | 8 | paired | -0.09578 | -0.00030 |
| 4 | top_k | 8 | paired | -0.04993 | -0.00016 |
| 5 | – | 8 | paired | -0.04993 | -0.00016 |
| 6 | – | 1 | paired | +0.00153 | +0.00000 |
| 7 | – | 9 | paired | +0.00161 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.20053 | -0.00054 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02661 | -0.00009 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12505 | -0.00037 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01369 | -0.00005 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03088 | -0.00010 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.03771 | -0.00013 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 77.7805 | 0.2279 | – | – | – |
| 2 | – | – | 152.0166 | – | backward_elimination 0.2248, best_party 0.2217, cost_aware 0.2161, diversity_selection 0.2184, dynamic_selection 1.0818, equal_weights 1.0617, exhaustive_selection 0.2348, forward_selection 0.2229, learned_weights 1.0322, stacking 1.0695, threshold 0.2230, top_k 0.2147 | – | – |
| 3 | – | – | 150.3421 | – | backward_elimination 0.2272, best_party 0.2351, cost_aware 0.2345, diversity_selection 0.2326, dynamic_selection 1.0428, equal_weights 1.0246, exhaustive_selection 0.2260, forward_selection 0.2247, learned_weights 1.0842, stacking 1.0331, threshold 0.2260, top_k 0.2255 | – | – |
| 4 | – | – | 155.2384 | – | backward_elimination 0.8551, best_party 0.2145, cost_aware 0.2206, diversity_selection 0.2134, dynamic_selection 1.0465, equal_weights 1.0400, exhaustive_selection 0.2154, forward_selection 0.2128, learned_weights 1.0454, stacking 1.0499, threshold 0.6271, top_k 0.2180 | – | – |
| 5 | – | – | 0.0227 | 0.2567 | – | – | – |
| 6 | – | – | 0.0231 | 0.2675 | – | – | – |
| 7 | – | – | 0.0220 | 0.2659 | – | – | – |
| 8 | – | – | 73.5046 | 0.2310 | – | – | – |
| 9 | – | – | 72.6446 | 0.2292 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
