# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85342 | 0.98700 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87934 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.87955 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85342 | 0.98700 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85342 | 0.98700 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82379 | 0.98756 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89743 | 0.99106 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 3 | scania-aps-failure | neural_network | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89714 | 0.99100 |
| 4 | scania-aps-failure | neural_network | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.88020 | 0.98938 |
| 5 | scania-aps-failure | neural_network | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85845 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85845 | 0.98775 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.85845 | 0.98775 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82793 | 0.98800 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89452 | 0.99125 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.89363 | 0.99113 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02160 | -0.00213 |
| 2 | backward_elimination | 8 | paired | +0.00054 | +0.00006 |
| 2 | best_party | 8 | paired | +0.00054 | +0.00006 |
| 2 | cost_aware | 8 | paired | +0.00054 | +0.00006 |
| 2 | diversity_selection | 8 | paired | +0.00054 | +0.00006 |
| 2 | dynamic_selection | 8 | paired | -0.38559 | -0.01275 |
| 2 | equal_weights | 8 | paired | -0.38559 | -0.01275 |
| 2 | exhaustive_selection | 8 | paired | +0.00054 | +0.00006 |
| 2 | forward_selection | 8 | paired | +0.00054 | +0.00006 |
| 2 | learned_weights | 8 | paired | -0.00032 | +0.00000 |
| 2 | stacking | 8 | paired | -0.00011 | +0.00006 |
| 2 | threshold | 8 | paired | +0.00054 | +0.00006 |
| 2 | top_k | 8 | paired | +0.00054 | +0.00006 |
| 3 | backward_elimination | 6 | paired | +0.02211 | +0.00187 |
| 3 | best_party | 6 | paired | -0.02160 | -0.00213 |
| 3 | cost_aware | 6 | paired | -0.02160 | -0.00213 |
| 3 | diversity_selection | 6 | paired | +0.02211 | +0.00187 |
| 3 | dynamic_selection | 6 | paired | -0.05124 | -0.00156 |
| 3 | equal_weights | 6 | paired | +0.02211 | +0.00187 |
| 3 | exhaustive_selection | 6 | paired | +0.02211 | +0.00187 |
| 3 | forward_selection | 6 | paired | +0.02211 | +0.00187 |
| 3 | learned_weights | 6 | paired | +0.02211 | +0.00187 |
| 3 | stacking | 6 | paired | +0.02241 | +0.00194 |
| 3 | threshold | 6 | paired | +0.02211 | +0.00187 |
| 3 | top_k | 6 | paired | +0.02211 | +0.00187 |
| 4 | – | 8 | paired | +0.00054 | +0.00006 |
| 5 | – | 7 | paired | -0.02503 | -0.00225 |
| 9 | backward_elimination | 7 | paired | +0.01014 | +0.00113 |
| 9 | best_party | 7 | paired | -0.02503 | -0.00225 |
| 9 | cost_aware | 7 | paired | -0.02503 | -0.00225 |
| 9 | diversity_selection | 7 | paired | +0.01014 | +0.00113 |
| 9 | dynamic_selection | 7 | paired | -0.05555 | -0.00200 |
| 9 | equal_weights | 7 | paired | +0.01014 | +0.00113 |
| 9 | exhaustive_selection | 7 | paired | +0.01014 | +0.00113 |
| 9 | forward_selection | 7 | paired | +0.01014 | +0.00113 |
| 9 | learned_weights | 7 | paired | +0.01014 | +0.00113 |
| 9 | stacking | 7 | paired | +0.01104 | +0.00125 |
| 9 | threshold | 7 | paired | +0.01014 | +0.00113 |
| 9 | top_k | 7 | paired | +0.01014 | +0.00113 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16413 | -0.00544 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11778 | -0.00325 |
| neural_network | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01111 | +0.00108 |
| neural_network | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |
| neural_network | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |
| neural_network | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01093 | +0.00102 |
| neural_network | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01064 | +0.00100 |
| neural_network | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01537 | -0.00144 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0577 | 0.1571 | – | 3907584 | – |
| 2 | – | – | 92.8968 | – | backward_elimination 0.1022, best_party 0.2297, cost_aware 0.1519, diversity_selection 0.0987, dynamic_selection 0.2050, equal_weights 0.2427, exhaustive_selection 0.0997, forward_selection 0.1225, learned_weights 0.2393, stacking 0.1821, threshold 0.0628, top_k 0.1015 | 23941120 | – |
| 3 | – | – | 258.6679 | – | backward_elimination 0.6680, best_party 0.0879, cost_aware 0.0522, diversity_selection 0.1474, dynamic_selection 0.1603, equal_weights 0.1698, exhaustive_selection 0.1773, forward_selection 0.2051, learned_weights 0.1628, stacking 0.1956, threshold 0.4096, top_k 0.2796 | 23957504 | – |
| 4 | – | – | 0.0786 | 0.1865 | – | 4636672 | – |
| 5 | – | – | 0.0668 | 0.2709 | – | 4161536 | – |
| 6 | – | – | 47.1305 | 0.4250 | – | – | – |
| 7 | – | – | 129.1477 | 0.3886 | – | – | – |
| 8 | – | – | 134.9076 | 0.4655 | – | – | – |
| 9 | – | – | 261.0619 | – | backward_elimination 0.4686, best_party 0.1688, cost_aware 0.1585, diversity_selection 0.4444, dynamic_selection 0.4633, equal_weights 0.3992, exhaustive_selection 0.2892, forward_selection 0.4930, learned_weights 0.2791, stacking 0.2451, threshold 0.1962, top_k 0.2407 | 23810048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
