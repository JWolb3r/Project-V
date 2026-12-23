# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57424 | 0.87394 |
| 3 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46984 | 0.88289 |
| 3 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47084 | 0.88311 |
| 3 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48494 | 0.88422 |
| 3 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.58371 | 0.88986 |
| 3 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 3 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59843 | 0.88732 |
| 4 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47566 | 0.88367 |
| 4 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47945 | 0.88400 |
| 4 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52827 | 0.88765 |
| 4 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59016 | 0.88986 |
| 4 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 4 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47184 | 0.88334 |
| 6 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47841 | 0.88367 |
| 6 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 6 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49994 | 0.88477 |
| 6 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59078 | 0.88632 |
| 6 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55655 | 0.88588 |
| 6 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61695 | 0.88665 |
| 7 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60246 | 0.88942 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53003 | 0.86918 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.05215 | -0.01316 |
| 3 | backward_elimination | 1 | paired | -0.01640 | +0.00243 |
| 3 | best_party | 1 | paired | -0.01640 | +0.00243 |
| 3 | cost_aware | 1 | paired | -0.01640 | +0.00243 |
| 3 | diversity_selection | 1 | paired | -0.01640 | +0.00243 |
| 3 | dynamic_selection | 1 | paired | -0.14499 | -0.00199 |
| 3 | equal_weights | 1 | paired | -0.14399 | -0.00177 |
| 3 | exhaustive_selection | 1 | paired | -0.01640 | +0.00243 |
| 3 | forward_selection | 1 | paired | -0.01640 | +0.00243 |
| 3 | learned_weights | 1 | paired | -0.12989 | -0.00066 |
| 3 | stacking | 1 | paired | -0.03112 | +0.00498 |
| 3 | threshold | 1 | paired | -0.01640 | +0.00243 |
| 3 | top_k | 1 | paired | -0.01640 | +0.00243 |
| 4 | backward_elimination | 8 | paired | -0.01145 | +0.00288 |
| 4 | best_party | 8 | paired | -0.01145 | +0.00288 |
| 4 | cost_aware | 8 | paired | -0.01145 | +0.00288 |
| 4 | diversity_selection | 8 | paired | -0.01145 | +0.00288 |
| 4 | dynamic_selection | 8 | paired | -0.13825 | -0.00288 |
| 4 | equal_weights | 8 | paired | -0.13447 | -0.00254 |
| 4 | exhaustive_selection | 8 | paired | -0.01145 | +0.00288 |
| 4 | forward_selection | 8 | paired | -0.01145 | +0.00288 |
| 4 | learned_weights | 8 | paired | -0.08565 | +0.00111 |
| 4 | stacking | 8 | paired | -0.02375 | +0.00332 |
| 4 | threshold | 8 | paired | -0.01145 | +0.00288 |
| 4 | top_k | 8 | paired | -0.01145 | +0.00288 |
| 6 | backward_elimination | 5 | paired | -0.00944 | -0.00044 |
| 6 | best_party | 5 | paired | -0.00944 | -0.00044 |
| 6 | cost_aware | 5 | paired | -0.00944 | -0.00044 |
| 6 | diversity_selection | 5 | paired | -0.00944 | -0.00044 |
| 6 | dynamic_selection | 5 | paired | -0.15455 | -0.00376 |
| 6 | equal_weights | 5 | paired | -0.14798 | -0.00343 |
| 6 | exhaustive_selection | 5 | paired | -0.00944 | -0.00044 |
| 6 | forward_selection | 5 | paired | -0.00944 | -0.00044 |
| 6 | learned_weights | 5 | paired | -0.12645 | -0.00232 |
| 6 | stacking | 5 | paired | -0.03562 | -0.00077 |
| 6 | threshold | 5 | paired | -0.06984 | -0.00122 |
| 6 | top_k | 5 | paired | -0.00944 | -0.00044 |
| 7 | – | 8 | paired | -0.01145 | +0.00288 |
| 9 | – | 1 | paired | -0.08481 | -0.01570 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04947 | -0.00866 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03257 | +0.00136 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14593 | -0.00288 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14215 | -0.00258 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03016 | +0.00251 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01243 | +0.00162 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11400 | -0.00063 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1618 | 1.3179 | – | – | – |
| 2 | – | – | 0.0273 | 0.2267 | – | 503808 | – |
| 3 | – | – | 0.6997 | – | backward_elimination 1.5958, best_party 1.3069, cost_aware 1.6044, diversity_selection 1.3698, dynamic_selection 3.4659, equal_weights 3.4089, exhaustive_selection 2.0078, forward_selection 1.4391, learned_weights 3.4109, stacking 3.4358, threshold 1.5191, top_k 1.5484 | 5672960 | – |
| 4 | – | – | 0.7147 | – | backward_elimination 1.6656, best_party 1.7152, cost_aware 1.6723, diversity_selection 1.9221, dynamic_selection 4.6733, equal_weights 3.8410, exhaustive_selection 1.5475, forward_selection 1.9205, learned_weights 4.6465, stacking 4.3535, threshold 1.9065, top_k 1.8805 | 5414912 | – |
| 5 | – | – | 0.2134 | 1.6729 | – | – | – |
| 6 | – | – | 0.6898 | – | backward_elimination 0.9438, best_party 1.0286, cost_aware 1.0139, diversity_selection 0.8556, dynamic_selection 2.9080, equal_weights 2.7155, exhaustive_selection 0.8339, forward_selection 0.8939, learned_weights 2.5321, stacking 2.4865, threshold 1.0942, top_k 0.7203 | 6025216 | – |
| 7 | – | – | 0.0291 | 1.4474 | – | 61440 | – |
| 8 | – | – | 0.1554 | 1.5246 | – | – | – |
| 9 | – | – | 0.0331 | 0.1588 | – | 1073152 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
