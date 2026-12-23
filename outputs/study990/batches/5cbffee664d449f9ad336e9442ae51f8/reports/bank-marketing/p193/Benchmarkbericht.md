# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48378 | 0.88356 |
| 2 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51158 | 0.88499 |
| 2 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53301 | 0.88599 |
| 2 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56013 | 0.88831 |
| 2 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 2 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59787 | 0.88588 |
| 3 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51902 | 0.87029 |
| 4 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48780 | 0.88466 |
| 4 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50671 | 0.88499 |
| 4 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53238 | 0.88709 |
| 4 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57403 | 0.88875 |
| 4 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52461 | 0.88577 |
| 4 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61261 | 0.88709 |
| 5 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 6 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51717 | 0.87161 |
| 7 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51023 | 0.88676 |
| 7 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53899 | 0.88709 |
| 7 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 7 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54871 | 0.88610 |
| 7 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57931 | 0.88798 |
| 7 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55827 | 0.88632 |
| 7 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59648 | 0.87449 |
| 8 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52986 | 0.86807 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.01604 | -0.00066 |
| 2 | best_party | 9 | paired | -0.01604 | -0.00066 |
| 2 | cost_aware | 9 | paired | -0.01604 | -0.00066 |
| 2 | diversity_selection | 9 | paired | -0.01604 | -0.00066 |
| 2 | dynamic_selection | 9 | paired | -0.13013 | -0.00299 |
| 2 | equal_weights | 9 | paired | -0.10234 | -0.00155 |
| 2 | exhaustive_selection | 9 | paired | -0.01604 | -0.00066 |
| 2 | forward_selection | 9 | paired | -0.01604 | -0.00066 |
| 2 | learned_weights | 9 | paired | -0.08090 | -0.00055 |
| 2 | stacking | 9 | paired | -0.05378 | +0.00177 |
| 2 | threshold | 9 | paired | -0.01604 | -0.00066 |
| 2 | top_k | 9 | paired | -0.01604 | -0.00066 |
| 3 | – | 9 | paired | -0.09489 | -0.01626 |
| 4 | backward_elimination | 1 | paired | -0.00223 | +0.00221 |
| 4 | best_party | 1 | paired | -0.00223 | +0.00221 |
| 4 | cost_aware | 1 | paired | -0.00223 | +0.00221 |
| 4 | diversity_selection | 1 | paired | -0.00223 | +0.00221 |
| 4 | dynamic_selection | 1 | paired | -0.12704 | -0.00022 |
| 4 | equal_weights | 1 | paired | -0.10812 | +0.00011 |
| 4 | exhaustive_selection | 1 | paired | -0.00223 | +0.00221 |
| 4 | forward_selection | 1 | paired | -0.00223 | +0.00221 |
| 4 | learned_weights | 1 | paired | -0.08245 | +0.00221 |
| 4 | stacking | 1 | paired | -0.04081 | +0.00387 |
| 4 | threshold | 1 | paired | -0.09022 | +0.00088 |
| 4 | top_k | 1 | paired | -0.00223 | +0.00221 |
| 6 | – | 1 | paired | -0.09767 | -0.01327 |
| 7 | backward_elimination | 5 | paired | -0.02991 | -0.01261 |
| 7 | best_party | 5 | paired | -0.02991 | -0.01261 |
| 7 | cost_aware | 5 | paired | -0.02991 | -0.01261 |
| 7 | diversity_selection | 5 | paired | -0.02991 | -0.01261 |
| 7 | dynamic_selection | 5 | paired | -0.11617 | -0.00033 |
| 7 | equal_weights | 5 | paired | -0.08740 | +0.00000 |
| 7 | exhaustive_selection | 5 | paired | -0.02991 | -0.01261 |
| 7 | forward_selection | 5 | paired | -0.02991 | -0.01261 |
| 7 | learned_weights | 5 | paired | -0.07769 | -0.00100 |
| 7 | stacking | 5 | paired | -0.04708 | +0.00088 |
| 7 | threshold | 5 | paired | -0.06812 | -0.00077 |
| 7 | top_k | 5 | paired | -0.02991 | -0.01261 |
| 8 | – | 5 | paired | -0.09653 | -0.01902 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09636 | -0.01618 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12445 | -0.00118 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04722 | +0.00217 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01606 | -0.00369 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05813 | -0.00018 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09929 | -0.00048 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08035 | +0.00022 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1463 | 1.3521 | – | – | – |
| 2 | – | – | 0.1953 | – | backward_elimination 1.0241, best_party 0.9095, cost_aware 0.9173, diversity_selection 0.9220, dynamic_selection 2.6133, equal_weights 2.5968, exhaustive_selection 0.8820, forward_selection 0.7257, learned_weights 1.7004, stacking 1.8531, threshold 0.5977, top_k 0.5980 | 5742592 | – |
| 3 | – | – | 0.0223 | 0.8396 | – | 28672 | – |
| 4 | – | – | 0.1894 | – | backward_elimination 0.5722, best_party 0.5746, cost_aware 0.5795, diversity_selection 0.6046, dynamic_selection 1.7685, equal_weights 1.7163, exhaustive_selection 0.5886, forward_selection 0.5889, learned_weights 1.7417, stacking 1.7633, threshold 1.1707, top_k 0.5987 | 5746688 | – |
| 5 | – | – | 0.1328 | 1.2716 | – | – | – |
| 6 | – | – | 0.0293 | 0.7754 | – | 1093632 | – |
| 7 | – | – | 0.1908 | – | backward_elimination 0.5914, best_party 0.6886, cost_aware 0.6650, diversity_selection 0.6091, dynamic_selection 1.6742, equal_weights 2.5096, exhaustive_selection 0.7412, forward_selection 0.8214, learned_weights 3.2539, stacking 2.6699, threshold 1.8186, top_k 0.8583 | 6754304 | – |
| 8 | – | – | 0.0239 | 0.7924 | – | 442368 | – |
| 9 | – | – | 0.1219 | 1.3795 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
