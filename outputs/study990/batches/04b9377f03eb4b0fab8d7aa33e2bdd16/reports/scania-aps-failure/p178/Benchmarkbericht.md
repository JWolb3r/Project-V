# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90350 | 0.99194 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84486 | 0.98650 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84486 | 0.98650 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84486 | 0.98650 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84663 | 0.98875 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90350 | 0.99194 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90350 | 0.99194 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84486 | 0.98650 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89421 | 0.99125 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89542 | 0.99144 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90350 | 0.99194 |
| 1 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90350 | 0.99194 |
| 2 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84486 | 0.98650 |
| 3 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85452 | 0.98738 |
| 4 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84980 | 0.98675 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90262 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88012 | 0.98962 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90345 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90345 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86190 | 0.98969 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90262 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90345 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90345 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90239 | 0.99194 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89634 | 0.99150 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90262 | 0.99187 |
| 5 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90345 | 0.99187 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90755 | 0.99238 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87001 | 0.98887 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88917 | 0.99025 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89420 | 0.99131 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85199 | 0.98925 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90755 | 0.99238 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90755 | 0.99238 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89420 | 0.99131 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90144 | 0.99181 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89511 | 0.99156 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90755 | 0.99238 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.90755 | 0.99238 |
| 7 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.02002 | +0.00194 |
| 1 | best_party | 8 | paired | -0.03862 | -0.00350 |
| 1 | cost_aware | 8 | paired | -0.03862 | -0.00350 |
| 1 | diversity_selection | 8 | paired | -0.03862 | -0.00350 |
| 1 | dynamic_selection | 8 | paired | -0.03685 | -0.00125 |
| 1 | equal_weights | 8 | paired | +0.02002 | +0.00194 |
| 1 | exhaustive_selection | 8 | paired | +0.02002 | +0.00194 |
| 1 | forward_selection | 8 | paired | -0.03862 | -0.00350 |
| 1 | learned_weights | 8 | paired | +0.01073 | +0.00125 |
| 1 | stacking | 8 | paired | +0.01194 | +0.00144 |
| 1 | threshold | 8 | paired | +0.02002 | +0.00194 |
| 1 | top_k | 8 | paired | +0.02002 | +0.00194 |
| 2 | – | 8 | paired | -0.03862 | -0.00350 |
| 3 | – | 9 | paired | -0.02514 | -0.00194 |
| 4 | – | 7 | paired | -0.02523 | -0.00238 |
| 5 | backward_elimination | 7 | paired | +0.02759 | +0.00275 |
| 5 | best_party | 7 | paired | +0.00509 | +0.00050 |
| 5 | cost_aware | 7 | paired | +0.02842 | +0.00275 |
| 5 | diversity_selection | 7 | paired | +0.02842 | +0.00275 |
| 5 | dynamic_selection | 7 | paired | -0.01312 | +0.00056 |
| 5 | equal_weights | 7 | paired | +0.02759 | +0.00275 |
| 5 | exhaustive_selection | 7 | paired | +0.02842 | +0.00275 |
| 5 | forward_selection | 7 | paired | +0.02842 | +0.00275 |
| 5 | learned_weights | 7 | paired | +0.02736 | +0.00281 |
| 5 | stacking | 7 | paired | +0.02131 | +0.00238 |
| 5 | threshold | 7 | paired | +0.02759 | +0.00275 |
| 5 | top_k | 7 | paired | +0.02842 | +0.00275 |
| 6 | backward_elimination | 9 | paired | +0.02789 | +0.00306 |
| 6 | best_party | 9 | paired | -0.00965 | -0.00044 |
| 6 | cost_aware | 9 | paired | +0.00951 | +0.00094 |
| 6 | diversity_selection | 9 | paired | +0.01455 | +0.00200 |
| 6 | dynamic_selection | 9 | paired | -0.02767 | -0.00006 |
| 6 | equal_weights | 9 | paired | +0.02789 | +0.00306 |
| 6 | exhaustive_selection | 9 | paired | +0.02789 | +0.00306 |
| 6 | forward_selection | 9 | paired | +0.01455 | +0.00200 |
| 6 | learned_weights | 9 | paired | +0.02178 | +0.00250 |
| 6 | stacking | 9 | paired | +0.01545 | +0.00225 |
| 6 | threshold | 9 | paired | +0.02789 | +0.00306 |
| 6 | top_k | 9 | paired | +0.02789 | +0.00306 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02517 | +0.00258 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02588 | -0.00025 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02544 | +0.00258 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01996 | +0.00219 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.01623 | +0.00202 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02544 | +0.00258 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01439 | -0.00115 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02966 | -0.00260 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02517 | +0.00258 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00145 | +0.00042 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00145 | +0.00042 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00023 | +0.00006 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.02517 | +0.00258 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 358.8251 | – | backward_elimination 0.3815, best_party 0.0465, cost_aware 0.0459, diversity_selection 0.1343, dynamic_selection 0.2998, equal_weights 0.3044, exhaustive_selection 0.3448, forward_selection 0.1046, learned_weights 0.6561, stacking 0.6315, threshold 0.5474, top_k 0.2960 | 22573056 | – |
| 2 | – | – | 0.0308 | 0.0885 | – | 4829184 | – |
| 3 | – | – | 0.0693 | 0.1665 | – | 4767744 | – |
| 4 | – | – | 0.0346 | 0.0932 | – | 2863104 | – |
| 5 | – | – | 389.6210 | – | backward_elimination 0.3899, best_party 0.0822, cost_aware 0.2195, diversity_selection 0.1330, dynamic_selection 0.3309, equal_weights 0.2341, exhaustive_selection 0.1564, forward_selection 0.1625, learned_weights 0.2341, stacking 0.4032, threshold 0.2336, top_k 0.1685 | 23879680 | – |
| 6 | – | – | 365.1113 | – | backward_elimination 0.4803, best_party 0.1132, cost_aware 0.2112, diversity_selection 0.2185, dynamic_selection 0.3966, equal_weights 0.2825, exhaustive_selection 0.2827, forward_selection 0.4738, learned_weights 0.5885, stacking 0.3670, threshold 0.3400, top_k 0.6083 | 22974464 | – |
| 7 | – | – | 39.2207 | 0.2005 | – | – | – |
| 8 | – | – | 118.9449 | 0.5391 | – | – | – |
| 9 | – | – | 131.8207 | 0.2855 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
