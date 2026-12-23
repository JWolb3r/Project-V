# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 3 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 3 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48035 | 0.88400 |
| 3 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 3 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57184 | 0.89030 |
| 3 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60257 | 0.88997 |
| 3 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54531 | 0.88864 |
| 3 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58677 | 0.88942 |
| 4 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47084 | 0.88311 |
| 4 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49435 | 0.88555 |
| 4 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 4 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51605 | 0.88698 |
| 4 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60073 | 0.89262 |
| 4 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54718 | 0.88997 |
| 4 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59520 | 0.88831 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48023 | 0.88367 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49768 | 0.88533 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52041 | 0.88754 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61152 | 0.88997 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56991 | 0.89030 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60415 | 0.89085 |
| 6 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58472 | 0.88698 |
| 7 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54028 | 0.88345 |
| 8 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.02466 | -0.00630 |
| 3 | backward_elimination | 1 | paired | -0.02112 | -0.00276 |
| 3 | best_party | 1 | paired | -0.02112 | -0.00276 |
| 3 | cost_aware | 1 | paired | -0.02112 | -0.00276 |
| 3 | diversity_selection | 1 | paired | -0.02112 | -0.00276 |
| 3 | dynamic_selection | 1 | paired | -0.13798 | -0.00907 |
| 3 | equal_weights | 1 | paired | -0.12754 | -0.00818 |
| 3 | exhaustive_selection | 1 | paired | -0.02112 | -0.00276 |
| 3 | forward_selection | 1 | paired | -0.02112 | -0.00276 |
| 3 | learned_weights | 1 | paired | -0.03605 | -0.00188 |
| 3 | stacking | 1 | paired | -0.00532 | -0.00221 |
| 3 | threshold | 1 | paired | -0.06258 | -0.00354 |
| 3 | top_k | 1 | paired | -0.02112 | -0.00276 |
| 4 | backward_elimination | 9 | paired | -0.02466 | -0.00630 |
| 4 | best_party | 9 | paired | -0.02466 | -0.00630 |
| 4 | cost_aware | 9 | paired | -0.02466 | -0.00630 |
| 4 | diversity_selection | 9 | paired | -0.02466 | -0.00630 |
| 4 | dynamic_selection | 9 | paired | -0.14902 | -0.01150 |
| 4 | equal_weights | 9 | paired | -0.12551 | -0.00907 |
| 4 | exhaustive_selection | 9 | paired | -0.02466 | -0.00630 |
| 4 | forward_selection | 9 | paired | -0.02466 | -0.00630 |
| 4 | learned_weights | 9 | paired | -0.10381 | -0.00763 |
| 4 | stacking | 9 | paired | -0.01913 | -0.00199 |
| 4 | threshold | 9 | paired | -0.07268 | -0.00464 |
| 4 | top_k | 9 | paired | -0.02466 | -0.00630 |
| 5 | backward_elimination | 8 | paired | +0.00366 | +0.00033 |
| 5 | best_party | 8 | paired | +0.00366 | +0.00033 |
| 5 | cost_aware | 8 | paired | +0.00366 | +0.00033 |
| 5 | diversity_selection | 8 | paired | +0.00366 | +0.00033 |
| 5 | dynamic_selection | 8 | paired | -0.12026 | -0.00686 |
| 5 | equal_weights | 8 | paired | -0.10280 | -0.00520 |
| 5 | exhaustive_selection | 8 | paired | +0.00366 | +0.00033 |
| 5 | forward_selection | 8 | paired | +0.00366 | +0.00033 |
| 5 | learned_weights | 8 | paired | -0.08008 | -0.00299 |
| 5 | stacking | 8 | paired | +0.01103 | -0.00055 |
| 5 | threshold | 8 | paired | -0.03057 | -0.00022 |
| 5 | top_k | 8 | paired | +0.00366 | +0.00033 |
| 6 | – | 1 | paired | -0.02317 | -0.00520 |
| 7 | – | 8 | paired | -0.06021 | -0.00708 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13575 | -0.00914 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00447 | -0.00159 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05528 | -0.00280 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11862 | -0.00748 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.00417 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03601 | -0.00619 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01404 | -0.00291 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0723 | 0.0634 | – | – | – |
| 2 | – | – | 0.0223 | 0.0563 | – | – | – |
| 3 | – | – | 2.8519 | – | backward_elimination 0.0584, best_party 0.0556, cost_aware 0.0569, diversity_selection 0.0575, dynamic_selection 0.2542, equal_weights 0.2489, exhaustive_selection 0.0598, forward_selection 0.0570, learned_weights 0.2558, stacking 0.2473, threshold 0.1619, top_k 0.0564 | – | – |
| 4 | – | – | 2.7356 | – | backward_elimination 0.0525, best_party 0.0512, cost_aware 0.0513, diversity_selection 0.0510, dynamic_selection 0.2557, equal_weights 0.2460, exhaustive_selection 0.0507, forward_selection 0.0646, learned_weights 0.2524, stacking 0.2494, threshold 0.1625, top_k 0.0507 | – | – |
| 5 | – | – | 2.6246 | – | backward_elimination 0.0416, best_party 0.0411, cost_aware 0.0407, diversity_selection 0.0409, dynamic_selection 0.2400, equal_weights 0.2400, exhaustive_selection 0.0415, forward_selection 0.0446, learned_weights 0.2426, stacking 0.2377, threshold 0.0942, top_k 0.0446 | – | – |
| 6 | – | – | 0.0186 | 0.0509 | – | – | – |
| 7 | – | – | 0.0194 | 0.0527 | – | – | – |
| 8 | – | – | 1.0450 | 0.0628 | – | – | – |
| 9 | – | – | 1.0255 | 0.0638 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
