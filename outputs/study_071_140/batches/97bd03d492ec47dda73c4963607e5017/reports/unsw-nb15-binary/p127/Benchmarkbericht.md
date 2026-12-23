# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89864 | 0.90651 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89920 | 0.90711 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89864 | 0.90651 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89893 | 0.90686 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89864 | 0.90651 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89204 | 0.90003 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89491 | 0.90303 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89736 | 0.90543 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89491 | 0.90303 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89732 | 0.90540 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89491 | 0.90303 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 5 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 6 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89375 | 0.90193 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90054 | 0.90857 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89953 | 0.90752 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90052 | 0.90858 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89953 | 0.90752 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.89562 | 0.90369 |
| 8 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90557 | 0.91388 |
| 9 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.90659 | 0.91469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00122 | +0.00107 |
| 2 | best_party | 1 | paired | +0.00122 | +0.00107 |
| 2 | cost_aware | 1 | paired | +0.00122 | +0.00107 |
| 2 | diversity_selection | 1 | paired | +0.00783 | +0.00755 |
| 2 | dynamic_selection | 1 | paired | +0.00839 | +0.00814 |
| 2 | equal_weights | 1 | paired | +0.00783 | +0.00755 |
| 2 | exhaustive_selection | 1 | paired | +0.00122 | +0.00107 |
| 2 | forward_selection | 1 | paired | +0.00122 | +0.00107 |
| 2 | learned_weights | 1 | paired | +0.00122 | +0.00107 |
| 2 | stacking | 1 | paired | +0.00811 | +0.00790 |
| 2 | threshold | 1 | paired | +0.00783 | +0.00755 |
| 2 | top_k | 1 | paired | +0.00122 | +0.00107 |
| 4 | backward_elimination | 5 | paired | +0.00381 | +0.00377 |
| 4 | best_party | 5 | paired | +0.00381 | +0.00377 |
| 4 | cost_aware | 5 | paired | +0.00381 | +0.00377 |
| 4 | diversity_selection | 5 | paired | +0.00497 | +0.00486 |
| 4 | dynamic_selection | 5 | paired | +0.00742 | +0.00727 |
| 4 | equal_weights | 5 | paired | +0.00497 | +0.00486 |
| 4 | exhaustive_selection | 5 | paired | +0.00381 | +0.00377 |
| 4 | forward_selection | 5 | paired | +0.00381 | +0.00377 |
| 4 | learned_weights | 5 | paired | +0.00381 | +0.00377 |
| 4 | stacking | 5 | paired | +0.00737 | +0.00724 |
| 4 | threshold | 5 | paired | +0.00497 | +0.00486 |
| 4 | top_k | 5 | paired | +0.00381 | +0.00377 |
| 6 | – | 5 | paired | +0.00381 | +0.00377 |
| 7 | backward_elimination | 3 | paired | +0.00533 | +0.00520 |
| 7 | best_party | 3 | paired | +0.00533 | +0.00520 |
| 7 | cost_aware | 3 | paired | +0.00533 | +0.00520 |
| 7 | diversity_selection | 3 | paired | +0.00533 | +0.00520 |
| 7 | dynamic_selection | 3 | paired | +0.01026 | +0.01007 |
| 7 | equal_weights | 3 | paired | +0.00925 | +0.00903 |
| 7 | exhaustive_selection | 3 | paired | +0.00533 | +0.00520 |
| 7 | forward_selection | 3 | paired | +0.00533 | +0.00520 |
| 7 | learned_weights | 3 | paired | +0.00533 | +0.00520 |
| 7 | stacking | 3 | paired | +0.01024 | +0.01009 |
| 7 | threshold | 3 | paired | +0.00925 | +0.00903 |
| 7 | top_k | 3 | paired | +0.00533 | +0.00520 |
| 8 | – | 3 | paired | +0.01529 | +0.01539 |
| 9 | – | 1 | paired | +0.01578 | +0.01572 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00857 | +0.00841 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00869 | +0.00849 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00604 | +0.00587 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00735 | +0.00715 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00345 | +0.00335 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00735 | +0.00715 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01162 | +0.01163 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2892 | 0.5448 | – | – | – |
| 2 | – | – | 2.1046 | – | backward_elimination 0.4524, best_party 0.4126, cost_aware 0.4131, diversity_selection 0.8067, dynamic_selection 0.8185, equal_weights 0.8225, exhaustive_selection 0.4088, forward_selection 0.4140, learned_weights 0.8166, stacking 0.8065, threshold 0.8272, top_k 0.4272 | – | – |
| 3 | – | – | 2.2896 | 0.5213 | – | – | – |
| 4 | – | – | 2.1371 | – | backward_elimination 0.4413, best_party 0.4080, cost_aware 0.4480, diversity_selection 0.8364, dynamic_selection 0.8462, equal_weights 0.9099, exhaustive_selection 0.4493, forward_selection 0.4702, learned_weights 0.9342, stacking 0.8916, threshold 0.8826, top_k 0.4865 | – | – |
| 5 | – | – | 2.3492 | 0.5567 | – | – | – |
| 6 | – | – | 0.0099 | 0.4489 | – | – | – |
| 7 | – | – | 2.0541 | – | backward_elimination 0.4586, best_party 0.4355, cost_aware 0.4432, diversity_selection 0.4623, dynamic_selection 0.8816, equal_weights 0.8500, exhaustive_selection 0.4391, forward_selection 0.4165, learned_weights 0.8216, stacking 0.8558, threshold 0.8320, top_k 0.4115 | – | – |
| 8 | – | – | 0.0096 | 0.4918 | – | – | – |
| 9 | – | – | 0.0091 | 0.4481 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
