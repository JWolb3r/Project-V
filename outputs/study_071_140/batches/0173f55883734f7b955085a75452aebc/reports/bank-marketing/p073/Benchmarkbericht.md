# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49878 | 0.87946 |
| 2 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 3 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50671 | 0.88223 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50935 | 0.88134 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47367 | 0.88322 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48306 | 0.88400 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57772 | 0.89052 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62044 | 0.89108 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 7 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47940 | 0.88389 |
| 7 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49950 | 0.88555 |
| 7 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52487 | 0.88721 |
| 7 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62247 | 0.89152 |
| 7 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 7 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62081 | 0.89019 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47570 | 0.88378 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49059 | 0.88499 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57776 | 0.89174 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63368 | 0.89351 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61106 | 0.89130 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.10911 | -0.01272 |
| 3 | – | 6 | paired | -0.09378 | -0.00829 |
| 4 | – | 9 | paired | -0.11051 | -0.01327 |
| 5 | backward_elimination | 2 | paired | -0.01431 | -0.00133 |
| 5 | best_party | 2 | paired | -0.01431 | -0.00133 |
| 5 | cost_aware | 2 | paired | -0.01431 | -0.00133 |
| 5 | diversity_selection | 2 | paired | -0.01431 | -0.00133 |
| 5 | dynamic_selection | 2 | paired | -0.13422 | -0.00896 |
| 5 | equal_weights | 2 | paired | -0.12483 | -0.00818 |
| 5 | exhaustive_selection | 2 | paired | -0.01431 | -0.00133 |
| 5 | forward_selection | 2 | paired | -0.01431 | -0.00133 |
| 5 | learned_weights | 2 | paired | -0.03017 | -0.00166 |
| 5 | stacking | 2 | paired | +0.01255 | -0.00111 |
| 5 | threshold | 2 | paired | -0.01431 | -0.00133 |
| 5 | top_k | 2 | paired | -0.01431 | -0.00133 |
| 7 | backward_elimination | 9 | paired | +0.00095 | -0.00442 |
| 7 | best_party | 9 | paired | +0.00095 | -0.00442 |
| 7 | cost_aware | 9 | paired | +0.00095 | -0.00442 |
| 7 | diversity_selection | 9 | paired | +0.00095 | -0.00442 |
| 7 | dynamic_selection | 9 | paired | -0.14046 | -0.01073 |
| 7 | equal_weights | 9 | paired | -0.12035 | -0.00907 |
| 7 | exhaustive_selection | 9 | paired | +0.00095 | -0.00442 |
| 7 | forward_selection | 9 | paired | +0.00095 | -0.00442 |
| 7 | learned_weights | 9 | paired | -0.09499 | -0.00741 |
| 7 | stacking | 9 | paired | +0.00261 | -0.00310 |
| 7 | threshold | 9 | paired | +0.00095 | -0.00442 |
| 7 | top_k | 9 | paired | +0.00095 | -0.00442 |
| 8 | backward_elimination | 6 | paired | +0.01057 | +0.00077 |
| 8 | best_party | 6 | paired | +0.01057 | +0.00077 |
| 8 | cost_aware | 6 | paired | +0.01057 | +0.00077 |
| 8 | diversity_selection | 6 | paired | +0.01057 | +0.00077 |
| 8 | dynamic_selection | 6 | paired | -0.12479 | -0.00675 |
| 8 | equal_weights | 6 | paired | -0.10990 | -0.00553 |
| 8 | exhaustive_selection | 6 | paired | +0.01057 | +0.00077 |
| 8 | forward_selection | 6 | paired | +0.01057 | +0.00077 |
| 8 | learned_weights | 6 | paired | -0.02273 | +0.00122 |
| 8 | stacking | 6 | paired | +0.03319 | +0.00299 |
| 8 | threshold | 6 | paired | +0.01057 | +0.00077 |
| 8 | top_k | 6 | paired | +0.01057 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04930 | -0.00262 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10447 | -0.01143 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11836 | -0.00759 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13316 | -0.00881 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01611 | -0.00041 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | -0.00166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0200 | 0.0547 | – | – | – |
| 2 | – | – | 0.9049 | 0.0587 | – | – | – |
| 3 | – | – | 0.0209 | 0.0589 | – | – | – |
| 4 | – | – | 0.0196 | 0.0565 | – | – | – |
| 5 | – | – | 1.6091 | – | backward_elimination 0.0420, best_party 0.0409, cost_aware 0.0405, diversity_selection 0.0402, dynamic_selection 0.1325, equal_weights 0.1304, exhaustive_selection 0.0391, forward_selection 0.0401, learned_weights 0.1468, stacking 0.1315, threshold 0.0410, top_k 0.0409 | – | – |
| 6 | – | – | 0.9330 | 0.0561 | – | – | – |
| 7 | – | – | 1.7211 | – | backward_elimination 0.0393, best_party 0.0383, cost_aware 0.0385, diversity_selection 0.0384, dynamic_selection 0.1417, equal_weights 0.1423, exhaustive_selection 0.0371, forward_selection 0.0382, learned_weights 0.1413, stacking 0.1430, threshold 0.0379, top_k 0.0376 | – | – |
| 8 | – | – | 1.6714 | – | backward_elimination 0.0451, best_party 0.0451, cost_aware 0.0444, diversity_selection 0.0444, dynamic_selection 0.1373, equal_weights 0.1379, exhaustive_selection 0.0440, forward_selection 0.0446, learned_weights 0.1390, stacking 0.1473, threshold 0.0448, top_k 0.0468 | – | – |
| 9 | – | – | 0.9068 | 0.0542 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
