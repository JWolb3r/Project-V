# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 2 | bank-marketing | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47965 | 0.88212 |
| 3 | bank-marketing | linear_svm | 42 | central | identity / 1 | 0.61749 | 0.89152 |
| 4 | bank-marketing | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 5 | bank-marketing | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49136 | 0.88477 |
| 5 | bank-marketing | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52657 | 0.88743 |
| 5 | bank-marketing | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54517 | 0.88931 |
| 5 | bank-marketing | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60959 | 0.89008 |
| 5 | bank-marketing | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 5 | bank-marketing | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61731 | 0.89097 |
| 6 | bank-marketing | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48878 | 0.88488 |
| 6 | bank-marketing | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52160 | 0.88698 |
| 6 | bank-marketing | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 6 | bank-marketing | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61319 | 0.89008 |
| 6 | bank-marketing | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 6 | bank-marketing | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.61495 | 0.89152 |
| 7 | bank-marketing | linear_svm | 456 | central | identity / 1 | 0.61338 | 0.89108 |
| 8 | bank-marketing | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47370 | 0.88334 |
| 8 | bank-marketing | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52433 | 0.88754 |
| 8 | bank-marketing | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55965 | 0.89063 |
| 8 | bank-marketing | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60512 | 0.88986 |
| 8 | bank-marketing | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 9 | bank-marketing | linear_svm | 123 | central | identity / 1 | 0.62275 | 0.89097 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00544 | +0.00000 |
| 2 | – | 3 | paired | -0.13784 | -0.00940 |
| 4 | – | 7 | paired | +0.00157 | +0.00044 |
| 5 | backward_elimination | 9 | paired | -0.00544 | +0.00000 |
| 5 | best_party | 9 | paired | -0.00544 | +0.00000 |
| 5 | cost_aware | 9 | paired | -0.00544 | +0.00000 |
| 5 | diversity_selection | 9 | paired | -0.00544 | +0.00000 |
| 5 | dynamic_selection | 9 | paired | -0.13139 | -0.00619 |
| 5 | equal_weights | 9 | paired | -0.09618 | -0.00354 |
| 5 | exhaustive_selection | 9 | paired | -0.00544 | +0.00000 |
| 5 | forward_selection | 9 | paired | -0.00544 | +0.00000 |
| 5 | learned_weights | 9 | paired | -0.07758 | -0.00166 |
| 5 | stacking | 9 | paired | -0.01316 | -0.00088 |
| 5 | threshold | 9 | paired | -0.00544 | +0.00000 |
| 5 | top_k | 9 | paired | -0.00544 | +0.00000 |
| 6 | backward_elimination | 7 | paired | +0.00157 | +0.00044 |
| 6 | best_party | 7 | paired | +0.00157 | +0.00044 |
| 6 | cost_aware | 7 | paired | +0.00157 | +0.00044 |
| 6 | diversity_selection | 7 | paired | +0.00157 | +0.00044 |
| 6 | dynamic_selection | 7 | paired | -0.12460 | -0.00619 |
| 6 | equal_weights | 7 | paired | -0.09178 | -0.00409 |
| 6 | exhaustive_selection | 7 | paired | +0.00157 | +0.00044 |
| 6 | forward_selection | 7 | paired | +0.00157 | +0.00044 |
| 6 | learned_weights | 7 | paired | -0.00923 | -0.00022 |
| 6 | stacking | 7 | paired | -0.00019 | -0.00100 |
| 6 | threshold | 7 | paired | +0.00157 | +0.00044 |
| 6 | top_k | 7 | paired | +0.00157 | +0.00044 |
| 8 | backward_elimination | 3 | paired | -0.00853 | +0.00022 |
| 8 | best_party | 3 | paired | -0.00853 | +0.00022 |
| 8 | cost_aware | 3 | paired | -0.00853 | +0.00022 |
| 8 | diversity_selection | 3 | paired | -0.00853 | +0.00022 |
| 8 | dynamic_selection | 3 | paired | -0.14379 | -0.00818 |
| 8 | equal_weights | 3 | paired | -0.09316 | -0.00398 |
| 8 | exhaustive_selection | 3 | paired | -0.00853 | +0.00022 |
| 8 | forward_selection | 3 | paired | -0.00853 | +0.00022 |
| 8 | learned_weights | 3 | paired | -0.05784 | -0.00088 |
| 8 | stacking | 3 | paired | -0.01238 | -0.00166 |
| 8 | threshold | 3 | paired | -0.00853 | +0.00022 |
| 8 | top_k | 3 | paired | -0.00853 | +0.00022 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09371 | -0.00387 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04822 | -0.00092 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04724 | -0.00299 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00858 | -0.00118 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13326 | -0.00686 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00413 | +0.00022 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0029 | 0.0165 | – | – | – |
| 2 | – | – | 0.0031 | 0.0174 | – | – | – |
| 3 | – | – | 0.2172 | 0.0214 | – | – | – |
| 4 | – | – | 0.0033 | 0.0176 | – | – | – |
| 5 | – | – | 0.2390 | – | backward_elimination 0.0129, best_party 0.0112, cost_aware 0.0115, diversity_selection 0.0116, dynamic_selection 0.0244, equal_weights 0.0246, exhaustive_selection 0.0123, forward_selection 0.0114, learned_weights 0.0228, stacking 0.0294, threshold 0.0127, top_k 0.0119 | – | – |
| 6 | – | – | 0.2419 | – | backward_elimination 0.0127, best_party 0.0120, cost_aware 0.0119, diversity_selection 0.0120, dynamic_selection 0.0235, equal_weights 0.0240, exhaustive_selection 0.0123, forward_selection 0.0115, learned_weights 0.0225, stacking 0.0229, threshold 0.0116, top_k 0.0115 | – | – |
| 7 | – | – | 0.2149 | 0.0217 | – | – | – |
| 8 | – | – | 0.2532 | – | backward_elimination 0.0118, best_party 0.0121, cost_aware 0.0117, diversity_selection 0.0121, dynamic_selection 0.0249, equal_weights 0.0232, exhaustive_selection 0.0117, forward_selection 0.0119, learned_weights 0.0231, stacking 0.0231, threshold 0.0119, top_k 0.0117 | – | – |
| 9 | – | – | 0.2175 | 0.0212 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
