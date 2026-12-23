# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50948 | 0.88157 |
| 1 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 1 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 1 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52971 | 0.88754 |
| 1 | bank-marketing | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59985 | 0.88997 |
| 1 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 1 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 2 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 3 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51511 | 0.88190 |
| 4 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47845 | 0.88378 |
| 5 | bank-marketing | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59985 | 0.88997 |
| 5 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 5 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50948 | 0.88157 |
| 7 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.88931 |
| 7 | bank-marketing | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60084 | 0.88942 |
| 7 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 7 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 8 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.11327 | -0.00940 |
| 1 | best_party | 9 | paired | -0.00957 | +0.00122 |
| 1 | cost_aware | 9 | paired | -0.00957 | +0.00122 |
| 1 | diversity_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | dynamic_selection | 9 | paired | -0.15382 | -0.00796 |
| 1 | equal_weights | 9 | paired | -0.15382 | -0.00796 |
| 1 | exhaustive_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | forward_selection | 9 | paired | -0.00957 | +0.00122 |
| 1 | learned_weights | 9 | paired | -0.09304 | -0.00343 |
| 1 | stacking | 9 | paired | -0.02290 | -0.00100 |
| 1 | threshold | 9 | paired | -0.00957 | +0.00122 |
| 1 | top_k | 9 | paired | -0.00957 | +0.00122 |
| 2 | – | 4 | paired | -0.01000 | +0.00033 |
| 3 | – | 8 | paired | -0.09827 | -0.00918 |
| 5 | backward_elimination | 8 | paired | -0.00153 | +0.00044 |
| 5 | best_party | 8 | paired | -0.00153 | +0.00044 |
| 5 | cost_aware | 8 | paired | -0.00153 | +0.00044 |
| 5 | diversity_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | dynamic_selection | 8 | paired | -0.14444 | -0.00807 |
| 5 | equal_weights | 8 | paired | -0.14444 | -0.00807 |
| 5 | exhaustive_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | forward_selection | 8 | paired | -0.00153 | +0.00044 |
| 5 | learned_weights | 8 | paired | -0.13493 | -0.00730 |
| 5 | stacking | 8 | paired | -0.01353 | -0.00111 |
| 5 | threshold | 8 | paired | -0.00153 | +0.00044 |
| 5 | top_k | 8 | paired | -0.00153 | +0.00044 |
| 6 | – | 9 | paired | -0.11327 | -0.00940 |
| 7 | backward_elimination | 4 | paired | -0.01000 | +0.00033 |
| 7 | best_party | 4 | paired | -0.01000 | +0.00033 |
| 7 | cost_aware | 4 | paired | -0.01000 | +0.00033 |
| 7 | diversity_selection | 4 | paired | -0.01000 | +0.00033 |
| 7 | dynamic_selection | 4 | paired | -0.14856 | -0.00851 |
| 7 | equal_weights | 4 | paired | -0.14856 | -0.00851 |
| 7 | exhaustive_selection | 4 | paired | -0.01000 | +0.00033 |
| 7 | forward_selection | 4 | paired | -0.01000 | +0.00033 |
| 7 | learned_weights | 4 | paired | -0.07232 | -0.00221 |
| 7 | stacking | 4 | paired | -0.01665 | -0.00210 |
| 7 | threshold | 4 | paired | -0.01000 | +0.00033 |
| 7 | top_k | 4 | paired | -0.01000 | +0.00033 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07385 | -0.00608 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01770 | -0.00140 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04160 | -0.00288 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00703 | +0.00066 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10010 | -0.00431 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4658 | – | backward_elimination 0.0080, best_party 0.0094, cost_aware 0.0091, diversity_selection 0.0092, dynamic_selection 0.0410, equal_weights 0.0412, exhaustive_selection 0.0093, forward_selection 0.0089, learned_weights 0.0416, stacking 0.0406, threshold 0.0091, top_k 0.0090 | – | – |
| 2 | – | – | 0.0032 | 0.0128 | – | – | – |
| 3 | – | – | 0.0035 | 0.0162 | – | – | – |
| 4 | – | – | 0.2250 | 0.0234 | – | – | – |
| 5 | – | – | 0.4776 | – | backward_elimination 0.0098, best_party 0.0107, cost_aware 0.0105, diversity_selection 0.0105, dynamic_selection 0.0442, equal_weights 0.0437, exhaustive_selection 0.0105, forward_selection 0.0098, learned_weights 0.0419, stacking 0.0414, threshold 0.0094, top_k 0.0094 | – | – |
| 6 | – | – | 0.0028 | 0.0119 | – | – | – |
| 7 | – | – | 0.4689 | – | backward_elimination 0.0082, best_party 0.0078, cost_aware 0.0077, diversity_selection 0.0080, dynamic_selection 0.0422, equal_weights 0.0415, exhaustive_selection 0.0073, forward_selection 0.0075, learned_weights 0.0394, stacking 0.0392, threshold 0.0080, top_k 0.0081 | – | – |
| 8 | – | – | 0.2204 | 0.0218 | – | – | – |
| 9 | – | – | 0.2199 | 0.0226 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
