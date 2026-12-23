# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89451 | 0.99131 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87516 | 0.98938 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89543 | 0.99113 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89451 | 0.99131 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86635 | 0.98987 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89781 | 0.99144 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88537 | 0.99031 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89451 | 0.99131 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88972 | 0.99081 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89542 | 0.99138 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89781 | 0.99144 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88537 | 0.99031 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88817 | 0.99075 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84764 | 0.98669 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84764 | 0.98669 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84764 | 0.98669 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84622 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89632 | 0.99131 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88817 | 0.99075 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84764 | 0.98669 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89692 | 0.99138 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89573 | 0.99131 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89632 | 0.99131 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88806 | 0.99050 |
| 3 | scania-aps-failure | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.84853 | 0.98700 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.86617 | 0.98787 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90773 | 0.99231 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.87757 | 0.98938 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.88929 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90773 | 0.99231 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85212 | 0.98931 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89301 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90773 | 0.99231 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90773 | 0.99231 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89814 | 0.99156 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89664 | 0.99150 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.89301 | 0.99113 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.90773 | 0.99231 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.85390 | 0.98813 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.01948 | +0.00219 |
| 1 | best_party | 4 | paired | +0.00013 | +0.00025 |
| 1 | cost_aware | 4 | paired | +0.02040 | +0.00200 |
| 1 | diversity_selection | 4 | paired | +0.01948 | +0.00219 |
| 1 | dynamic_selection | 4 | paired | -0.00868 | +0.00075 |
| 1 | equal_weights | 4 | paired | +0.02278 | +0.00231 |
| 1 | exhaustive_selection | 4 | paired | +0.01034 | +0.00119 |
| 1 | forward_selection | 4 | paired | +0.01948 | +0.00219 |
| 1 | learned_weights | 4 | paired | +0.01470 | +0.00169 |
| 1 | stacking | 4 | paired | +0.02040 | +0.00225 |
| 1 | threshold | 4 | paired | +0.02278 | +0.00231 |
| 1 | top_k | 4 | paired | +0.01034 | +0.00119 |
| 2 | backward_elimination | 7 | paired | +0.00469 | +0.00075 |
| 2 | best_party | 7 | paired | -0.03584 | -0.00331 |
| 2 | cost_aware | 7 | paired | -0.03584 | -0.00331 |
| 2 | diversity_selection | 7 | paired | -0.03584 | -0.00331 |
| 2 | dynamic_selection | 7 | paired | -0.03726 | -0.00119 |
| 2 | equal_weights | 7 | paired | +0.01284 | +0.00131 |
| 2 | exhaustive_selection | 7 | paired | +0.00469 | +0.00075 |
| 2 | forward_selection | 7 | paired | -0.03584 | -0.00331 |
| 2 | learned_weights | 7 | paired | +0.01344 | +0.00138 |
| 2 | stacking | 7 | paired | +0.01224 | +0.00131 |
| 2 | threshold | 7 | paired | +0.01284 | +0.00131 |
| 2 | top_k | 7 | paired | +0.00458 | +0.00050 |
| 3 | – | 8 | paired | -0.03113 | -0.00231 |
| 5 | – | 4 | paired | -0.00886 | -0.00125 |
| 6 | backward_elimination | 8 | paired | +0.02807 | +0.00300 |
| 6 | best_party | 8 | paired | -0.00209 | +0.00006 |
| 6 | cost_aware | 8 | paired | +0.00963 | +0.00075 |
| 6 | diversity_selection | 8 | paired | +0.02807 | +0.00300 |
| 6 | dynamic_selection | 8 | paired | -0.02754 | +0.00000 |
| 6 | equal_weights | 8 | paired | +0.01335 | +0.00181 |
| 6 | exhaustive_selection | 8 | paired | +0.02807 | +0.00300 |
| 6 | forward_selection | 8 | paired | +0.02807 | +0.00300 |
| 6 | learned_weights | 8 | paired | +0.01848 | +0.00225 |
| 6 | stacking | 8 | paired | +0.01698 | +0.00219 |
| 6 | threshold | 8 | paired | +0.01335 | +0.00181 |
| 6 | top_k | 8 | paired | +0.02807 | +0.00300 |
| 9 | – | 7 | paired | -0.02959 | -0.00187 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00390 | +0.00063 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00390 | +0.00063 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01741 | +0.00198 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01260 | -0.00100 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01633 | +0.00181 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01633 | +0.00181 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02449 | -0.00015 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02319 | -0.00181 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01554 | +0.00177 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01436 | +0.00165 |
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01654 | +0.00192 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00194 | -0.00019 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01433 | +0.00156 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 388.3869 | – | backward_elimination 0.2149, best_party 0.0457, cost_aware 0.2465, diversity_selection 0.2449, dynamic_selection 0.3796, equal_weights 0.2530, exhaustive_selection 0.1762, forward_selection 0.2334, learned_weights 0.3430, stacking 0.2657, threshold 0.2878, top_k 0.1816 | 24432640 | – |
| 2 | – | – | 312.7430 | – | backward_elimination 0.2405, best_party 0.0585, cost_aware 0.0443, diversity_selection 0.0487, dynamic_selection 0.2643, equal_weights 0.2755, exhaustive_selection 0.1901, forward_selection 0.0468, learned_weights 0.2437, stacking 0.2451, threshold 0.2765, top_k 0.2647 | 23478272 | – |
| 3 | – | – | 0.0660 | 0.1614 | – | 3670016 | – |
| 4 | – | – | 35.7485 | 0.4329 | – | – | – |
| 5 | – | – | 0.0537 | 0.1656 | – | 3805184 | – |
| 6 | – | – | 393.7928 | – | backward_elimination 0.3166, best_party 0.0830, cost_aware 0.1383, diversity_selection 0.2827, dynamic_selection 0.3904, equal_weights 0.3111, exhaustive_selection 0.2379, forward_selection 0.4135, learned_weights 0.5600, stacking 0.4617, threshold 0.2328, top_k 0.4213 | 23646208 | – |
| 7 | – | – | 120.8179 | 0.4288 | – | – | – |
| 8 | – | – | 117.8518 | 0.2355 | – | – | – |
| 9 | – | – | 0.0588 | 0.1638 | – | 4005888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
