# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51210 | 0.88455 |
| 3 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47184 | 0.88334 |
| 3 | bank-marketing | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51003 | 0.88643 |
| 3 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52851 | 0.88798 |
| 3 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60813 | 0.88842 |
| 3 | bank-marketing | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 3 | bank-marketing | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60437 | 0.89196 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51525 | 0.88212 |
| 6 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 7 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 8 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.47181 | 0.88322 |
| 8 | bank-marketing | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.49672 | 0.88510 |
| 8 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55667 | 0.88964 |
| 8 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61566 | 0.89085 |
| 8 | bank-marketing | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 8 | bank-marketing | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61332 | 0.89229 |
| 9 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.48499 | 0.88433 |
| 9 | bank-marketing | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.50692 | 0.88676 |
| 9 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54593 | 0.88853 |
| 9 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61116 | 0.89052 |
| 9 | bank-marketing | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |
| 9 | bank-marketing | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61185 | 0.89152 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01312 | +0.00044 |
| 2 | – | 6 | paired | -0.10128 | -0.00652 |
| 3 | backward_elimination | 4 | paired | -0.01312 | +0.00044 |
| 3 | best_party | 4 | paired | -0.01312 | +0.00044 |
| 3 | cost_aware | 4 | paired | -0.01312 | +0.00044 |
| 3 | diversity_selection | 4 | paired | -0.01312 | +0.00044 |
| 3 | dynamic_selection | 4 | paired | -0.14565 | -0.00818 |
| 3 | equal_weights | 4 | paired | -0.10747 | -0.00509 |
| 3 | exhaustive_selection | 4 | paired | -0.01312 | +0.00044 |
| 3 | forward_selection | 4 | paired | -0.01312 | +0.00044 |
| 3 | learned_weights | 4 | paired | -0.08898 | -0.00354 |
| 3 | stacking | 4 | paired | -0.00937 | -0.00310 |
| 3 | threshold | 4 | paired | -0.01312 | +0.00044 |
| 3 | top_k | 4 | paired | -0.01312 | +0.00044 |
| 5 | – | 7 | paired | -0.10750 | -0.00885 |
| 8 | backward_elimination | 7 | paired | -0.00943 | +0.00133 |
| 8 | best_party | 7 | paired | -0.00943 | +0.00133 |
| 8 | cost_aware | 7 | paired | -0.00943 | +0.00133 |
| 8 | diversity_selection | 7 | paired | -0.00943 | +0.00133 |
| 8 | dynamic_selection | 7 | paired | -0.15094 | -0.00774 |
| 8 | equal_weights | 7 | paired | -0.12603 | -0.00586 |
| 8 | exhaustive_selection | 7 | paired | -0.00943 | +0.00133 |
| 8 | forward_selection | 7 | paired | -0.00943 | +0.00133 |
| 8 | learned_weights | 7 | paired | -0.06608 | -0.00133 |
| 8 | stacking | 7 | paired | -0.00709 | -0.00011 |
| 8 | threshold | 7 | paired | -0.00943 | +0.00133 |
| 8 | top_k | 7 | paired | -0.00943 | +0.00133 |
| 9 | backward_elimination | 6 | paired | -0.00153 | +0.00044 |
| 9 | best_party | 6 | paired | -0.00153 | +0.00044 |
| 9 | cost_aware | 6 | paired | -0.00153 | +0.00044 |
| 9 | diversity_selection | 6 | paired | -0.00153 | +0.00044 |
| 9 | dynamic_selection | 6 | paired | -0.12839 | -0.00675 |
| 9 | equal_weights | 6 | paired | -0.10646 | -0.00431 |
| 9 | exhaustive_selection | 6 | paired | -0.00153 | +0.00044 |
| 9 | forward_selection | 6 | paired | -0.00153 | +0.00044 |
| 9 | learned_weights | 6 | paired | -0.06745 | -0.00254 |
| 9 | stacking | 6 | paired | -0.00222 | -0.00055 |
| 9 | threshold | 6 | paired | -0.00153 | +0.00044 |
| 9 | top_k | 6 | paired | -0.00153 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.14166 | -0.00756 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00623 | -0.00125 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07417 | -0.00247 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.11332 | -0.00509 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00803 | +0.00074 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.07397 | -0.00498 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0034 | 0.0204 | – | – | – |
| 2 | – | – | 0.0041 | 0.0203 | – | – | – |
| 3 | – | – | 0.3890 | – | backward_elimination 0.0162, best_party 0.0149, cost_aware 0.0150, diversity_selection 0.0148, dynamic_selection 0.0403, equal_weights 0.0376, exhaustive_selection 0.0147, forward_selection 0.0153, learned_weights 0.0391, stacking 0.0386, threshold 0.0151, top_k 0.0157 | – | – |
| 4 | – | – | 0.2289 | 0.0251 | – | – | – |
| 5 | – | – | 0.0031 | 0.0189 | – | – | – |
| 6 | – | – | 0.2203 | 0.0220 | – | – | – |
| 7 | – | – | 0.2268 | 0.0221 | – | – | – |
| 8 | – | – | 0.3406 | – | backward_elimination 0.0141, best_party 0.0136, cost_aware 0.0136, diversity_selection 0.0142, dynamic_selection 0.0409, equal_weights 0.0387, exhaustive_selection 0.0136, forward_selection 0.0136, learned_weights 0.0399, stacking 0.0378, threshold 0.0133, top_k 0.0133 | – | – |
| 9 | – | – | 0.3705 | – | backward_elimination 0.0125, best_party 0.0112, cost_aware 0.0116, diversity_selection 0.0114, dynamic_selection 0.0375, equal_weights 0.0403, exhaustive_selection 0.0123, forward_selection 0.0129, learned_weights 0.0392, stacking 0.0389, threshold 0.0131, top_k 0.0126 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
