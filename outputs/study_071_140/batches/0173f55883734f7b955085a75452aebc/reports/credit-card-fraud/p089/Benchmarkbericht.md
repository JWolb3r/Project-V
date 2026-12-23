# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70188 | 0.99902 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77164 | 0.99917 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84467 | 0.99937 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 4 | credit-card-fraud | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80891 | 0.99926 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69330 | 0.99900 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77164 | 0.99917 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84767 | 0.99939 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.85027 | 0.99939 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79610 | 0.99923 |
| 5 | credit-card-fraud | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84195 | 0.99937 |
| 6 | credit-card-fraud | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69330 | 0.99900 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77164 | 0.99917 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88199 | 0.99949 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90299 | 0.99956 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00161 | +0.00000 |
| 1 | best_party | 9 | paired | +0.00161 | +0.00000 |
| 1 | cost_aware | 9 | paired | +0.00161 | +0.00000 |
| 1 | diversity_selection | 9 | paired | +0.00161 | +0.00000 |
| 1 | dynamic_selection | 9 | paired | -0.19483 | -0.00053 |
| 1 | equal_weights | 9 | paired | -0.12507 | -0.00037 |
| 1 | exhaustive_selection | 9 | paired | +0.00161 | +0.00000 |
| 1 | forward_selection | 9 | paired | +0.00161 | +0.00000 |
| 1 | learned_weights | 9 | paired | +0.00161 | +0.00000 |
| 1 | stacking | 9 | paired | -0.05204 | -0.00018 |
| 1 | threshold | 9 | paired | +0.00161 | +0.00000 |
| 1 | top_k | 9 | paired | +0.00161 | +0.00000 |
| 3 | – | 8 | paired | -0.04993 | -0.00016 |
| 4 | – | 9 | paired | +0.00161 | +0.00000 |
| 5 | backward_elimination | 8 | paired | -0.08297 | -0.00026 |
| 5 | best_party | 8 | paired | -0.04993 | -0.00016 |
| 5 | cost_aware | 8 | paired | -0.04993 | -0.00016 |
| 5 | diversity_selection | 8 | paired | -0.04993 | -0.00016 |
| 5 | dynamic_selection | 8 | paired | -0.19858 | -0.00053 |
| 5 | equal_weights | 8 | paired | -0.12024 | -0.00035 |
| 5 | exhaustive_selection | 8 | paired | -0.04993 | -0.00016 |
| 5 | forward_selection | 8 | paired | -0.04993 | -0.00016 |
| 5 | learned_weights | 8 | paired | -0.04421 | -0.00014 |
| 5 | stacking | 8 | paired | -0.04161 | -0.00014 |
| 5 | threshold | 8 | paired | -0.09578 | -0.00030 |
| 5 | top_k | 8 | paired | -0.04993 | -0.00016 |
| 6 | – | 2 | paired | +0.00153 | +0.00000 |
| 7 | backward_elimination | 2 | paired | +0.00153 | +0.00000 |
| 7 | best_party | 2 | paired | +0.00153 | +0.00000 |
| 7 | cost_aware | 2 | paired | +0.00153 | +0.00000 |
| 7 | diversity_selection | 2 | paired | +0.00153 | +0.00000 |
| 7 | dynamic_selection | 2 | paired | -0.20817 | -0.00056 |
| 7 | equal_weights | 2 | paired | -0.12983 | -0.00039 |
| 7 | exhaustive_selection | 2 | paired | +0.00153 | +0.00000 |
| 7 | forward_selection | 2 | paired | +0.00153 | +0.00000 |
| 7 | learned_weights | 2 | paired | +0.00153 | +0.00000 |
| 7 | stacking | 2 | paired | -0.01948 | -0.00007 |
| 7 | threshold | 2 | paired | +0.00153 | +0.00000 |
| 7 | top_k | 2 | paired | +0.00153 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03088 | -0.00010 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.20053 | -0.00054 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03771 | -0.00013 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01369 | -0.00005 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02661 | -0.00009 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12505 | -0.00037 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01560 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 150.6269 | – | backward_elimination 0.2427, best_party 0.2323, cost_aware 0.2358, diversity_selection 0.2271, dynamic_selection 1.0962, equal_weights 1.0696, exhaustive_selection 0.2336, forward_selection 0.2437, learned_weights 1.0745, stacking 1.0900, threshold 0.2219, top_k 0.2401 | – | – |
| 2 | – | – | 78.0287 | 0.2247 | – | – | – |
| 3 | – | – | 0.0243 | 0.2512 | – | – | – |
| 4 | – | – | 0.0205 | 0.2620 | – | – | – |
| 5 | – | – | 155.4961 | – | backward_elimination 0.8680, best_party 0.2171, cost_aware 0.2284, diversity_selection 0.2183, dynamic_selection 1.0801, equal_weights 1.0600, exhaustive_selection 0.2150, forward_selection 0.2120, learned_weights 1.0985, stacking 1.0493, threshold 0.6236, top_k 0.2135 | – | – |
| 6 | – | – | 0.0230 | 0.2646 | – | – | – |
| 7 | – | – | 151.9537 | – | backward_elimination 0.2152, best_party 0.2142, cost_aware 0.2139, diversity_selection 0.2129, dynamic_selection 1.0056, equal_weights 1.0035, exhaustive_selection 0.2139, forward_selection 0.2135, learned_weights 0.9963, stacking 1.0046, threshold 0.2091, top_k 0.2097 | – | – |
| 8 | – | – | 73.6049 | 0.2163 | – | – | – |
| 9 | – | – | 72.6773 | 0.2451 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
