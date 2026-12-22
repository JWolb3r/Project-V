# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51477 | 0.91848 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91930 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48486 | 0.91965 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52209 | 0.91901 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47938 | 0.91930 |
| 2 | home-credit-default-risk | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |
| 3 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 4 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 5 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 6 | home-credit-default-risk | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48297 | 0.91930 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49007 | 0.91948 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52686 | 0.91877 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 8 | home-credit-default-risk | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49576 | 0.91945 |
| 9 | home-credit-default-risk | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49345 | 0.91978 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01343 | -0.00029 |
| 1 | best_party | 4 | paired | -0.01343 | -0.00029 |
| 1 | cost_aware | 4 | paired | -0.01343 | -0.00029 |
| 1 | diversity_selection | 4 | paired | -0.01343 | -0.00029 |
| 1 | dynamic_selection | 4 | paired | -0.01743 | -0.00033 |
| 1 | equal_weights | 4 | paired | -0.01743 | -0.00033 |
| 1 | exhaustive_selection | 4 | paired | -0.01343 | -0.00029 |
| 1 | forward_selection | 4 | paired | -0.01343 | -0.00029 |
| 1 | learned_weights | 4 | paired | -0.01682 | -0.00029 |
| 1 | stacking | 4 | paired | +0.01837 | -0.00112 |
| 1 | threshold | 4 | paired | -0.01743 | -0.00033 |
| 1 | top_k | 4 | paired | -0.01343 | -0.00029 |
| 2 | backward_elimination | 3 | paired | -0.00189 | +0.00003 |
| 2 | best_party | 3 | paired | -0.00189 | +0.00003 |
| 2 | cost_aware | 3 | paired | -0.00189 | +0.00003 |
| 2 | diversity_selection | 3 | paired | -0.00189 | +0.00003 |
| 2 | dynamic_selection | 3 | paired | -0.01637 | -0.00047 |
| 2 | equal_weights | 3 | paired | -0.01596 | -0.00044 |
| 2 | exhaustive_selection | 3 | paired | -0.00189 | +0.00003 |
| 2 | forward_selection | 3 | paired | -0.00189 | +0.00003 |
| 2 | learned_weights | 3 | paired | -0.01048 | -0.00010 |
| 2 | stacking | 3 | paired | +0.02676 | -0.00073 |
| 2 | threshold | 3 | paired | -0.01596 | -0.00044 |
| 2 | top_k | 3 | paired | -0.00189 | +0.00003 |
| 6 | – | 4 | paired | -0.01343 | -0.00029 |
| 7 | backward_elimination | 5 | paired | -0.00128 | +0.00007 |
| 7 | best_party | 5 | paired | -0.00128 | +0.00007 |
| 7 | cost_aware | 5 | paired | -0.00128 | +0.00007 |
| 7 | diversity_selection | 5 | paired | -0.00128 | +0.00007 |
| 7 | dynamic_selection | 5 | paired | -0.01808 | -0.00011 |
| 7 | equal_weights | 5 | paired | -0.01808 | -0.00011 |
| 7 | exhaustive_selection | 5 | paired | -0.00128 | +0.00007 |
| 7 | forward_selection | 5 | paired | -0.00128 | +0.00007 |
| 7 | learned_weights | 5 | paired | -0.00698 | +0.00010 |
| 7 | stacking | 5 | paired | +0.02981 | -0.00062 |
| 7 | threshold | 5 | paired | -0.01808 | -0.00011 |
| 7 | top_k | 5 | paired | -0.00128 | +0.00007 |
| 8 | – | 5 | paired | -0.00128 | +0.00007 |
| 9 | – | 3 | paired | -0.00189 | +0.00003 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01715 | -0.00029 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02498 | -0.00082 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00553 | -0.00007 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01715 | -0.00029 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01142 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.8172 | – | backward_elimination 0.2750, best_party 0.2593, cost_aware 0.2539, diversity_selection 0.2913, dynamic_selection 0.4860, equal_weights 0.4688, exhaustive_selection 0.2413, forward_selection 0.2182, learned_weights 0.4326, stacking 0.4826, threshold 0.4766, top_k 0.2389 | – | – |
| 2 | – | – | 8.0651 | – | backward_elimination 0.2235, best_party 0.2798, cost_aware 0.2546, diversity_selection 0.2511, dynamic_selection 0.5075, equal_weights 0.4364, exhaustive_selection 0.2116, forward_selection 0.2126, learned_weights 0.4473, stacking 0.4395, threshold 0.4263, top_k 0.2187 | – | – |
| 3 | – | – | 8.4538 | 0.3587 | – | – | – |
| 4 | – | – | 9.2895 | 0.4006 | – | – | – |
| 5 | – | – | 9.4620 | 0.6196 | – | – | – |
| 6 | – | – | 0.0231 | 0.3972 | – | – | – |
| 7 | – | – | 7.2636 | – | backward_elimination 0.2372, best_party 0.2574, cost_aware 0.2230, diversity_selection 0.2162, dynamic_selection 0.4175, equal_weights 0.4239, exhaustive_selection 0.2279, forward_selection 0.2173, learned_weights 0.4109, stacking 0.4192, threshold 0.4189, top_k 0.2123 | – | – |
| 8 | – | – | 0.0211 | 0.3155 | – | – | – |
| 9 | – | – | 0.0255 | 0.3175 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
