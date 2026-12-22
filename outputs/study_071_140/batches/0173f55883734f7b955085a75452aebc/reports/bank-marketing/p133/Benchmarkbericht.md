# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50007 | 0.88190 |
| 2 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50301 | 0.88134 |
| 3 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48319 | 0.88433 |
| 3 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49591 | 0.88522 |
| 3 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 3 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58047 | 0.89251 |
| 3 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63164 | 0.89340 |
| 3 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53548 | 0.88820 |
| 3 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60378 | 0.89285 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49321 | 0.88499 |
| 6 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51159 | 0.88632 |
| 6 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 6 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55204 | 0.88909 |
| 6 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.63397 | 0.89196 |
| 6 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56316 | 0.89008 |
| 6 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61722 | 0.89130 |
| 7 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49354 | 0.88212 |
| 8 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47945 | 0.88400 |
| 8 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49780 | 0.88555 |
| 8 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 8 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58260 | 0.89163 |
| 8 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62944 | 0.89207 |
| 8 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53482 | 0.88831 |
| 8 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60125 | 0.89307 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.14509 | -0.01172 |
| 2 | – | 9 | paired | -0.14144 | -0.01305 |
| 3 | backward_elimination | 4 | paired | -0.04138 | -0.00077 |
| 3 | best_party | 4 | paired | -0.04138 | -0.00077 |
| 3 | cost_aware | 4 | paired | -0.04138 | -0.00077 |
| 3 | diversity_selection | 4 | paired | -0.04138 | -0.00077 |
| 3 | dynamic_selection | 4 | paired | -0.16197 | -0.00929 |
| 3 | equal_weights | 4 | paired | -0.14925 | -0.00840 |
| 3 | exhaustive_selection | 4 | paired | -0.04138 | -0.00077 |
| 3 | forward_selection | 4 | paired | -0.04138 | -0.00077 |
| 3 | learned_weights | 4 | paired | -0.06469 | -0.00111 |
| 3 | stacking | 4 | paired | -0.01352 | -0.00022 |
| 3 | threshold | 4 | paired | -0.10968 | -0.00542 |
| 3 | top_k | 4 | paired | -0.04138 | -0.00077 |
| 6 | backward_elimination | 9 | paired | -0.02723 | -0.00310 |
| 6 | best_party | 9 | paired | -0.02723 | -0.00310 |
| 6 | cost_aware | 9 | paired | -0.02723 | -0.00310 |
| 6 | diversity_selection | 9 | paired | -0.02723 | -0.00310 |
| 6 | dynamic_selection | 9 | paired | -0.15124 | -0.00940 |
| 6 | equal_weights | 9 | paired | -0.13286 | -0.00807 |
| 6 | exhaustive_selection | 9 | paired | -0.02723 | -0.00310 |
| 6 | forward_selection | 9 | paired | -0.02723 | -0.00310 |
| 6 | learned_weights | 9 | paired | -0.09241 | -0.00531 |
| 6 | stacking | 9 | paired | -0.01048 | -0.00243 |
| 6 | threshold | 9 | paired | -0.08129 | -0.00431 |
| 6 | top_k | 9 | paired | -0.02723 | -0.00310 |
| 7 | – | 5 | paired | -0.13434 | -0.00874 |
| 8 | backward_elimination | 5 | paired | -0.02663 | +0.00221 |
| 8 | best_party | 5 | paired | -0.02663 | +0.00221 |
| 8 | cost_aware | 5 | paired | -0.02663 | +0.00221 |
| 8 | diversity_selection | 5 | paired | -0.02663 | +0.00221 |
| 8 | dynamic_selection | 5 | paired | -0.14844 | -0.00686 |
| 8 | equal_weights | 5 | paired | -0.13008 | -0.00531 |
| 8 | exhaustive_selection | 5 | paired | -0.02663 | +0.00221 |
| 8 | forward_selection | 5 | paired | -0.02663 | +0.00221 |
| 8 | learned_weights | 5 | paired | -0.04528 | +0.00077 |
| 8 | stacking | 5 | paired | +0.00156 | +0.00122 |
| 8 | threshold | 5 | paired | -0.09306 | -0.00254 |
| 8 | top_k | 5 | paired | -0.02663 | +0.00221 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06746 | -0.00188 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15388 | -0.00851 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00748 | -0.00048 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13740 | -0.00726 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09468 | -0.00409 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14029 | -0.01117 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03175 | -0.00055 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0045 | 0.0227 | – | – | – |
| 2 | – | – | 0.0042 | 0.0210 | – | – | – |
| 3 | – | – | 0.2993 | – | backward_elimination 0.0180, best_party 0.0161, cost_aware 0.0169, diversity_selection 0.0161, dynamic_selection 0.0507, equal_weights 0.0476, exhaustive_selection 0.0156, forward_selection 0.0165, learned_weights 0.0472, stacking 0.0467, threshold 0.0314, top_k 0.0164 | – | – |
| 4 | – | – | 0.2825 | 0.0281 | – | – | – |
| 5 | – | – | 0.3184 | 0.0314 | – | – | – |
| 6 | – | – | 0.2996 | – | backward_elimination 0.0184, best_party 0.0171, cost_aware 0.0175, diversity_selection 0.0172, dynamic_selection 0.0488, equal_weights 0.0484, exhaustive_selection 0.0173, forward_selection 0.0173, learned_weights 0.0472, stacking 0.0493, threshold 0.0333, top_k 0.0180 | – | – |
| 7 | – | – | 0.0042 | 0.0213 | – | – | – |
| 8 | – | – | 0.3128 | – | backward_elimination 0.0168, best_party 0.0163, cost_aware 0.0160, diversity_selection 0.0161, dynamic_selection 0.0497, equal_weights 0.0499, exhaustive_selection 0.0158, forward_selection 0.0167, learned_weights 0.0464, stacking 0.0464, threshold 0.0333, top_k 0.0193 | – | – |
| 9 | – | – | 0.2740 | 0.0291 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
