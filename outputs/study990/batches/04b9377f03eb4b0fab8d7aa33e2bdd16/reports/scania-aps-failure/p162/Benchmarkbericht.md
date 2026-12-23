# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87934 | 0.98931 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.87955 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85845 | 0.98775 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85845 | 0.98775 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85845 | 0.98775 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82793 | 0.98800 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89452 | 0.99125 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 3 | scania-aps-failure | neural_network | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89363 | 0.99113 |
| 4 | scania-aps-failure | neural_network | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.88020 | 0.98938 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85342 | 0.98700 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85342 | 0.98700 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.85342 | 0.98700 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.82379 | 0.98756 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89743 | 0.99106 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |
| 9 | scania-aps-failure | neural_network | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.89714 | 0.99100 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00054 | +0.00006 |
| 1 | best_party | 8 | paired | +0.00054 | +0.00006 |
| 1 | cost_aware | 8 | paired | +0.00054 | +0.00006 |
| 1 | diversity_selection | 8 | paired | +0.00054 | +0.00006 |
| 1 | dynamic_selection | 8 | paired | -0.38559 | -0.01275 |
| 1 | equal_weights | 8 | paired | -0.38559 | -0.01275 |
| 1 | exhaustive_selection | 8 | paired | +0.00054 | +0.00006 |
| 1 | forward_selection | 8 | paired | +0.00054 | +0.00006 |
| 1 | learned_weights | 8 | paired | -0.00032 | +0.00000 |
| 1 | stacking | 8 | paired | -0.00011 | +0.00006 |
| 1 | threshold | 8 | paired | +0.00054 | +0.00006 |
| 1 | top_k | 8 | paired | +0.00054 | +0.00006 |
| 2 | – | 7 | paired | -0.02503 | -0.00225 |
| 3 | backward_elimination | 7 | paired | +0.01014 | +0.00113 |
| 3 | best_party | 7 | paired | -0.02503 | -0.00225 |
| 3 | cost_aware | 7 | paired | -0.02503 | -0.00225 |
| 3 | diversity_selection | 7 | paired | +0.01014 | +0.00113 |
| 3 | dynamic_selection | 7 | paired | -0.05555 | -0.00200 |
| 3 | equal_weights | 7 | paired | +0.01014 | +0.00113 |
| 3 | exhaustive_selection | 7 | paired | +0.01014 | +0.00113 |
| 3 | forward_selection | 7 | paired | +0.01014 | +0.00113 |
| 3 | learned_weights | 7 | paired | +0.01014 | +0.00113 |
| 3 | stacking | 7 | paired | +0.01104 | +0.00125 |
| 3 | threshold | 7 | paired | +0.01014 | +0.00113 |
| 3 | top_k | 7 | paired | +0.01014 | +0.00113 |
| 4 | – | 8 | paired | +0.00054 | +0.00006 |
| 6 | – | 5 | paired | -0.02160 | -0.00213 |
| 9 | backward_elimination | 5 | paired | +0.02211 | +0.00187 |
| 9 | best_party | 5 | paired | -0.02160 | -0.00213 |
| 9 | cost_aware | 5 | paired | -0.02160 | -0.00213 |
| 9 | diversity_selection | 5 | paired | +0.02211 | +0.00187 |
| 9 | dynamic_selection | 5 | paired | -0.05124 | -0.00156 |
| 9 | equal_weights | 5 | paired | +0.02211 | +0.00187 |
| 9 | exhaustive_selection | 5 | paired | +0.02211 | +0.00187 |
| 9 | forward_selection | 5 | paired | +0.02211 | +0.00187 |
| 9 | learned_weights | 5 | paired | +0.02211 | +0.00187 |
| 9 | stacking | 5 | paired | +0.02241 | +0.00194 |
| 9 | threshold | 5 | paired | +0.02211 | +0.00187 |
| 9 | top_k | 5 | paired | +0.02211 | +0.00187 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11778 | -0.00325 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01064 | +0.00100 |
| neural_network | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01111 | +0.00108 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16413 | -0.00544 |
| neural_network | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 98.5202 | – | backward_elimination 0.3393, best_party 0.1400, cost_aware 0.0954, diversity_selection 0.1044, dynamic_selection 0.2406, equal_weights 0.2211, exhaustive_selection 0.0763, forward_selection 0.0685, learned_weights 0.2710, stacking 0.2155, threshold 0.0719, top_k 0.0742 | 23154688 | – |
| 2 | – | – | 0.0662 | 0.1739 | – | 4169728 | – |
| 3 | – | – | 268.9504 | – | backward_elimination 0.3452, best_party 0.0572, cost_aware 0.0613, diversity_selection 0.1980, dynamic_selection 0.1764, equal_weights 0.1940, exhaustive_selection 0.2432, forward_selection 0.1894, learned_weights 0.1905, stacking 0.2514, threshold 0.3172, top_k 0.2787 | 23461888 | – |
| 4 | – | – | 0.1007 | 0.2304 | – | 4411392 | – |
| 5 | – | – | 44.2694 | 0.3119 | – | – | – |
| 6 | – | – | 0.0497 | 0.1472 | – | 3833856 | – |
| 7 | – | – | 123.6100 | 0.1864 | – | – | – |
| 8 | – | – | 139.7629 | 0.2903 | – | – | – |
| 9 | – | – | 264.9436 | – | backward_elimination 0.1897, best_party 0.0676, cost_aware 0.0618, diversity_selection 0.4756, dynamic_selection 0.4696, equal_weights 0.4209, exhaustive_selection 0.5309, forward_selection 0.3388, learned_weights 0.2008, stacking 0.5740, threshold 0.4912, top_k 0.1784 | 22999040 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
