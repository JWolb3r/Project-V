# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48216 | 0.88400 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50162 | 0.88477 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50746 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56894 | 0.88743 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52269 | 0.88632 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58347 | 0.88964 |
| 3 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 4 | bank-marketing | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56916 | 0.89019 |
| 4 | bank-marketing | knn | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 4 | bank-marketing | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 4 | bank-marketing | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 4 | bank-marketing | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47360 | 0.88300 |
| 4 | bank-marketing | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50772 | 0.88533 |
| 4 | bank-marketing | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 4 | bank-marketing | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 4 | bank-marketing | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51634 | 0.88621 |
| 4 | bank-marketing | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56645 | 0.88942 |
| 4 | bank-marketing | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53355 | 0.88765 |
| 4 | bank-marketing | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 5 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47274 | 0.88322 |
| 5 | bank-marketing | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49121 | 0.88444 |
| 5 | bank-marketing | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 5 | bank-marketing | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52308 | 0.88687 |
| 5 | bank-marketing | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56460 | 0.88886 |
| 5 | bank-marketing | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55824 | 0.88842 |
| 5 | bank-marketing | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59308 | 0.87725 |
| 6 | bank-marketing | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58545 | 0.88134 |
| 7 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 8 | bank-marketing | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55221 | 0.87814 |
| 9 | bank-marketing | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58882 | 0.84529 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03136 | +0.00476 |
| 2 | best_party | 1 | paired | -0.03136 | +0.00476 |
| 2 | cost_aware | 1 | paired | -0.03136 | +0.00476 |
| 2 | diversity_selection | 1 | paired | -0.03136 | +0.00476 |
| 2 | dynamic_selection | 1 | paired | -0.13267 | -0.00088 |
| 2 | equal_weights | 1 | paired | -0.11321 | -0.00011 |
| 2 | exhaustive_selection | 1 | paired | -0.03136 | +0.00476 |
| 2 | forward_selection | 1 | paired | -0.03136 | +0.00476 |
| 2 | learned_weights | 1 | paired | -0.10737 | +0.00000 |
| 2 | stacking | 1 | paired | -0.04589 | +0.00254 |
| 2 | threshold | 1 | paired | -0.09214 | +0.00144 |
| 2 | top_k | 1 | paired | -0.03136 | +0.00476 |
| 4 | backward_elimination | 3 | paired | -0.05724 | +0.00310 |
| 4 | best_party | 3 | paired | -0.04095 | -0.00575 |
| 4 | cost_aware | 3 | paired | -0.04095 | -0.00575 |
| 4 | diversity_selection | 3 | paired | -0.04095 | -0.00575 |
| 4 | dynamic_selection | 3 | paired | -0.15280 | -0.00409 |
| 4 | equal_weights | 3 | paired | -0.11867 | -0.00177 |
| 4 | exhaustive_selection | 3 | paired | -0.04095 | -0.00575 |
| 4 | forward_selection | 3 | paired | -0.04095 | -0.00575 |
| 4 | learned_weights | 3 | paired | -0.11005 | -0.00088 |
| 4 | stacking | 3 | paired | -0.05995 | +0.00232 |
| 4 | threshold | 3 | paired | -0.09284 | +0.00055 |
| 4 | top_k | 3 | paired | -0.04095 | -0.00575 |
| 5 | backward_elimination | 7 | paired | -0.02083 | -0.00929 |
| 5 | best_party | 7 | paired | -0.02083 | -0.00929 |
| 5 | cost_aware | 7 | paired | -0.02083 | -0.00929 |
| 5 | diversity_selection | 7 | paired | -0.02083 | -0.00929 |
| 5 | dynamic_selection | 7 | paired | -0.14117 | -0.00332 |
| 5 | equal_weights | 7 | paired | -0.12270 | -0.00210 |
| 5 | exhaustive_selection | 7 | paired | -0.02083 | -0.00929 |
| 5 | forward_selection | 7 | paired | -0.02083 | -0.00929 |
| 5 | learned_weights | 7 | paired | -0.09083 | +0.00033 |
| 5 | stacking | 7 | paired | -0.04931 | +0.00232 |
| 5 | threshold | 7 | paired | -0.05567 | +0.00188 |
| 5 | top_k | 7 | paired | -0.02083 | -0.00929 |
| 6 | – | 3 | paired | -0.04095 | -0.00575 |
| 8 | – | 1 | paired | -0.06262 | -0.00675 |
| 9 | – | 7 | paired | -0.02509 | -0.04125 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10275 | -0.00018 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05171 | +0.00240 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14221 | -0.00276 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04289 | -0.01791 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03105 | -0.00343 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08022 | +0.00129 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11819 | -0.00133 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03648 | -0.00048 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1741 | 1.6578 | – | – | – |
| 2 | – | – | 0.7439 | – | backward_elimination 0.7475, best_party 0.6503, cost_aware 0.6164, diversity_selection 0.5951, dynamic_selection 2.5731, equal_weights 3.0306, exhaustive_selection 0.6046, forward_selection 0.6025, learned_weights 2.7508, stacking 3.1817, threshold 1.4950, top_k 0.6074 | 6725632 | – |
| 3 | – | – | 0.1857 | 1.6701 | – | – | – |
| 4 | – | – | 0.6409 | – | backward_elimination 0.9929, best_party 0.2428, cost_aware 0.3034, diversity_selection 0.2579, dynamic_selection 2.5889, equal_weights 2.2045, exhaustive_selection 0.2576, forward_selection 0.2437, learned_weights 2.3827, stacking 2.1894, threshold 1.0775, top_k 0.2584 | 5996544 | – |
| 5 | – | – | 0.7344 | – | backward_elimination 0.1447, best_party 0.1679, cost_aware 0.1809, diversity_selection 0.1742, dynamic_selection 2.4307, equal_weights 3.1933, exhaustive_selection 0.1806, forward_selection 0.2394, learned_weights 2.6078, stacking 2.6120, threshold 1.7361, top_k 0.1941 | 6873088 | – |
| 6 | – | – | 0.0307 | 0.3874 | – | 53248 | – |
| 7 | – | – | 0.1330 | 1.2720 | – | – | – |
| 8 | – | – | 0.0359 | 0.3347 | – | 1097728 | – |
| 9 | – | – | 0.0355 | 0.8485 | – | 331776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
