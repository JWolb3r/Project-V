# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55811 | 0.87327 |
| 3 | bank-marketing | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55124 | 0.88820 |
| 3 | bank-marketing | knn | 42 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 3 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 3 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 3 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50867 | 0.88555 |
| 3 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55124 | 0.88820 |
| 3 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 3 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 3 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55124 | 0.88820 |
| 3 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57448 | 0.88920 |
| 3 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55124 | 0.88820 |
| 3 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 4 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 5 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54422 | 0.86708 |
| 6 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.52601 | 0.88665 |
| 6 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56245 | 0.88798 |
| 6 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 6 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56622 | 0.88853 |
| 6 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57951 | 0.88931 |
| 6 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56245 | 0.88798 |
| 6 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59534 | 0.88942 |
| 7 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57714 | 0.87582 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50538 | 0.88555 |
| 9 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55535 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |
| 9 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56200 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57459 | 0.88931 |
| 9 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55535 | 0.88820 |
| 9 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59020 | 0.88179 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.05672 | -0.01161 |
| 3 | backward_elimination | 8 | paired | -0.06267 | +0.00166 |
| 3 | best_party | 8 | paired | -0.03677 | -0.01073 |
| 3 | cost_aware | 8 | paired | -0.03677 | -0.01073 |
| 3 | diversity_selection | 8 | paired | -0.03677 | -0.01073 |
| 3 | dynamic_selection | 8 | paired | -0.10524 | -0.00100 |
| 3 | equal_weights | 8 | paired | -0.06267 | +0.00166 |
| 3 | exhaustive_selection | 8 | paired | -0.03677 | -0.01073 |
| 3 | forward_selection | 8 | paired | -0.03677 | -0.01073 |
| 3 | learned_weights | 8 | paired | -0.06267 | +0.00166 |
| 3 | stacking | 8 | paired | -0.03943 | +0.00265 |
| 3 | threshold | 8 | paired | -0.06267 | +0.00166 |
| 3 | top_k | 8 | paired | -0.03677 | -0.01073 |
| 5 | – | 4 | paired | -0.08217 | -0.02002 |
| 6 | backward_elimination | 1 | paired | -0.01949 | +0.00453 |
| 6 | best_party | 1 | paired | -0.01949 | +0.00453 |
| 6 | cost_aware | 1 | paired | -0.01949 | +0.00453 |
| 6 | diversity_selection | 1 | paired | -0.01949 | +0.00453 |
| 6 | dynamic_selection | 1 | paired | -0.08882 | +0.00177 |
| 6 | equal_weights | 1 | paired | -0.05239 | +0.00310 |
| 6 | exhaustive_selection | 1 | paired | -0.01949 | +0.00453 |
| 6 | forward_selection | 1 | paired | -0.01949 | +0.00453 |
| 6 | learned_weights | 1 | paired | -0.04861 | +0.00365 |
| 6 | stacking | 1 | paired | -0.03533 | +0.00442 |
| 6 | threshold | 1 | paired | -0.05239 | +0.00310 |
| 6 | top_k | 1 | paired | -0.01949 | +0.00453 |
| 7 | – | 8 | paired | -0.03677 | -0.01073 |
| 9 | backward_elimination | 4 | paired | -0.03619 | -0.00531 |
| 9 | best_party | 4 | paired | -0.03619 | -0.00531 |
| 9 | cost_aware | 4 | paired | -0.03619 | -0.00531 |
| 9 | diversity_selection | 4 | paired | -0.03619 | -0.00531 |
| 9 | dynamic_selection | 4 | paired | -0.12101 | -0.00155 |
| 9 | equal_weights | 4 | paired | -0.07105 | +0.00111 |
| 9 | exhaustive_selection | 4 | paired | -0.03619 | -0.00531 |
| 9 | forward_selection | 4 | paired | -0.03619 | -0.00531 |
| 9 | learned_weights | 4 | paired | -0.06439 | +0.00111 |
| 9 | stacking | 4 | paired | -0.05180 | +0.00221 |
| 9 | threshold | 4 | paired | -0.07105 | +0.00111 |
| 9 | top_k | 4 | paired | -0.03619 | -0.00531 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05856 | -0.01412 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04219 | +0.00310 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06203 | +0.00195 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03945 | +0.00029 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05856 | +0.00214 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10503 | -0.00026 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03082 | -0.00383 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06203 | +0.00195 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1839 | 1.6654 | – | – | – |
| 2 | – | – | 0.0284 | 0.8659 | – | 503808 | – |
| 3 | – | – | 0.2051 | – | backward_elimination 3.0798, best_party 0.9249, cost_aware 0.9740, diversity_selection 0.9612, dynamic_selection 2.7221, equal_weights 2.7441, exhaustive_selection 0.9934, forward_selection 0.8621, learned_weights 2.9004, stacking 2.6923, threshold 2.7515, top_k 0.9496 | 6578176 | – |
| 4 | – | – | 0.1516 | 1.2629 | – | – | – |
| 5 | – | – | 0.0348 | 1.1359 | – | 561152 | – |
| 6 | – | – | 0.2799 | – | backward_elimination 0.9418, best_party 0.9477, cost_aware 1.0034, diversity_selection 1.0082, dynamic_selection 2.8294, equal_weights 2.8125, exhaustive_selection 1.2386, forward_selection 0.7716, learned_weights 3.0804, stacking 3.3588, threshold 2.6213, top_k 0.8562 | 5857280 | – |
| 7 | – | – | 0.0233 | 0.8811 | – | 110592 | – |
| 8 | – | – | 0.1512 | 1.3717 | – | – | – |
| 9 | – | – | 0.2146 | – | backward_elimination 1.0092, best_party 1.0513, cost_aware 0.8955, diversity_selection 0.7267, dynamic_selection 3.0549, equal_weights 2.5571, exhaustive_selection 0.9076, forward_selection 0.7343, learned_weights 2.5142, stacking 2.7863, threshold 3.3548, top_k 0.8195 | 5558272 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
