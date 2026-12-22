# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55053 | 0.88975 |
| 1 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58383 | 0.89108 |
| 1 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 1 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60254 | 0.89273 |
| 1 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62593 | 0.89119 |
| 1 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58383 | 0.89108 |
| 1 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61772 | 0.89130 |
| 2 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 3 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 4 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61455 | 0.89329 |
| 5 | bank-marketing | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57972 | 0.89240 |
| 5 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59746 | 0.89273 |
| 5 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 5 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60004 | 0.89251 |
| 5 | bank-marketing | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61652 | 0.89196 |
| 5 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59746 | 0.89273 |
| 5 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62551 | 0.89085 |
| 6 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 7 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59637 | 0.89428 |
| 7 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61155 | 0.89473 |
| 7 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 7 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61114 | 0.89484 |
| 7 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62430 | 0.89450 |
| 7 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61155 | 0.89473 |
| 7 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62807 | 0.89174 |
| 8 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.59766 | 0.89340 |
| 9 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57393 | 0.88566 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.02744 | -0.00232 |
| 1 | best_party | 2 | paired | -0.02744 | -0.00232 |
| 1 | cost_aware | 2 | paired | -0.02744 | -0.00232 |
| 1 | diversity_selection | 2 | paired | -0.02744 | -0.00232 |
| 1 | dynamic_selection | 2 | paired | -0.09463 | -0.00387 |
| 1 | equal_weights | 2 | paired | -0.06133 | -0.00254 |
| 1 | exhaustive_selection | 2 | paired | -0.02744 | -0.00232 |
| 1 | forward_selection | 2 | paired | -0.02744 | -0.00232 |
| 1 | learned_weights | 2 | paired | -0.04262 | -0.00088 |
| 1 | stacking | 2 | paired | -0.01923 | -0.00243 |
| 1 | threshold | 2 | paired | -0.06133 | -0.00254 |
| 1 | top_k | 2 | paired | -0.02744 | -0.00232 |
| 4 | – | 6 | paired | -0.02990 | -0.00111 |
| 5 | backward_elimination | 3 | paired | -0.00238 | +0.00000 |
| 5 | best_party | 3 | paired | -0.00238 | +0.00000 |
| 5 | cost_aware | 3 | paired | -0.00238 | +0.00000 |
| 5 | diversity_selection | 3 | paired | -0.00238 | +0.00000 |
| 5 | dynamic_selection | 3 | paired | -0.04816 | +0.00155 |
| 5 | equal_weights | 3 | paired | -0.03042 | +0.00188 |
| 5 | exhaustive_selection | 3 | paired | -0.00238 | +0.00000 |
| 5 | forward_selection | 3 | paired | -0.00238 | +0.00000 |
| 5 | learned_weights | 3 | paired | -0.02784 | +0.00166 |
| 5 | stacking | 3 | paired | -0.01136 | +0.00111 |
| 5 | threshold | 3 | paired | -0.03042 | +0.00188 |
| 5 | top_k | 3 | paired | -0.00238 | +0.00000 |
| 7 | backward_elimination | 6 | paired | -0.01638 | -0.00265 |
| 7 | best_party | 6 | paired | -0.01638 | -0.00265 |
| 7 | cost_aware | 6 | paired | -0.01638 | -0.00265 |
| 7 | diversity_selection | 6 | paired | -0.01638 | -0.00265 |
| 7 | dynamic_selection | 6 | paired | -0.04808 | -0.00011 |
| 7 | equal_weights | 6 | paired | -0.03290 | +0.00033 |
| 7 | exhaustive_selection | 6 | paired | -0.01638 | -0.00265 |
| 7 | forward_selection | 6 | paired | -0.01638 | -0.00265 |
| 7 | learned_weights | 6 | paired | -0.03331 | +0.00044 |
| 7 | stacking | 6 | paired | -0.02015 | +0.00011 |
| 7 | threshold | 6 | paired | -0.03290 | +0.00033 |
| 7 | top_k | 6 | paired | -0.01638 | -0.00265 |
| 8 | – | 3 | paired | -0.03022 | +0.00254 |
| 9 | – | 2 | paired | -0.07123 | -0.00796 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03459 | +0.00041 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.06362 | -0.00081 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04378 | -0.00217 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04155 | -0.00011 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01692 | -0.00041 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04155 | -0.00011 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01540 | -0.00166 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2744 | – | backward_elimination 0.0221, best_party 0.0206, cost_aware 0.0201, diversity_selection 0.0191, dynamic_selection 0.0395, equal_weights 0.0383, exhaustive_selection 0.0198, forward_selection 0.0210, learned_weights 0.0381, stacking 0.0391, threshold 0.0404, top_k 0.0198 | – | – |
| 2 | – | – | 0.2763 | 0.0287 | – | – | – |
| 3 | – | – | 0.2976 | 0.0292 | – | – | – |
| 4 | – | – | 0.0046 | 0.0256 | – | – | – |
| 5 | – | – | 0.2584 | – | backward_elimination 0.0193, best_party 0.0191, cost_aware 0.0190, diversity_selection 0.0190, dynamic_selection 0.0400, equal_weights 0.0397, exhaustive_selection 0.0195, forward_selection 0.0199, learned_weights 0.0376, stacking 0.0395, threshold 0.0407, top_k 0.0193 | – | – |
| 6 | – | – | 0.2811 | 0.0285 | – | – | – |
| 7 | – | – | 0.2681 | – | backward_elimination 0.0228, best_party 0.0221, cost_aware 0.0219, diversity_selection 0.0223, dynamic_selection 0.0429, equal_weights 0.0409, exhaustive_selection 0.0218, forward_selection 0.0232, learned_weights 0.0431, stacking 0.0416, threshold 0.0427, top_k 0.0387 | – | – |
| 8 | – | – | 0.0045 | 0.0262 | – | – | – |
| 9 | – | – | 0.0047 | 0.0256 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
