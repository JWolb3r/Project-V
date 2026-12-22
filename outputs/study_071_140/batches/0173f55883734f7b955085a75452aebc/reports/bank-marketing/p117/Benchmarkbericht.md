# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.50222 | 0.88588 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61237 | 0.89152 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.48426 | 0.88256 |
| 5 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49419 | 0.88522 |
| 5 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61468 | 0.89130 |
| 5 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.49054 | 0.88488 |
| 6 | bank-marketing | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60338 | 0.88975 |
| 6 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 6 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 1 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 1 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 1 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | dynamic_selection | 9 | paired | -0.15382 | -0.00796 |
| 1 | equal_weights | 9 | paired | -0.15382 | -0.00796 |
| 1 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | learned_weights | 9 | paired | -0.12053 | -0.00509 |
| 1 | stacking | 9 | paired | -0.01038 | +0.00055 |
| 1 | threshold | 9 | paired | -0.00957 | +0.00122 |
| 1 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 2 | – | 7 | paired | -0.00153 | +0.00044 |
| 4 | – | 3 | paired | -0.13323 | -0.00896 |
| 5 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 5 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 5 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 5 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 5 | dynamic_selection | 7 | paired | -0.14444 | -0.00807 |
| 5 | equal_weights | 7 | paired | -0.14444 | -0.00807 |
| 5 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 5 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 5 | learned_weights | 7 | paired | -0.11919 | -0.00586 |
| 5 | stacking | 7 | paired | +0.00130 | +0.00022 |
| 5 | threshold | 7 | paired | -0.00153 | +0.00044 |
| 5 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 6 | backward_elimination | 3 | paired | -0.01312 | +0.00044 |
| 6 | best_party | 3 | paired | -0.01312 | +0.00044 |
| 6 | cost_aware | 3 | paired | -0.01312 | +0.00044 |
| 6 | diversity_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | dynamic_selection | 3 | paired | -0.14856 | -0.00851 |
| 6 | equal_weights | 3 | paired | -0.14856 | -0.00851 |
| 6 | exhaustive_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | forward_selection | 3 | paired | -0.01312 | +0.00044 |
| 6 | learned_weights | 3 | paired | -0.12695 | -0.00663 |
| 6 | stacking | 3 | paired | -0.01411 | -0.00177 |
| 6 | threshold | 3 | paired | -0.01312 | +0.00044 |
| 6 | top_k | 3 | paired | -0.01312 | +0.00044 |
| 8 | – | 9 | paired | -0.00957 | +0.00122 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00773 | -0.00033 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.12222 | -0.00586 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04811 | -0.00243 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00807 | +0.00070 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4978 | – | backward_elimination 0.0138, best_party 0.0118, cost_aware 0.0120, diversity_selection 0.0122, dynamic_selection 0.0562, equal_weights 0.0540, exhaustive_selection 0.0125, forward_selection 0.0123, learned_weights 0.0550, stacking 0.0558, threshold 0.0124, top_k 0.0123 | – | – |
| 2 | – | – | 0.0032 | 0.0184 | – | – | – |
| 3 | – | – | 0.2297 | 0.0257 | – | – | – |
| 4 | – | – | 0.0033 | 0.0165 | – | – | – |
| 5 | – | – | 0.5044 | – | backward_elimination 0.0143, best_party 0.0132, cost_aware 0.0132, diversity_selection 0.0132, dynamic_selection 0.0550, equal_weights 0.0539, exhaustive_selection 0.0133, forward_selection 0.0134, learned_weights 0.0527, stacking 0.0526, threshold 0.0130, top_k 0.0128 | – | – |
| 6 | – | – | 0.5061 | – | backward_elimination 0.0122, best_party 0.0119, cost_aware 0.0112, diversity_selection 0.0117, dynamic_selection 0.0544, equal_weights 0.0539, exhaustive_selection 0.0113, forward_selection 0.0115, learned_weights 0.0552, stacking 0.0566, threshold 0.0128, top_k 0.0125 | – | – |
| 7 | – | – | 0.2220 | 0.0226 | – | – | – |
| 8 | – | – | 0.0032 | 0.0170 | – | – | – |
| 9 | – | – | 0.2214 | 0.0224 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
