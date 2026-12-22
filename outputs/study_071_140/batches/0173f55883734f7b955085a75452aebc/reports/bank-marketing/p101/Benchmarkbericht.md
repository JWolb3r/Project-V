# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 2 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50210 | 0.88566 |
| 2 | bank-marketing | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59018 | 0.89196 |
| 2 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56168 | 0.89063 |
| 2 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63154 | 0.89152 |
| 2 | bank-marketing | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59018 | 0.89196 |
| 2 | bank-marketing | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 3 | bank-marketing | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51413 | 0.88278 |
| 4 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48229 | 0.88433 |
| 4 | bank-marketing | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48700 | 0.88488 |
| 4 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51444 | 0.88698 |
| 4 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61997 | 0.89229 |
| 4 | bank-marketing | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.51217 | 0.88466 |
| 6 | bank-marketing | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49597 | 0.88533 |
| 8 | bank-marketing | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50647 | 0.88599 |
| 8 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56873 | 0.89041 |
| 8 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60604 | 0.89019 |
| 8 | bank-marketing | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 8 | bank-marketing | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60424 | 0.89185 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.00957 | +0.00122 |
| 2 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 2 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 2 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 2 | dynamic_selection | 9 | paired | -0.12065 | -0.00531 |
| 2 | equal_weights | 9 | paired | -0.03257 | +0.00100 |
| 2 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 2 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 2 | learned_weights | 9 | paired | -0.06107 | -0.00033 |
| 2 | stacking | 9 | paired | +0.00879 | +0.00055 |
| 2 | threshold | 9 | paired | -0.03257 | +0.00100 |
| 2 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 3 | – | 1 | paired | -0.10336 | -0.00874 |
| 4 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 4 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 4 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 4 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 4 | dynamic_selection | 7 | paired | -0.13109 | -0.00675 |
| 4 | equal_weights | 7 | paired | -0.12637 | -0.00619 |
| 4 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 4 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 4 | learned_weights | 7 | paired | -0.09894 | -0.00409 |
| 4 | stacking | 7 | paired | +0.00659 | +0.00122 |
| 4 | threshold | 7 | paired | -0.00153 | +0.00044 |
| 4 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 5 | – | 7 | paired | -0.10121 | -0.00641 |
| 6 | – | 9 | paired | -0.00957 | +0.00122 |
| 8 | backward_elimination | 1 | paired | -0.01325 | +0.00033 |
| 8 | best_party | 1 | paired | -0.01325 | +0.00033 |
| 8 | cost_aware | 1 | paired | -0.01325 | +0.00033 |
| 8 | diversity_selection | 1 | paired | -0.01325 | +0.00033 |
| 8 | dynamic_selection | 1 | paired | -0.12152 | -0.00619 |
| 8 | equal_weights | 1 | paired | -0.11103 | -0.00553 |
| 8 | exhaustive_selection | 1 | paired | -0.01325 | +0.00033 |
| 8 | forward_selection | 1 | paired | -0.01325 | +0.00033 |
| 8 | learned_weights | 1 | paired | -0.04876 | -0.00111 |
| 8 | stacking | 1 | paired | -0.01145 | -0.00133 |
| 8 | threshold | 1 | paired | -0.01325 | +0.00033 |
| 8 | top_k | 1 | paired | -0.01325 | +0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01578 | +0.00059 |
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06959 | -0.00184 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08999 | -0.00358 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12442 | -0.00608 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07138 | -0.00464 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00131 | +0.00015 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | +0.00066 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2271 | 0.0310 | – | – | – |
| 2 | – | – | 0.3473 | – | backward_elimination 0.0136, best_party 0.0131, cost_aware 0.0131, diversity_selection 0.0133, dynamic_selection 0.0372, equal_weights 0.0362, exhaustive_selection 0.0135, forward_selection 0.0129, learned_weights 0.0370, stacking 0.0379, threshold 0.0378, top_k 0.0130 | – | – |
| 3 | – | – | 0.0036 | 0.0188 | – | – | – |
| 4 | – | – | 0.3818 | – | backward_elimination 0.0129, best_party 0.0125, cost_aware 0.0124, diversity_selection 0.0121, dynamic_selection 0.0425, equal_weights 0.0388, exhaustive_selection 0.0118, forward_selection 0.0120, learned_weights 0.0394, stacking 0.0383, threshold 0.0120, top_k 0.0119 | – | – |
| 5 | – | – | 0.0037 | 0.0217 | – | – | – |
| 6 | – | – | 0.0051 | 0.0203 | – | – | – |
| 7 | – | – | 0.2248 | 0.0224 | – | – | – |
| 8 | – | – | 0.3585 | – | backward_elimination 0.0126, best_party 0.0129, cost_aware 0.0136, diversity_selection 0.0124, dynamic_selection 0.0409, equal_weights 0.0403, exhaustive_selection 0.0125, forward_selection 0.0130, learned_weights 0.0394, stacking 0.0417, threshold 0.0127, top_k 0.0125 | – | – |
| 9 | – | – | 0.2180 | 0.0215 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
