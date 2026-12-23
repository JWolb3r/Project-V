# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48396 | 0.88400 |
| 3 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49126 | 0.88455 |
| 3 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 3 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49746 | 0.88488 |
| 3 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61434 | 0.89019 |
| 3 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59248 | 0.89141 |
| 3 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62583 | 0.88444 |
| 4 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 4 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54488 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59331 | 0.89163 |
| 7 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 7 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59986 | 0.89141 |
| 8 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61158 | 0.89130 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.16873 | +0.00487 |
| 2 | – | 9 | paired | -0.16492 | +0.00608 |
| 3 | backward_elimination | 6 | paired | +0.15689 | +0.00144 |
| 3 | best_party | 6 | paired | +0.15689 | +0.00144 |
| 3 | cost_aware | 6 | paired | +0.15689 | +0.00144 |
| 3 | diversity_selection | 6 | paired | +0.15689 | +0.00144 |
| 3 | dynamic_selection | 6 | paired | +0.01502 | +0.00100 |
| 3 | equal_weights | 6 | paired | +0.02233 | +0.00155 |
| 3 | exhaustive_selection | 6 | paired | +0.15689 | +0.00144 |
| 3 | forward_selection | 6 | paired | +0.15689 | +0.00144 |
| 3 | learned_weights | 6 | paired | +0.02852 | +0.00188 |
| 3 | stacking | 6 | paired | +0.14541 | +0.00719 |
| 3 | threshold | 6 | paired | +0.12355 | +0.00840 |
| 3 | top_k | 6 | paired | +0.15689 | +0.00144 |
| 4 | backward_elimination | 9 | paired | -0.16492 | +0.00608 |
| 4 | best_party | 9 | paired | -0.16492 | +0.00608 |
| 4 | cost_aware | 9 | paired | -0.16492 | +0.00608 |
| 4 | diversity_selection | 9 | paired | -0.16492 | +0.00608 |
| 4 | dynamic_selection | 9 | paired | -0.16492 | +0.00608 |
| 4 | equal_weights | 9 | paired | -0.16492 | +0.00608 |
| 4 | exhaustive_selection | 9 | paired | -0.16492 | +0.00608 |
| 4 | forward_selection | 9 | paired | -0.16492 | +0.00608 |
| 4 | learned_weights | 9 | paired | -0.16492 | +0.00608 |
| 4 | stacking | 9 | paired | -0.16492 | +0.00608 |
| 4 | threshold | 9 | paired | -0.16492 | +0.00608 |
| 4 | top_k | 9 | paired | -0.16492 | +0.00608 |
| 7 | backward_elimination | 5 | paired | -0.16873 | +0.00487 |
| 7 | best_party | 5 | paired | -0.03780 | +0.01327 |
| 7 | cost_aware | 5 | paired | -0.03780 | +0.01327 |
| 7 | diversity_selection | 5 | paired | -0.03780 | +0.01327 |
| 7 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 7 | equal_weights | 5 | paired | -0.16873 | +0.00487 |
| 7 | exhaustive_selection | 5 | paired | -0.03780 | +0.01327 |
| 7 | forward_selection | 5 | paired | -0.03780 | +0.01327 |
| 7 | learned_weights | 5 | paired | -0.09278 | +0.01084 |
| 7 | stacking | 5 | paired | -0.04436 | +0.01349 |
| 7 | threshold | 5 | paired | -0.03780 | +0.01327 |
| 7 | top_k | 5 | paired | -0.03780 | +0.01327 |
| 8 | – | 6 | paired | +0.14264 | +0.00829 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02639 | +0.00925 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07639 | +0.00627 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05892 | +0.00413 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10621 | +0.00398 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10377 | +0.00417 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06367 | +0.00641 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01528 | +0.00693 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02129 | +0.00892 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0191 | 0.0401 | – | 24576 | – |
| 2 | – | – | 0.0184 | 0.0387 | – | 1097728 | – |
| 3 | – | – | 112.5557 | – | backward_elimination 0.0259, best_party 0.0331, cost_aware 0.0300, diversity_selection 0.0415, dynamic_selection 0.1690, equal_weights 0.1340, exhaustive_selection 0.0325, forward_selection 0.0332, learned_weights 0.1308, stacking 0.1313, threshold 0.0714, top_k 0.0317 | 6823936 | – |
| 4 | – | – | 1.5689 | – | backward_elimination 0.0249, best_party 0.0336, cost_aware 0.0340, diversity_selection 0.0338, dynamic_selection 0.1678, equal_weights 0.2609, exhaustive_selection 0.0403, forward_selection 0.0251, learned_weights 0.1270, stacking 0.1586, threshold 0.1597, top_k 0.0337 | 6062080 | – |
| 5 | – | – | 28.8653 | 0.0640 | – | – | – |
| 6 | – | – | 0.4105 | 0.0651 | – | – | – |
| 7 | – | – | 51.1587 | – | backward_elimination 0.0385, best_party 0.0375, cost_aware 0.0364, diversity_selection 0.0385, dynamic_selection 0.1919, equal_weights 0.1598, exhaustive_selection 0.0399, forward_selection 0.0466, learned_weights 0.1606, stacking 0.1714, threshold 0.0429, top_k 0.0385 | 5603328 | – |
| 8 | – | – | 0.0163 | 0.0416 | – | 196608 | – |
| 9 | – | – | 26.1865 | 0.0732 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
