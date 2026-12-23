# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58956 | 0.89141 |
| 2 | bank-marketing | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52339 | 0.88732 |
| 2 | bank-marketing | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55568 | 0.88931 |
| 2 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 2 | bank-marketing | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60191 | 0.89362 |
| 2 | bank-marketing | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62853 | 0.89285 |
| 2 | bank-marketing | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60056 | 0.89296 |
| 2 | bank-marketing | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62618 | 0.89251 |
| 3 | bank-marketing | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53281 | 0.88289 |
| 4 | bank-marketing | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52294 | 0.88234 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55866 | 0.88886 |
| 7 | bank-marketing | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57613 | 0.89019 |
| 7 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59123 | 0.89185 |
| 7 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61492 | 0.89108 |
| 7 | bank-marketing | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59991 | 0.89240 |
| 7 | bank-marketing | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60763 | 0.89108 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.53761 | 0.88809 |
| 9 | bank-marketing | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57016 | 0.89119 |
| 9 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |
| 9 | bank-marketing | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55204 | 0.88909 |
| 9 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62505 | 0.89163 |
| 9 | bank-marketing | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57016 | 0.89119 |
| 9 | bank-marketing | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59236 | 0.88477 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.03832 | +0.00055 |
| 2 | backward_elimination | 8 | paired | -0.01827 | -0.00188 |
| 2 | best_party | 8 | paired | -0.01827 | -0.00188 |
| 2 | cost_aware | 8 | paired | -0.01827 | -0.00188 |
| 2 | diversity_selection | 8 | paired | -0.01827 | -0.00188 |
| 2 | dynamic_selection | 8 | paired | -0.12105 | -0.00708 |
| 2 | equal_weights | 8 | paired | -0.08876 | -0.00509 |
| 2 | exhaustive_selection | 8 | paired | -0.01827 | -0.00188 |
| 2 | forward_selection | 8 | paired | -0.01827 | -0.00188 |
| 2 | learned_weights | 8 | paired | -0.04254 | -0.00077 |
| 2 | stacking | 8 | paired | -0.01591 | -0.00155 |
| 2 | threshold | 8 | paired | -0.04389 | -0.00144 |
| 2 | top_k | 8 | paired | -0.01827 | -0.00188 |
| 3 | – | 5 | paired | -0.11235 | -0.01073 |
| 4 | – | 8 | paired | -0.12150 | -0.01205 |
| 7 | backward_elimination | 5 | paired | -0.03753 | -0.00254 |
| 7 | best_party | 5 | paired | -0.03753 | -0.00254 |
| 7 | cost_aware | 5 | paired | -0.03753 | -0.00254 |
| 7 | diversity_selection | 5 | paired | -0.03753 | -0.00254 |
| 7 | dynamic_selection | 5 | paired | -0.08650 | -0.00476 |
| 7 | equal_weights | 5 | paired | -0.06903 | -0.00343 |
| 7 | exhaustive_selection | 5 | paired | -0.03753 | -0.00254 |
| 7 | forward_selection | 5 | paired | -0.03753 | -0.00254 |
| 7 | learned_weights | 5 | paired | -0.05393 | -0.00177 |
| 7 | stacking | 5 | paired | -0.03025 | -0.00254 |
| 7 | threshold | 5 | paired | -0.04525 | -0.00122 |
| 7 | top_k | 5 | paired | -0.03753 | -0.00254 |
| 9 | backward_elimination | 6 | paired | -0.03552 | -0.00608 |
| 9 | best_party | 6 | paired | -0.03552 | -0.00608 |
| 9 | cost_aware | 6 | paired | -0.03552 | -0.00608 |
| 9 | diversity_selection | 6 | paired | -0.03552 | -0.00608 |
| 9 | dynamic_selection | 6 | paired | -0.09027 | -0.00276 |
| 9 | equal_weights | 6 | paired | -0.05772 | +0.00033 |
| 9 | exhaustive_selection | 6 | paired | -0.03552 | -0.00608 |
| 9 | forward_selection | 6 | paired | -0.03552 | -0.00608 |
| 9 | learned_weights | 6 | paired | -0.07584 | -0.00177 |
| 9 | stacking | 6 | paired | -0.00284 | +0.00077 |
| 9 | threshold | 6 | paired | -0.05772 | +0.00033 |
| 9 | top_k | 6 | paired | -0.03552 | -0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07184 | -0.00273 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09928 | -0.00487 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09072 | -0.00741 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01633 | -0.00111 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04895 | -0.00077 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05744 | -0.00144 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03044 | -0.00350 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0047 | 0.0266 | – | – | – |
| 2 | – | – | 0.3028 | – | backward_elimination 0.0209, best_party 0.0211, cost_aware 0.0207, diversity_selection 0.0207, dynamic_selection 0.0611, equal_weights 0.0590, exhaustive_selection 0.0191, forward_selection 0.0191, learned_weights 0.0570, stacking 0.0565, threshold 0.0381, top_k 0.0188 | – | – |
| 3 | – | – | 0.0049 | 0.0249 | – | – | – |
| 4 | – | – | 0.0043 | 0.0253 | – | – | – |
| 5 | – | – | 0.2820 | 0.0284 | – | – | – |
| 6 | – | – | 0.3125 | 0.0306 | – | – | – |
| 7 | – | – | 0.3042 | – | backward_elimination 0.0186, best_party 0.0180, cost_aware 0.0186, diversity_selection 0.0179, dynamic_selection 0.0561, equal_weights 0.0627, exhaustive_selection 0.0193, forward_selection 0.0214, learned_weights 0.0566, stacking 0.0564, threshold 0.0393, top_k 0.0196 | – | – |
| 8 | – | – | 0.2721 | 0.0286 | – | – | – |
| 9 | – | – | 0.3241 | – | backward_elimination 0.0200, best_party 0.0202, cost_aware 0.0206, diversity_selection 0.0197, dynamic_selection 0.0572, equal_weights 0.0590, exhaustive_selection 0.0208, forward_selection 0.0196, learned_weights 0.0566, stacking 0.0559, threshold 0.0576, top_k 0.0207 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
