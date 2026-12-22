# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54090 | 0.88853 |
| 1 | bank-marketing | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58981 | 0.89163 |
| 1 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61916 | 0.89406 |
| 1 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63488 | 0.89406 |
| 1 | bank-marketing | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 1 | bank-marketing | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62709 | 0.89285 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59142 | 0.88842 |
| 4 | bank-marketing | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54112 | 0.88533 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52660 | 0.88853 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57368 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60320 | 0.89329 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62317 | 0.89207 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61846 | 0.89229 |
| 7 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57270 | 0.89052 |
| 9 | bank-marketing | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61566 | 0.89417 |
| 9 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |
| 9 | bank-marketing | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61705 | 0.89362 |
| 9 | bank-marketing | xgboost | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.63687 | 0.89450 |
| 9 | bank-marketing | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.61566 | 0.89417 |
| 9 | bank-marketing | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64014 | 0.89251 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.01807 | -0.00077 |
| 1 | best_party | 5 | paired | -0.01807 | -0.00077 |
| 1 | cost_aware | 5 | paired | -0.01807 | -0.00077 |
| 1 | diversity_selection | 5 | paired | -0.01807 | -0.00077 |
| 1 | dynamic_selection | 5 | paired | -0.10426 | -0.00509 |
| 1 | equal_weights | 5 | paired | -0.05535 | -0.00199 |
| 1 | exhaustive_selection | 5 | paired | -0.01807 | -0.00077 |
| 1 | forward_selection | 5 | paired | -0.01807 | -0.00077 |
| 1 | learned_weights | 5 | paired | -0.02600 | +0.00044 |
| 1 | stacking | 5 | paired | -0.01029 | +0.00044 |
| 1 | threshold | 5 | paired | -0.01807 | -0.00077 |
| 1 | top_k | 5 | paired | -0.01807 | -0.00077 |
| 2 | – | 7 | paired | -0.00942 | +0.00144 |
| 3 | – | 8 | paired | -0.05303 | -0.00597 |
| 4 | – | 5 | paired | -0.10405 | -0.00829 |
| 6 | backward_elimination | 7 | paired | -0.00942 | +0.00144 |
| 6 | best_party | 7 | paired | -0.00942 | +0.00144 |
| 6 | cost_aware | 7 | paired | -0.00942 | +0.00144 |
| 6 | diversity_selection | 7 | paired | -0.00942 | +0.00144 |
| 6 | dynamic_selection | 7 | paired | -0.10128 | -0.00232 |
| 6 | equal_weights | 7 | paired | -0.05420 | +0.00000 |
| 6 | exhaustive_selection | 7 | paired | -0.00942 | +0.00144 |
| 6 | forward_selection | 7 | paired | -0.00942 | +0.00144 |
| 6 | learned_weights | 7 | paired | -0.02468 | +0.00243 |
| 6 | stacking | 7 | paired | -0.00471 | +0.00122 |
| 6 | threshold | 7 | paired | -0.00942 | +0.00144 |
| 6 | top_k | 7 | paired | -0.00942 | +0.00144 |
| 9 | backward_elimination | 8 | paired | -0.00431 | -0.00188 |
| 9 | best_party | 8 | paired | -0.00431 | -0.00188 |
| 9 | cost_aware | 8 | paired | -0.00431 | -0.00188 |
| 9 | diversity_selection | 8 | paired | -0.00431 | -0.00188 |
| 9 | dynamic_selection | 8 | paired | -0.07175 | -0.00387 |
| 9 | equal_weights | 8 | paired | -0.02879 | -0.00022 |
| 9 | exhaustive_selection | 8 | paired | -0.00431 | -0.00188 |
| 9 | forward_selection | 8 | paired | -0.00431 | -0.00188 |
| 9 | learned_weights | 8 | paired | -0.02740 | -0.00077 |
| 9 | stacking | 8 | paired | -0.00758 | +0.00011 |
| 9 | threshold | 8 | paired | -0.02879 | -0.00022 |
| 9 | top_k | 8 | paired | -0.00431 | -0.00188 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02603 | +0.00070 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00753 | +0.00059 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05550 | -0.00428 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09243 | -0.00376 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04612 | -0.00074 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01876 | +0.00015 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01060 | -0.00041 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2805 | – | backward_elimination 0.0224, best_party 0.0214, cost_aware 0.0214, diversity_selection 0.0211, dynamic_selection 0.0412, equal_weights 0.0424, exhaustive_selection 0.0202, forward_selection 0.0203, learned_weights 0.0410, stacking 0.0408, threshold 0.0200, top_k 0.0201 | – | – |
| 2 | – | – | 0.0054 | 0.0279 | – | – | – |
| 3 | – | – | 0.0050 | 0.0274 | – | – | – |
| 4 | – | – | 0.0048 | 0.0281 | – | – | – |
| 5 | – | – | 0.2780 | 0.0284 | – | – | – |
| 6 | – | – | 0.2824 | – | backward_elimination 0.0227, best_party 0.0296, cost_aware 0.0224, diversity_selection 0.0280, dynamic_selection 0.0449, equal_weights 0.0463, exhaustive_selection 0.0254, forward_selection 0.0217, learned_weights 0.0410, stacking 0.0420, threshold 0.0218, top_k 0.0231 | – | – |
| 7 | – | – | 0.3279 | 0.0312 | – | – | – |
| 8 | – | – | 0.2721 | 0.0283 | – | – | – |
| 9 | – | – | 0.2658 | – | backward_elimination 0.0218, best_party 0.0222, cost_aware 0.0212, diversity_selection 0.0207, dynamic_selection 0.0443, equal_weights 0.0438, exhaustive_selection 0.0216, forward_selection 0.0209, learned_weights 0.0421, stacking 0.0424, threshold 0.0414, top_k 0.0210 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
