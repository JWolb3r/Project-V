# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49586 | 0.91965 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52543 | 0.91883 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49696 | 0.91960 |
| 6 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48843 | 0.91926 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52150 | 0.91890 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49627 | 0.91932 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49241 | 0.91958 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52166 | 0.91888 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49418 | 0.91969 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.00116 | -0.00005 |
| 3 | backward_elimination | 4 | paired | +0.00056 | +0.00000 |
| 3 | best_party | 4 | paired | +0.00056 | +0.00000 |
| 3 | cost_aware | 4 | paired | +0.00056 | +0.00000 |
| 3 | diversity_selection | 4 | paired | +0.00056 | +0.00000 |
| 3 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 3 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 3 | exhaustive_selection | 4 | paired | +0.00056 | +0.00000 |
| 3 | forward_selection | 4 | paired | +0.00056 | +0.00000 |
| 3 | learned_weights | 4 | paired | -0.00054 | +0.00005 |
| 3 | stacking | 4 | paired | +0.02904 | -0.00076 |
| 3 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 3 | top_k | 4 | paired | +0.00056 | +0.00000 |
| 5 | – | 4 | paired | +0.00056 | +0.00000 |
| 6 | – | 7 | paired | -0.00078 | -0.00007 |
| 8 | backward_elimination | 7 | paired | -0.00078 | -0.00007 |
| 8 | best_party | 7 | paired | -0.00078 | -0.00007 |
| 8 | cost_aware | 7 | paired | -0.00078 | -0.00007 |
| 8 | diversity_selection | 7 | paired | -0.00078 | -0.00007 |
| 8 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 8 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 8 | exhaustive_selection | 7 | paired | -0.00078 | -0.00007 |
| 8 | forward_selection | 7 | paired | -0.00078 | -0.00007 |
| 8 | learned_weights | 7 | paired | -0.00862 | -0.00013 |
| 8 | stacking | 7 | paired | +0.02446 | -0.00049 |
| 8 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 8 | top_k | 7 | paired | -0.00078 | -0.00007 |
| 9 | backward_elimination | 1 | paired | -0.00116 | -0.00005 |
| 9 | best_party | 1 | paired | -0.00116 | -0.00005 |
| 9 | cost_aware | 1 | paired | -0.00116 | -0.00005 |
| 9 | diversity_selection | 1 | paired | -0.00116 | -0.00005 |
| 9 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 1 | paired | -0.00116 | -0.00005 |
| 9 | forward_selection | 1 | paired | -0.00116 | -0.00005 |
| 9 | learned_weights | 1 | paired | -0.00293 | -0.00016 |
| 9 | stacking | 1 | paired | +0.02632 | -0.00086 |
| 9 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 1 | paired | -0.00116 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00403 | -0.00008 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02661 | -0.00070 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00046 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.5177 | 1.8276 | – | – | – |
| 2 | – | – | 0.1296 | 1.0365 | – | 7372800 | – |
| 3 | – | – | 15.0187 | – | backward_elimination 0.7570, best_party 0.4230, cost_aware 0.9414, diversity_selection 0.6734, dynamic_selection 3.1128, equal_weights 3.0768, exhaustive_selection 0.5628, forward_selection 0.6400, learned_weights 2.7118, stacking 3.7505, threshold 3.9676, top_k 0.7185 | 35229696 | – |
| 4 | – | – | 18.0689 | 1.1442 | – | – | – |
| 5 | – | – | 0.1087 | 0.6077 | – | 5754880 | – |
| 6 | – | – | 0.1039 | 0.5049 | – | 8081408 | – |
| 7 | – | – | 18.3473 | 0.9407 | – | – | – |
| 8 | – | – | 15.6489 | – | backward_elimination 0.5840, best_party 0.4118, cost_aware 0.7761, diversity_selection 0.3496, dynamic_selection 2.5265, equal_weights 2.8344, exhaustive_selection 0.4114, forward_selection 0.4228, learned_weights 4.1731, stacking 2.2241, threshold 3.7154, top_k 0.3205 | 17125376 | – |
| 9 | – | – | 18.9337 | – | backward_elimination 0.6190, best_party 0.4248, cost_aware 0.7044, diversity_selection 0.5154, dynamic_selection 2.3947, equal_weights 2.0211, exhaustive_selection 0.3683, forward_selection 0.4440, learned_weights 2.4647, stacking 2.9075, threshold 2.6110, top_k 0.5521 | 30101504 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
