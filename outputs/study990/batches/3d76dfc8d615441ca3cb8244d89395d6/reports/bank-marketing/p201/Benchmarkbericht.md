# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56399 | 0.84905 |
| 2 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 3 | bank-marketing | knn | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 4 | bank-marketing | knn | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56449 | 0.88942 |
| 4 | bank-marketing | knn | 123 | party_local / best_party (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 4 | bank-marketing | knn | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 4 | bank-marketing | knn | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 4 | bank-marketing | knn | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46987 | 0.88300 |
| 4 | bank-marketing | knn | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49337 | 0.88533 |
| 4 | bank-marketing | knn | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 4 | bank-marketing | knn | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 4 | bank-marketing | knn | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52076 | 0.88577 |
| 4 | bank-marketing | knn | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57049 | 0.88897 |
| 4 | bank-marketing | knn | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56449 | 0.88942 |
| 4 | bank-marketing | knn | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60671 | 0.88289 |
| 5 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47470 | 0.88356 |
| 5 | bank-marketing | knn | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49419 | 0.88522 |
| 5 | bank-marketing | knn | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 5 | bank-marketing | knn | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50493 | 0.88621 |
| 5 | bank-marketing | knn | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57749 | 0.89030 |
| 5 | bank-marketing | knn | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54226 | 0.88842 |
| 5 | bank-marketing | knn | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61019 | 0.88886 |
| 6 | bank-marketing | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 6 | bank-marketing | knn | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 6 | bank-marketing | knn | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 6 | bank-marketing | knn | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58885 | 0.89130 |
| 6 | bank-marketing | knn | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48517 | 0.88477 |
| 6 | bank-marketing | knn | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52026 | 0.88732 |
| 6 | bank-marketing | knn | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 6 | bank-marketing | knn | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 6 | bank-marketing | knn | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52409 | 0.88721 |
| 6 | bank-marketing | knn | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57157 | 0.88942 |
| 6 | bank-marketing | knn | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56969 | 0.89008 |
| 6 | bank-marketing | knn | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.87537 |
| 7 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 8 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |
| 9 | bank-marketing | knn | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53659 | 0.87880 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.06241 | -0.03804 |
| 3 | – | 2 | paired | -0.00464 | +0.00398 |
| 4 | backward_elimination | 7 | paired | -0.06190 | +0.00232 |
| 4 | best_party | 7 | paired | -0.01968 | -0.00420 |
| 4 | cost_aware | 7 | paired | -0.01968 | -0.00420 |
| 4 | diversity_selection | 7 | paired | -0.01968 | -0.00420 |
| 4 | dynamic_selection | 7 | paired | -0.15652 | -0.00409 |
| 4 | equal_weights | 7 | paired | -0.13302 | -0.00177 |
| 4 | exhaustive_selection | 7 | paired | -0.01968 | -0.00420 |
| 4 | forward_selection | 7 | paired | -0.01968 | -0.00420 |
| 4 | learned_weights | 7 | paired | -0.10563 | -0.00133 |
| 4 | stacking | 7 | paired | -0.05590 | +0.00188 |
| 4 | threshold | 7 | paired | -0.06190 | +0.00232 |
| 4 | top_k | 7 | paired | -0.01968 | -0.00420 |
| 5 | backward_elimination | 2 | paired | -0.00464 | +0.00398 |
| 5 | best_party | 2 | paired | -0.00464 | +0.00398 |
| 5 | cost_aware | 2 | paired | -0.00464 | +0.00398 |
| 5 | diversity_selection | 2 | paired | -0.00464 | +0.00398 |
| 5 | dynamic_selection | 2 | paired | -0.14013 | -0.00133 |
| 5 | equal_weights | 2 | paired | -0.12065 | +0.00033 |
| 5 | exhaustive_selection | 2 | paired | -0.00464 | +0.00398 |
| 5 | forward_selection | 2 | paired | -0.00464 | +0.00398 |
| 5 | learned_weights | 2 | paired | -0.10990 | +0.00133 |
| 5 | stacking | 2 | paired | -0.03734 | +0.00542 |
| 5 | threshold | 2 | paired | -0.07258 | +0.00354 |
| 5 | top_k | 2 | paired | -0.00464 | +0.00398 |
| 6 | backward_elimination | 8 | paired | -0.01317 | -0.01117 |
| 6 | best_party | 8 | paired | -0.01317 | -0.01117 |
| 6 | cost_aware | 8 | paired | -0.01317 | -0.01117 |
| 6 | diversity_selection | 8 | paired | -0.02506 | +0.00476 |
| 6 | dynamic_selection | 8 | paired | -0.12874 | -0.00177 |
| 6 | equal_weights | 8 | paired | -0.09366 | +0.00077 |
| 6 | exhaustive_selection | 8 | paired | -0.01317 | -0.01117 |
| 6 | forward_selection | 8 | paired | -0.01317 | -0.01117 |
| 6 | learned_weights | 8 | paired | -0.08982 | +0.00066 |
| 6 | stacking | 8 | paired | -0.04234 | +0.00288 |
| 6 | threshold | 8 | paired | -0.04422 | +0.00354 |
| 6 | top_k | 8 | paired | -0.01317 | -0.01117 |
| 9 | – | 8 | paired | -0.07732 | -0.00774 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11578 | -0.00022 |
| knn | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14180 | -0.00240 |
| knn | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04519 | +0.00339 |
| knn | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01250 | -0.00380 |
| knn | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10178 | +0.00022 |
| knn | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01646 | +0.00151 |
| knn | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01250 | -0.00380 |
| knn | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04812 | -0.01393 |
| knn | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02657 | -0.00162 |
| knn | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01250 | -0.00380 |
| knn | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01250 | -0.00380 |
| knn | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05957 | +0.00313 |
| knn | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01250 | -0.00380 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0348 | 1.3135 | – | 16384 | – |
| 2 | – | – | 0.1570 | 1.3232 | – | – | – |
| 3 | – | – | 0.0386 | 0.9863 | – | 53248 | – |
| 4 | – | – | 0.6043 | – | backward_elimination 2.1204, best_party 0.8678, cost_aware 0.7045, diversity_selection 0.7298, dynamic_selection 3.2959, equal_weights 3.3521, exhaustive_selection 0.9871, forward_selection 1.2583, learned_weights 3.7841, stacking 4.2317, threshold 1.7649, top_k 0.6271 | 5165056 | – |
| 5 | – | – | 0.5835 | – | backward_elimination 0.5387, best_party 0.5548, cost_aware 0.5364, diversity_selection 0.6159, dynamic_selection 2.4128, equal_weights 2.2703, exhaustive_selection 0.5890, forward_selection 0.6357, learned_weights 3.1133, stacking 3.8694, threshold 1.2980, top_k 0.9880 | 5488640 | – |
| 6 | – | – | 0.5772 | – | backward_elimination 0.6611, best_party 0.4709, cost_aware 0.3537, diversity_selection 1.3666, dynamic_selection 3.0030, equal_weights 2.4050, exhaustive_selection 0.3749, forward_selection 0.3299, learned_weights 3.0945, stacking 3.0850, threshold 1.9166, top_k 0.3496 | 5742592 | – |
| 7 | – | – | 0.1775 | 1.5761 | – | – | – |
| 8 | – | – | 0.1218 | 1.1874 | – | – | – |
| 9 | – | – | 0.0300 | 0.4781 | – | 413696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
