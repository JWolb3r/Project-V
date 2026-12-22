# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 1 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47845 | 0.88378 |
| 1 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59844 | 0.89163 |
| 1 | bank-marketing | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60869 | 0.89108 |
| 1 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 1 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60437 | 0.89196 |
| 2 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47178 | 0.88311 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60656 | 0.89108 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61532 | 0.89141 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |
| 9 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46987 | 0.88300 |
| 9 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48031 | 0.88389 |
| 9 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52026 | 0.88732 |
| 9 | bank-marketing | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61192 | 0.89030 |
| 9 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |
| 9 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61652 | 0.89196 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01312 | +0.00044 |
| 1 | best_party | 3 | paired | -0.01312 | +0.00044 |
| 1 | cost_aware | 3 | paired | -0.01312 | +0.00044 |
| 1 | diversity_selection | 3 | paired | -0.01312 | +0.00044 |
| 1 | dynamic_selection | 3 | paired | -0.14759 | -0.00840 |
| 1 | equal_weights | 3 | paired | -0.13904 | -0.00774 |
| 1 | exhaustive_selection | 3 | paired | -0.01312 | +0.00044 |
| 1 | forward_selection | 3 | paired | -0.01312 | +0.00044 |
| 1 | learned_weights | 3 | paired | -0.01905 | +0.00011 |
| 1 | stacking | 3 | paired | -0.00880 | -0.00044 |
| 1 | threshold | 3 | paired | -0.01312 | +0.00044 |
| 1 | top_k | 3 | paired | -0.01312 | +0.00044 |
| 2 | – | 8 | paired | -0.15382 | -0.00796 |
| 4 | – | 3 | paired | -0.14856 | -0.00851 |
| 5 | – | 7 | paired | -0.14444 | -0.00807 |
| 6 | backward_elimination | 7 | paired | -0.00153 | +0.00044 |
| 6 | best_party | 7 | paired | -0.00153 | +0.00044 |
| 6 | cost_aware | 7 | paired | -0.00153 | +0.00044 |
| 6 | diversity_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | dynamic_selection | 7 | paired | -0.14347 | -0.00796 |
| 6 | equal_weights | 7 | paired | -0.14160 | -0.00796 |
| 6 | exhaustive_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | forward_selection | 7 | paired | -0.00153 | +0.00044 |
| 6 | learned_weights | 7 | paired | -0.00682 | +0.00000 |
| 6 | stacking | 7 | paired | +0.00195 | +0.00033 |
| 6 | threshold | 7 | paired | -0.00153 | +0.00044 |
| 6 | top_k | 7 | paired | -0.00153 | +0.00044 |
| 9 | backward_elimination | 8 | paired | -0.00623 | +0.00100 |
| 9 | best_party | 8 | paired | -0.00623 | +0.00100 |
| 9 | cost_aware | 8 | paired | -0.00623 | +0.00100 |
| 9 | diversity_selection | 8 | paired | -0.00623 | +0.00100 |
| 9 | dynamic_selection | 8 | paired | -0.15288 | -0.00796 |
| 9 | equal_weights | 8 | paired | -0.14244 | -0.00708 |
| 9 | exhaustive_selection | 8 | paired | -0.00623 | +0.00100 |
| 9 | forward_selection | 8 | paired | -0.00623 | +0.00100 |
| 9 | learned_weights | 8 | paired | -0.10249 | -0.00365 |
| 9 | stacking | 8 | paired | -0.01083 | -0.00066 |
| 9 | threshold | 8 | paired | -0.00623 | +0.00100 |
| 9 | top_k | 8 | paired | -0.00623 | +0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14894 | -0.00818 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14103 | -0.00759 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14798 | -0.00811 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04279 | -0.00118 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00590 | -0.00026 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00696 | +0.00063 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3361 | – | backward_elimination 0.0125, best_party 0.0110, cost_aware 0.0102, diversity_selection 0.0102, dynamic_selection 0.0318, equal_weights 0.0294, exhaustive_selection 0.0105, forward_selection 0.0108, learned_weights 0.0301, stacking 0.0340, threshold 0.0104, top_k 0.0104 | – | – |
| 2 | – | – | 0.0032 | 0.0154 | – | – | – |
| 3 | – | – | 0.2215 | 0.0234 | – | – | – |
| 4 | – | – | 0.0029 | 0.0152 | – | – | – |
| 5 | – | – | 0.0032 | 0.0176 | – | – | – |
| 6 | – | – | 0.3223 | – | backward_elimination 0.0110, best_party 0.0102, cost_aware 0.0114, diversity_selection 0.0096, dynamic_selection 0.0312, equal_weights 0.0288, exhaustive_selection 0.0106, forward_selection 0.0107, learned_weights 0.0307, stacking 0.0313, threshold 0.0109, top_k 0.0105 | – | – |
| 7 | – | – | 0.2168 | 0.0222 | – | – | – |
| 8 | – | – | 0.2183 | 0.0221 | – | – | – |
| 9 | – | – | 0.3218 | – | backward_elimination 0.0114, best_party 0.0109, cost_aware 0.0116, diversity_selection 0.0109, dynamic_selection 0.0304, equal_weights 0.0297, exhaustive_selection 0.0113, forward_selection 0.0114, learned_weights 0.0293, stacking 0.0304, threshold 0.0124, top_k 0.0128 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
