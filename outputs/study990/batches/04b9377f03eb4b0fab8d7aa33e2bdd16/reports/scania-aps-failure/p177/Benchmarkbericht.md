# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84486 | 0.98650 |
| 2 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85452 | 0.98738 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90262 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88012 | 0.98962 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90345 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90345 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.86190 | 0.98969 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90262 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90345 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90345 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90239 | 0.99194 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89634 | 0.99150 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90262 | 0.99187 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90345 | 0.99187 |
| 4 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84980 | 0.98675 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90755 | 0.99238 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.87001 | 0.98887 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88917 | 0.99025 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89420 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.85199 | 0.98925 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90755 | 0.99238 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90755 | 0.99238 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89420 | 0.99131 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90144 | 0.99181 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89511 | 0.99156 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90755 | 0.99238 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90755 | 0.99238 |
| 6 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90350 | 0.99194 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84486 | 0.98650 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84486 | 0.98650 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84486 | 0.98650 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84663 | 0.98875 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90350 | 0.99194 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90350 | 0.99194 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.84486 | 0.98650 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89421 | 0.99125 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89542 | 0.99144 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90350 | 0.99194 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90350 | 0.99194 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.03862 | -0.00350 |
| 2 | – | 9 | paired | -0.02514 | -0.00194 |
| 3 | backward_elimination | 6 | paired | +0.02759 | +0.00275 |
| 3 | best_party | 6 | paired | +0.00509 | +0.00050 |
| 3 | cost_aware | 6 | paired | +0.02842 | +0.00275 |
| 3 | diversity_selection | 6 | paired | +0.02842 | +0.00275 |
| 3 | dynamic_selection | 6 | paired | -0.01312 | +0.00056 |
| 3 | equal_weights | 6 | paired | +0.02759 | +0.00275 |
| 3 | exhaustive_selection | 6 | paired | +0.02842 | +0.00275 |
| 3 | forward_selection | 6 | paired | +0.02842 | +0.00275 |
| 3 | learned_weights | 6 | paired | +0.02736 | +0.00281 |
| 3 | stacking | 6 | paired | +0.02131 | +0.00238 |
| 3 | threshold | 6 | paired | +0.02759 | +0.00275 |
| 3 | top_k | 6 | paired | +0.02842 | +0.00275 |
| 4 | – | 6 | paired | -0.02523 | -0.00238 |
| 5 | backward_elimination | 9 | paired | +0.02789 | +0.00306 |
| 5 | best_party | 9 | paired | -0.00965 | -0.00044 |
| 5 | cost_aware | 9 | paired | +0.00951 | +0.00094 |
| 5 | diversity_selection | 9 | paired | +0.01455 | +0.00200 |
| 5 | dynamic_selection | 9 | paired | -0.02767 | -0.00006 |
| 5 | equal_weights | 9 | paired | +0.02789 | +0.00306 |
| 5 | exhaustive_selection | 9 | paired | +0.02789 | +0.00306 |
| 5 | forward_selection | 9 | paired | +0.01455 | +0.00200 |
| 5 | learned_weights | 9 | paired | +0.02178 | +0.00250 |
| 5 | stacking | 9 | paired | +0.01545 | +0.00225 |
| 5 | threshold | 9 | paired | +0.02789 | +0.00306 |
| 5 | top_k | 9 | paired | +0.02789 | +0.00306 |
| 7 | backward_elimination | 8 | paired | +0.02002 | +0.00194 |
| 7 | best_party | 8 | paired | -0.03862 | -0.00350 |
| 7 | cost_aware | 8 | paired | -0.03862 | -0.00350 |
| 7 | diversity_selection | 8 | paired | -0.03862 | -0.00350 |
| 7 | dynamic_selection | 8 | paired | -0.03685 | -0.00125 |
| 7 | equal_weights | 8 | paired | +0.02002 | +0.00194 |
| 7 | exhaustive_selection | 8 | paired | +0.02002 | +0.00194 |
| 7 | forward_selection | 8 | paired | -0.03862 | -0.00350 |
| 7 | learned_weights | 8 | paired | +0.01073 | +0.00125 |
| 7 | stacking | 8 | paired | +0.01194 | +0.00144 |
| 7 | threshold | 8 | paired | +0.02002 | +0.00194 |
| 7 | top_k | 8 | paired | +0.02002 | +0.00194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00145 | +0.00042 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01623 | +0.00202 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02517 | +0.00258 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01996 | +0.00219 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00023 | +0.00006 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02966 | -0.00260 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01439 | -0.00115 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02588 | -0.00025 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02544 | +0.00258 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02517 | +0.00258 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02517 | +0.00258 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00145 | +0.00042 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.02544 | +0.00258 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0501 | 0.1453 | – | 4231168 | – |
| 2 | – | – | 0.0492 | 0.1619 | – | 4382720 | – |
| 3 | – | – | 393.5060 | – | backward_elimination 0.6580, best_party 0.1142, cost_aware 0.1851, diversity_selection 0.1443, dynamic_selection 0.2901, equal_weights 0.3416, exhaustive_selection 0.3666, forward_selection 0.2915, learned_weights 0.2087, stacking 0.6723, threshold 0.6364, top_k 0.4996 | 23678976 | – |
| 4 | – | – | 0.0481 | 0.1835 | – | 4345856 | – |
| 5 | – | – | 375.8136 | – | backward_elimination 0.5257, best_party 0.0877, cost_aware 0.2101, diversity_selection 0.3418, dynamic_selection 0.5421, equal_weights 0.6172, exhaustive_selection 0.5230, forward_selection 0.1495, learned_weights 0.3275, stacking 0.3269, threshold 0.3600, top_k 0.4010 | 23285760 | – |
| 6 | – | – | 38.0498 | 0.3231 | – | – | – |
| 7 | – | – | 388.7289 | – | backward_elimination 0.2646, best_party 0.0638, cost_aware 0.0581, diversity_selection 0.0441, dynamic_selection 0.2166, equal_weights 0.3659, exhaustive_selection 0.3631, forward_selection 0.0943, learned_weights 0.3856, stacking 0.3566, threshold 0.3514, top_k 0.3517 | 24018944 | – |
| 8 | – | – | 102.6257 | 0.3534 | – | – | – |
| 9 | – | – | 122.3624 | 0.2597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
