# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54417 | 0.87449 |
| 3 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54019 | 0.87747 |
| 4 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51681 | 0.86896 |
| 5 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49516 | 0.88544 |
| 5 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51468 | 0.88610 |
| 5 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 5 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50841 | 0.88510 |
| 5 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55105 | 0.88798 |
| 5 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.55253 | 0.88886 |
| 5 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60451 | 0.89207 |
| 6 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47666 | 0.88389 |
| 6 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50838 | 0.88643 |
| 6 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51200 | 0.88698 |
| 6 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.57807 | 0.89085 |
| 6 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.54764 | 0.88886 |
| 6 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61183 | 0.88853 |
| 7 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47178 | 0.88311 |
| 9 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50455 | 0.88555 |
| 9 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |
| 9 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51159 | 0.88632 |
| 9 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.56137 | 0.88754 |
| 9 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.51057 | 0.88599 |
| 9 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60388 | 0.88433 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.06974 | -0.01205 |
| 3 | – | 1 | paired | -0.07464 | -0.00741 |
| 4 | – | 7 | paired | -0.10959 | -0.01814 |
| 5 | backward_elimination | 8 | paired | -0.00940 | +0.00553 |
| 5 | best_party | 8 | paired | -0.00940 | +0.00553 |
| 5 | cost_aware | 8 | paired | -0.00940 | +0.00553 |
| 5 | diversity_selection | 8 | paired | -0.00940 | +0.00553 |
| 5 | dynamic_selection | 8 | paired | -0.11875 | -0.00111 |
| 5 | equal_weights | 8 | paired | -0.09923 | -0.00044 |
| 5 | exhaustive_selection | 8 | paired | -0.00940 | +0.00553 |
| 5 | forward_selection | 8 | paired | -0.00940 | +0.00553 |
| 5 | learned_weights | 8 | paired | -0.10550 | -0.00144 |
| 5 | stacking | 8 | paired | -0.06286 | +0.00144 |
| 5 | threshold | 8 | paired | -0.06138 | +0.00232 |
| 5 | top_k | 8 | paired | -0.00940 | +0.00553 |
| 6 | backward_elimination | 1 | paired | -0.00301 | +0.00365 |
| 6 | best_party | 1 | paired | -0.00301 | +0.00365 |
| 6 | cost_aware | 1 | paired | -0.00301 | +0.00365 |
| 6 | diversity_selection | 1 | paired | -0.00301 | +0.00365 |
| 6 | dynamic_selection | 1 | paired | -0.13817 | -0.00100 |
| 6 | equal_weights | 1 | paired | -0.10645 | +0.00155 |
| 6 | exhaustive_selection | 1 | paired | -0.00301 | +0.00365 |
| 6 | forward_selection | 1 | paired | -0.00301 | +0.00365 |
| 6 | learned_weights | 1 | paired | -0.10283 | +0.00210 |
| 6 | stacking | 1 | paired | -0.03676 | +0.00597 |
| 6 | threshold | 1 | paired | -0.06720 | +0.00398 |
| 6 | top_k | 1 | paired | -0.00301 | +0.00365 |
| 9 | backward_elimination | 7 | paired | -0.02252 | -0.00276 |
| 9 | best_party | 7 | paired | -0.02252 | -0.00276 |
| 9 | cost_aware | 7 | paired | -0.02252 | -0.00276 |
| 9 | diversity_selection | 7 | paired | -0.02252 | -0.00276 |
| 9 | dynamic_selection | 7 | paired | -0.15462 | -0.00398 |
| 9 | equal_weights | 7 | paired | -0.12184 | -0.00155 |
| 9 | exhaustive_selection | 7 | paired | -0.02252 | -0.00276 |
| 9 | forward_selection | 7 | paired | -0.02252 | -0.00276 |
| 9 | learned_weights | 7 | paired | -0.11480 | -0.00077 |
| 9 | stacking | 7 | paired | -0.06502 | +0.00044 |
| 9 | threshold | 7 | paired | -0.11582 | -0.00111 |
| 9 | top_k | 7 | paired | -0.02252 | -0.00276 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08466 | -0.01253 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05488 | +0.00262 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08147 | +0.00173 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10771 | -0.00004 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01164 | +0.00214 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10918 | -0.00015 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.13718 | -0.00203 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1822 | 1.4186 | – | – | – |
| 2 | – | – | 0.0355 | 0.3064 | – | 565248 | – |
| 3 | – | – | 0.0458 | 0.3250 | – | 544768 | – |
| 4 | – | – | 0.0322 | 0.3645 | – | 425984 | – |
| 5 | – | – | 0.6877 | – | backward_elimination 0.9967, best_party 0.9583, cost_aware 1.0580, diversity_selection 1.0404, dynamic_selection 2.2678, equal_weights 1.9718, exhaustive_selection 1.0210, forward_selection 0.9677, learned_weights 2.4768, stacking 2.1114, threshold 1.3251, top_k 0.8287 | 6385664 | – |
| 6 | – | – | 0.5675 | – | backward_elimination 1.0425, best_party 1.0312, cost_aware 1.2558, diversity_selection 0.9146, dynamic_selection 2.3819, equal_weights 2.2945, exhaustive_selection 1.0966, forward_selection 0.9531, learned_weights 2.4228, stacking 3.1275, threshold 3.1812, top_k 1.0029 | 6262784 | – |
| 7 | – | – | 0.1791 | 1.6703 | – | – | – |
| 8 | – | – | 0.1861 | 1.6309 | – | – | – |
| 9 | – | – | 0.6396 | – | backward_elimination 0.3433, best_party 0.3013, cost_aware 0.3323, diversity_selection 0.4046, dynamic_selection 2.7173, equal_weights 2.5891, exhaustive_selection 0.4245, forward_selection 0.3947, learned_weights 2.2415, stacking 2.3841, threshold 2.0637, top_k 0.4094 | 6701056 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
