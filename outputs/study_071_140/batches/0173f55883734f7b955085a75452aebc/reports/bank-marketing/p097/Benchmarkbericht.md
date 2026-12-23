# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.51685 | 0.88698 |
| 2 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54924 | 0.88909 |
| 2 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 2 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.57730 | 0.88953 |
| 2 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61914 | 0.89163 |
| 2 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.54924 | 0.88909 |
| 2 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 3 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61436 | 0.89229 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 5 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 5 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 5 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61318 | 0.89218 |
| 5 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62085 | 0.89141 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56755 | 0.88665 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60505 | 0.89207 |
| 9 | bank-marketing | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60749 | 0.89141 |
| 9 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 9 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61614 | 0.89207 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01312 | +0.00044 |
| 2 | backward_elimination | 6 | paired | -0.00153 | +0.00044 |
| 2 | best_party | 6 | paired | -0.00153 | +0.00044 |
| 2 | cost_aware | 6 | paired | -0.00153 | +0.00044 |
| 2 | diversity_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | dynamic_selection | 6 | paired | -0.09653 | -0.00409 |
| 2 | equal_weights | 6 | paired | -0.06414 | -0.00199 |
| 2 | exhaustive_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | forward_selection | 6 | paired | -0.00153 | +0.00044 |
| 2 | learned_weights | 6 | paired | -0.03608 | -0.00155 |
| 2 | stacking | 6 | paired | +0.00576 | +0.00055 |
| 2 | threshold | 6 | paired | -0.06414 | -0.00199 |
| 2 | top_k | 6 | paired | -0.00153 | +0.00044 |
| 3 | – | 8 | paired | -0.00839 | +0.00133 |
| 5 | backward_elimination | 8 | paired | -0.00190 | +0.00044 |
| 5 | best_party | 8 | paired | -0.00190 | +0.00044 |
| 5 | cost_aware | 8 | paired | -0.00190 | +0.00044 |
| 5 | diversity_selection | 8 | paired | -0.00190 | +0.00044 |
| 5 | dynamic_selection | 8 | paired | -0.00943 | +0.00133 |
| 5 | equal_weights | 8 | paired | -0.00957 | +0.00122 |
| 5 | exhaustive_selection | 8 | paired | -0.00190 | +0.00044 |
| 5 | forward_selection | 8 | paired | -0.00190 | +0.00044 |
| 5 | learned_weights | 8 | paired | -0.00957 | +0.00122 |
| 5 | stacking | 8 | paired | -0.00943 | +0.00133 |
| 5 | threshold | 8 | paired | -0.00957 | +0.00122 |
| 5 | top_k | 8 | paired | -0.00190 | +0.00044 |
| 7 | – | 6 | paired | -0.04583 | -0.00442 |
| 9 | backward_elimination | 4 | paired | -0.00135 | +0.00055 |
| 9 | best_party | 4 | paired | -0.00135 | +0.00055 |
| 9 | cost_aware | 4 | paired | -0.00135 | +0.00055 |
| 9 | diversity_selection | 4 | paired | -0.00135 | +0.00055 |
| 9 | dynamic_selection | 4 | paired | -0.01312 | +0.00044 |
| 9 | equal_weights | 4 | paired | -0.01312 | +0.00044 |
| 9 | exhaustive_selection | 4 | paired | -0.00135 | +0.00055 |
| 9 | forward_selection | 4 | paired | -0.00135 | +0.00055 |
| 9 | learned_weights | 4 | paired | -0.01244 | +0.00055 |
| 9 | stacking | 4 | paired | -0.01000 | -0.00011 |
| 9 | threshold | 4 | paired | -0.01312 | +0.00044 |
| 9 | top_k | 4 | paired | -0.00135 | +0.00055 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02894 | -0.00011 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02244 | -0.00088 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02894 | -0.00011 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00456 | +0.00059 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01936 | +0.00007 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03969 | -0.00077 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.00159 | +0.00048 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0036 | 0.0208 | – | – | – |
| 2 | – | – | 0.2649 | – | backward_elimination 0.0151, best_party 0.0138, cost_aware 0.0144, diversity_selection 0.0142, dynamic_selection 0.0272, equal_weights 0.0263, exhaustive_selection 0.0138, forward_selection 0.0144, learned_weights 0.0255, stacking 0.0265, threshold 0.0273, top_k 0.0144 | – | – |
| 3 | – | – | 0.0036 | 0.0197 | – | – | – |
| 4 | – | – | 0.2215 | 0.0228 | – | – | – |
| 5 | – | – | 0.2740 | – | backward_elimination 0.0162, best_party 0.0160, cost_aware 0.0163, diversity_selection 0.0161, dynamic_selection 0.0307, equal_weights 0.0281, exhaustive_selection 0.0154, forward_selection 0.0156, learned_weights 0.0293, stacking 0.0295, threshold 0.0304, top_k 0.0155 | – | – |
| 6 | – | – | 0.2158 | 0.0220 | – | – | – |
| 7 | – | – | 0.0040 | 0.0203 | – | – | – |
| 8 | – | – | 0.2198 | 0.0221 | – | – | – |
| 9 | – | – | 0.2671 | – | backward_elimination 0.0134, best_party 0.0128, cost_aware 0.0124, diversity_selection 0.0130, dynamic_selection 0.0267, equal_weights 0.0259, exhaustive_selection 0.0123, forward_selection 0.0133, learned_weights 0.0272, stacking 0.0268, threshold 0.0261, top_k 0.0133 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
