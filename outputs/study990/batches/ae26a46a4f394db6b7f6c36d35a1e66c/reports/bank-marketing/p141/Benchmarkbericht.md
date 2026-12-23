# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46987 | 0.88300 |
| 1 | bank-marketing | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48592 | 0.88444 |
| 1 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57425 | 0.89141 |
| 1 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61563 | 0.89207 |
| 1 | bank-marketing | xgboost | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59157 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 3 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 4 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 5 | bank-marketing | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47666 | 0.88389 |
| 5 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 5 | bank-marketing | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57581 | 0.89229 |
| 5 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62135 | 0.89141 |
| 5 | bank-marketing | xgboost | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58467 | 0.89296 |
| 5 | bank-marketing | xgboost | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61096 | 0.89251 |
| 6 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46987 | 0.88300 |
| 6 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56176 | 0.89141 |
| 6 | bank-marketing | xgboost | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60990 | 0.89251 |
| 6 | bank-marketing | xgboost | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58810 | 0.89384 |
| 6 | bank-marketing | xgboost | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61186 | 0.89196 |
| 7 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 8 | bank-marketing | xgboost | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49848 | 0.88201 |
| 9 | bank-marketing | xgboost | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51839 | 0.88112 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.01695 | +0.00077 |
| 1 | best_party | 4 | paired | -0.01695 | +0.00077 |
| 1 | cost_aware | 4 | paired | -0.01695 | +0.00077 |
| 1 | diversity_selection | 4 | paired | -0.01695 | +0.00077 |
| 1 | dynamic_selection | 4 | paired | -0.15801 | -0.00785 |
| 1 | equal_weights | 4 | paired | -0.14196 | -0.00641 |
| 1 | exhaustive_selection | 4 | paired | -0.01695 | +0.00077 |
| 1 | forward_selection | 4 | paired | -0.01695 | +0.00077 |
| 1 | learned_weights | 4 | paired | -0.05363 | +0.00055 |
| 1 | stacking | 4 | paired | -0.01225 | +0.00122 |
| 1 | threshold | 4 | paired | -0.03632 | +0.00077 |
| 1 | top_k | 4 | paired | -0.01695 | +0.00077 |
| 2 | – | 3 | paired | -0.03420 | -0.00111 |
| 5 | backward_elimination | 3 | paired | -0.03420 | -0.00111 |
| 5 | best_party | 3 | paired | -0.03420 | -0.00111 |
| 5 | cost_aware | 3 | paired | -0.03420 | -0.00111 |
| 5 | diversity_selection | 3 | paired | -0.03420 | -0.00111 |
| 5 | dynamic_selection | 3 | paired | -0.17623 | -0.01062 |
| 5 | equal_weights | 3 | paired | -0.16850 | -0.00973 |
| 5 | exhaustive_selection | 3 | paired | -0.03420 | -0.00111 |
| 5 | forward_selection | 3 | paired | -0.03420 | -0.00111 |
| 5 | learned_weights | 3 | paired | -0.06935 | -0.00133 |
| 5 | stacking | 3 | paired | -0.02381 | -0.00221 |
| 5 | threshold | 3 | paired | -0.06049 | -0.00066 |
| 5 | top_k | 3 | paired | -0.03420 | -0.00111 |
| 6 | backward_elimination | 7 | paired | -0.03258 | -0.00243 |
| 6 | best_party | 7 | paired | -0.03258 | -0.00243 |
| 6 | cost_aware | 7 | paired | -0.03258 | -0.00243 |
| 6 | diversity_selection | 7 | paired | -0.03258 | -0.00243 |
| 6 | dynamic_selection | 7 | paired | -0.17551 | -0.01139 |
| 6 | equal_weights | 7 | paired | -0.17457 | -0.01139 |
| 6 | exhaustive_selection | 7 | paired | -0.03258 | -0.00243 |
| 6 | forward_selection | 7 | paired | -0.03258 | -0.00243 |
| 6 | learned_weights | 7 | paired | -0.08269 | -0.00299 |
| 6 | stacking | 7 | paired | -0.03455 | -0.00188 |
| 6 | threshold | 7 | paired | -0.05635 | -0.00055 |
| 6 | top_k | 7 | paired | -0.03258 | -0.00243 |
| 8 | – | 4 | paired | -0.12940 | -0.00885 |
| 9 | – | 7 | paired | -0.12606 | -0.01327 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05105 | -0.00015 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16992 | -0.00995 |
| xgboost | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02354 | -0.00096 |
| xgboost | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09655 | -0.00774 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16168 | -0.00918 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02791 | -0.00092 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06856 | -0.00125 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.7840 | – | backward_elimination 0.0362, best_party 0.0352, cost_aware 0.0549, diversity_selection 0.0609, dynamic_selection 0.2697, equal_weights 0.2710, exhaustive_selection 0.0759, forward_selection 0.0527, learned_weights 0.2797, stacking 0.2522, threshold 0.1114, top_k 0.0536 | 5824512 | – |
| 2 | – | – | 0.0147 | 0.0396 | – | 32768 | – |
| 3 | – | – | 0.4137 | 0.0552 | – | – | – |
| 4 | – | – | 2.0403 | 0.0577 | – | – | – |
| 5 | – | – | 0.7423 | – | backward_elimination 0.0593, best_party 0.0612, cost_aware 0.0467, diversity_selection 0.0543, dynamic_selection 0.1749, equal_weights 0.1946, exhaustive_selection 0.0633, forward_selection 0.0387, learned_weights 0.2521, stacking 0.2905, threshold 0.1550, top_k 0.0818 | 5718016 | – |
| 6 | – | – | 0.7730 | – | backward_elimination 0.0836, best_party 0.0543, cost_aware 0.0488, diversity_selection 0.0408, dynamic_selection 0.2526, equal_weights 0.2172, exhaustive_selection 0.0525, forward_selection 0.0451, learned_weights 0.2417, stacking 0.4319, threshold 0.1143, top_k 0.0497 | 5947392 | – |
| 7 | – | – | 0.4053 | 0.0538 | – | – | – |
| 8 | – | – | 0.0152 | 0.0386 | – | 49152 | – |
| 9 | – | – | 0.0140 | 0.0414 | – | 569344 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
