# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58721 | 0.89196 |
| 1 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60935 | 0.89119 |
| 1 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 1 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60802 | 0.89052 |
| 1 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61061 | 0.88964 |
| 1 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60935 | 0.89119 |
| 1 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62648 | 0.88643 |
| 2 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54124 | 0.88721 |
| 3 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60878 | 0.88897 |
| 3 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 3 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60878 | 0.88897 |
| 3 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60912 | 0.88754 |
| 3 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60878 | 0.88897 |
| 3 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64259 | 0.88212 |
| 4 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 5 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58039 | 0.88068 |
| 8 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |
| 9 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60898 | 0.88698 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01118 | +0.00829 |
| 1 | best_party | 4 | paired | -0.01118 | +0.00829 |
| 1 | cost_aware | 4 | paired | -0.01118 | +0.00829 |
| 1 | diversity_selection | 4 | paired | -0.01118 | +0.00829 |
| 1 | dynamic_selection | 4 | paired | -0.05046 | +0.01382 |
| 1 | equal_weights | 4 | paired | -0.02832 | +0.01305 |
| 1 | exhaustive_selection | 4 | paired | -0.01118 | +0.00829 |
| 1 | forward_selection | 4 | paired | -0.01118 | +0.00829 |
| 1 | learned_weights | 4 | paired | -0.02964 | +0.01239 |
| 1 | stacking | 4 | paired | -0.02706 | +0.01150 |
| 1 | threshold | 4 | paired | -0.02832 | +0.01305 |
| 1 | top_k | 4 | paired | -0.01118 | +0.00829 |
| 2 | – | 8 | paired | -0.16492 | +0.00608 |
| 3 | backward_elimination | 6 | paired | +0.17366 | -0.00088 |
| 3 | best_party | 6 | paired | +0.17366 | -0.00088 |
| 3 | cost_aware | 6 | paired | +0.17366 | -0.00088 |
| 3 | diversity_selection | 6 | paired | +0.17366 | -0.00088 |
| 3 | dynamic_selection | 6 | paired | +0.07231 | +0.00420 |
| 3 | equal_weights | 6 | paired | +0.13985 | +0.00597 |
| 3 | exhaustive_selection | 6 | paired | +0.17366 | -0.00088 |
| 3 | forward_selection | 6 | paired | +0.17366 | -0.00088 |
| 3 | learned_weights | 6 | paired | +0.13985 | +0.00597 |
| 3 | stacking | 6 | paired | +0.14019 | +0.00453 |
| 3 | threshold | 6 | paired | +0.13985 | +0.00597 |
| 3 | top_k | 6 | paired | +0.17366 | -0.00088 |
| 5 | backward_elimination | 8 | paired | -0.16492 | +0.00608 |
| 5 | best_party | 8 | paired | -0.16492 | +0.00608 |
| 5 | cost_aware | 8 | paired | -0.16492 | +0.00608 |
| 5 | diversity_selection | 8 | paired | -0.16492 | +0.00608 |
| 5 | dynamic_selection | 8 | paired | -0.16492 | +0.00608 |
| 5 | equal_weights | 8 | paired | -0.16492 | +0.00608 |
| 5 | exhaustive_selection | 8 | paired | -0.16492 | +0.00608 |
| 5 | forward_selection | 8 | paired | -0.16492 | +0.00608 |
| 5 | learned_weights | 8 | paired | -0.16492 | +0.00608 |
| 5 | stacking | 8 | paired | -0.16492 | +0.00608 |
| 5 | threshold | 8 | paired | -0.16492 | +0.00608 |
| 5 | top_k | 8 | paired | -0.16492 | +0.00608 |
| 7 | – | 6 | paired | +0.11145 | -0.00232 |
| 9 | – | 4 | paired | -0.02869 | +0.00885 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01780 | +0.00837 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02738 | +0.00420 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04769 | +0.00804 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01824 | +0.00815 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01726 | +0.00737 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00081 | +0.00450 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01780 | +0.00837 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 38.5879 | – | backward_elimination 0.0469, best_party 0.0498, cost_aware 0.0574, diversity_selection 0.0482, dynamic_selection 0.0861, equal_weights 0.1356, exhaustive_selection 0.0916, forward_selection 0.0505, learned_weights 0.0967, stacking 0.0957, threshold 0.1070, top_k 0.0506 | 5652480 | – |
| 2 | – | – | 0.0348 | 0.0517 | – | 1208320 | – |
| 3 | – | – | 39.0282 | – | backward_elimination 0.0665, best_party 0.0700, cost_aware 0.0561, diversity_selection 0.0615, dynamic_selection 0.1316, equal_weights 0.1035, exhaustive_selection 0.0516, forward_selection 0.0684, learned_weights 0.0858, stacking 0.1013, threshold 0.1741, top_k 0.0490 | 5472256 | – |
| 4 | – | – | 21.7442 | 0.0498 | – | – | – |
| 5 | – | – | 0.4896 | – | backward_elimination 0.0362, best_party 0.0440, cost_aware 0.0507, diversity_selection 0.0585, dynamic_selection 0.0902, equal_weights 0.1042, exhaustive_selection 0.0496, forward_selection 0.0650, learned_weights 0.1117, stacking 0.1397, threshold 0.1043, top_k 0.0536 | 6209536 | – |
| 6 | – | – | 0.2914 | 0.0589 | – | – | – |
| 7 | – | – | 0.0180 | 0.0430 | – | 225280 | – |
| 8 | – | – | 21.2961 | 0.0473 | – | – | – |
| 9 | – | – | 0.0174 | 0.0433 | – | 413696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
