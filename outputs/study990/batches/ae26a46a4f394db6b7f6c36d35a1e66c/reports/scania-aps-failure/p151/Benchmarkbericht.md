# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86526 | 0.98850 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85944 | 0.98925 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86786 | 0.98969 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87475 | 0.98925 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85884 | 0.98919 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86786 | 0.98969 |
| 2 | scania-aps-failure | neural_network | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 3 | scania-aps-failure | neural_network | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87235 | 0.98894 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86409 | 0.98969 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87839 | 0.98875 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87164 | 0.98894 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86409 | 0.98969 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87839 | 0.98875 |
| 4 | scania-aps-failure | neural_network | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.98856 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86982 | 0.98869 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88184 | 0.98956 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88184 | 0.98956 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86096 | 0.98950 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88239 | 0.98962 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86096 | 0.98950 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 7 | scania-aps-failure | neural_network | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89077 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.01440 | -0.00081 |
| 2 | backward_elimination | 5 | paired | -0.00268 | -0.00019 |
| 2 | best_party | 5 | paired | -0.00268 | -0.00019 |
| 2 | cost_aware | 5 | paired | -0.00268 | -0.00019 |
| 2 | diversity_selection | 5 | paired | -0.00268 | -0.00019 |
| 2 | dynamic_selection | 5 | paired | -0.01559 | +0.00012 |
| 2 | equal_weights | 5 | paired | -0.00717 | +0.00056 |
| 2 | exhaustive_selection | 5 | paired | -0.00268 | -0.00019 |
| 2 | forward_selection | 5 | paired | -0.00268 | -0.00019 |
| 2 | learned_weights | 5 | paired | -0.00028 | +0.00012 |
| 2 | stacking | 5 | paired | -0.01619 | +0.00006 |
| 2 | threshold | 5 | paired | -0.00717 | +0.00056 |
| 2 | top_k | 5 | paired | -0.00268 | -0.00019 |
| 3 | – | 5 | paired | -0.00268 | -0.00019 |
| 4 | backward_elimination | 9 | paired | -0.01056 | -0.00075 |
| 4 | best_party | 9 | paired | -0.01056 | -0.00075 |
| 4 | cost_aware | 9 | paired | -0.01056 | -0.00075 |
| 4 | diversity_selection | 9 | paired | -0.01056 | -0.00075 |
| 4 | dynamic_selection | 9 | paired | -0.01557 | +0.00038 |
| 4 | equal_weights | 9 | paired | -0.00127 | -0.00056 |
| 4 | exhaustive_selection | 9 | paired | -0.01056 | -0.00075 |
| 4 | forward_selection | 9 | paired | -0.01056 | -0.00075 |
| 4 | learned_weights | 9 | paired | -0.00802 | -0.00038 |
| 4 | stacking | 9 | paired | -0.01557 | +0.00038 |
| 4 | threshold | 9 | paired | -0.00127 | -0.00056 |
| 4 | top_k | 9 | paired | -0.01056 | -0.00075 |
| 6 | – | 8 | paired | -0.01366 | -0.00131 |
| 7 | backward_elimination | 8 | paired | +0.00729 | +0.00000 |
| 7 | best_party | 8 | paired | -0.00164 | -0.00044 |
| 7 | cost_aware | 8 | paired | -0.00164 | -0.00044 |
| 7 | diversity_selection | 8 | paired | +0.00729 | +0.00000 |
| 7 | dynamic_selection | 8 | paired | -0.02252 | -0.00050 |
| 7 | equal_weights | 8 | paired | +0.00729 | +0.00000 |
| 7 | exhaustive_selection | 8 | paired | +0.00729 | +0.00000 |
| 7 | forward_selection | 8 | paired | +0.00729 | +0.00000 |
| 7 | learned_weights | 8 | paired | -0.00110 | -0.00038 |
| 7 | stacking | 8 | paired | -0.02252 | -0.00050 |
| 7 | threshold | 8 | paired | +0.00729 | +0.00000 |
| 7 | top_k | 8 | paired | +0.00729 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01809 | -0.00002 |
| neural_network | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00313 | -0.00021 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00039 | +0.00000 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01789 | +0.00000 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00031 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00496 | -0.00046 |
| neural_network | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00031 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00031 |
| neural_network | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00496 | -0.00046 |
| neural_network | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01025 | -0.00077 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00031 |
| neural_network | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00039 | +0.00000 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00031 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1476 | 0.1791 | – | 4210688 | – |
| 2 | – | – | 192.4999 | – | backward_elimination 0.2650, best_party 0.1829, cost_aware 0.4330, diversity_selection 0.0848, dynamic_selection 0.1724, equal_weights 0.2268, exhaustive_selection 0.1181, forward_selection 0.1099, learned_weights 0.2485, stacking 0.2483, threshold 0.4648, top_k 0.2486 | 24117248 | – |
| 3 | – | – | 0.1085 | 0.1866 | – | 4112384 | – |
| 4 | – | – | 127.5918 | – | backward_elimination 0.1642, best_party 0.1850, cost_aware 0.1510, diversity_selection 0.1240, dynamic_selection 0.1881, equal_weights 0.4909, exhaustive_selection 0.2300, forward_selection 0.0966, learned_weights 0.2715, stacking 0.1567, threshold 0.1839, top_k 0.0887 | 24129536 | – |
| 5 | – | – | 40.2256 | 0.1973 | – | – | – |
| 6 | – | – | 0.2672 | 0.1076 | – | 3588096 | – |
| 7 | – | – | 179.6386 | – | backward_elimination 0.4369, best_party 0.2460, cost_aware 0.2959, diversity_selection 0.4648, dynamic_selection 0.1850, equal_weights 0.2035, exhaustive_selection 0.2430, forward_selection 0.3051, learned_weights 0.2613, stacking 0.2416, threshold 0.3439, top_k 0.3623 | 23810048 | – |
| 8 | – | – | 120.7633 | 0.1811 | – | – | – |
| 9 | – | – | 132.4947 | 0.4095 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
