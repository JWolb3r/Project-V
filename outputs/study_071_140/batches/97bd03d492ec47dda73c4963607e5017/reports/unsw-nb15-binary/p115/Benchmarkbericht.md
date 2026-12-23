# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85181 | 0.86235 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83430 | 0.84931 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85181 | 0.86235 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85181 | 0.86235 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83570 | 0.84773 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81685 | 0.82686 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85181 | 0.86235 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85181 | 0.86235 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85568 | 0.86769 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85613 | 0.86691 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82667 | 0.83782 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84474 | 0.85574 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80427 | 0.81367 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78534 | 0.79586 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83549 | 0.84684 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83549 | 0.84684 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79668 | 0.80601 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79131 | 0.80006 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83549 | 0.84684 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.83549 | 0.84684 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81910 | 0.82927 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84427 | 0.85615 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79131 | 0.80006 |
| 4 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82370 | 0.83503 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79939 | 0.80856 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78800 | 0.80751 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78800 | 0.80751 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79939 | 0.80856 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81392 | 0.82495 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78474 | 0.79309 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79939 | 0.80856 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79401 | 0.80327 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81674 | 0.82772 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81562 | 0.82705 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79401 | 0.80327 |
| 5 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79401 | 0.80327 |
| 6 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66303 | 0.67978 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65632 | 0.66618 |
| 9 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76974 | 0.78582 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.01437 | -0.01304 |
| 2 | best_party | 1 | paired | -0.03188 | -0.02609 |
| 2 | cost_aware | 1 | paired | -0.01437 | -0.01304 |
| 2 | diversity_selection | 1 | paired | -0.01437 | -0.01304 |
| 2 | dynamic_selection | 1 | paired | -0.03048 | -0.02766 |
| 2 | equal_weights | 1 | paired | -0.04933 | -0.04853 |
| 2 | exhaustive_selection | 1 | paired | -0.01437 | -0.01304 |
| 2 | forward_selection | 1 | paired | -0.01437 | -0.01304 |
| 2 | learned_weights | 1 | paired | -0.01050 | -0.00770 |
| 2 | stacking | 1 | paired | -0.01005 | -0.00848 |
| 2 | threshold | 1 | paired | -0.03951 | -0.03757 |
| 2 | top_k | 1 | paired | -0.02144 | -0.01965 |
| 4 | backward_elimination | 3 | paired | -0.06174 | -0.06153 |
| 4 | best_party | 3 | paired | -0.08066 | -0.07933 |
| 4 | cost_aware | 3 | paired | -0.03052 | -0.02835 |
| 4 | diversity_selection | 3 | paired | -0.03052 | -0.02835 |
| 4 | dynamic_selection | 3 | paired | -0.06933 | -0.06918 |
| 4 | equal_weights | 3 | paired | -0.07470 | -0.07513 |
| 4 | exhaustive_selection | 3 | paired | -0.03052 | -0.02835 |
| 4 | forward_selection | 3 | paired | -0.03052 | -0.02835 |
| 4 | learned_weights | 3 | paired | -0.04691 | -0.04592 |
| 4 | stacking | 3 | paired | -0.02174 | -0.01904 |
| 4 | threshold | 3 | paired | -0.07470 | -0.07513 |
| 4 | top_k | 3 | paired | -0.04230 | -0.04016 |
| 5 | backward_elimination | 6 | paired | -0.06645 | -0.06658 |
| 5 | best_party | 6 | paired | -0.07785 | -0.06763 |
| 5 | cost_aware | 6 | paired | -0.07785 | -0.06763 |
| 5 | diversity_selection | 6 | paired | -0.06645 | -0.06658 |
| 5 | dynamic_selection | 6 | paired | -0.05192 | -0.05019 |
| 5 | equal_weights | 6 | paired | -0.08110 | -0.08205 |
| 5 | exhaustive_selection | 6 | paired | -0.06645 | -0.06658 |
| 5 | forward_selection | 6 | paired | -0.07183 | -0.07187 |
| 5 | learned_weights | 6 | paired | -0.04911 | -0.04742 |
| 5 | stacking | 6 | paired | -0.05022 | -0.04809 |
| 5 | threshold | 6 | paired | -0.07183 | -0.07187 |
| 5 | top_k | 6 | paired | -0.07183 | -0.07187 |
| 7 | – | 3 | paired | -0.20298 | -0.19541 |
| 8 | – | 6 | paired | -0.20952 | -0.20896 |
| 9 | – | 1 | paired | -0.09644 | -0.08957 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04091 | -0.03634 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16965 | -0.16465 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03711 | -0.03599 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03551 | -0.03368 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06201 | -0.06152 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03711 | -0.03599 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06838 | -0.06857 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06346 | -0.05768 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04752 | -0.04705 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02734 | -0.02520 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03891 | -0.03775 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04519 | -0.04390 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05058 | -0.04901 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2418 | 0.4310 | – | – | – |
| 2 | – | – | 2.7324 | – | backward_elimination 0.5540, best_party 0.3001, cost_aware 0.4563, diversity_selection 0.4799, dynamic_selection 1.1369, equal_weights 1.1868, exhaustive_selection 0.4904, forward_selection 0.4580, learned_weights 1.1140, stacking 1.0835, threshold 0.9280, top_k 0.7294 | – | – |
| 3 | – | – | 5.6431 | 0.4158 | – | – | – |
| 4 | – | – | 2.8283 | – | backward_elimination 0.9581, best_party 0.2305, cost_aware 0.4633, diversity_selection 0.4617, dynamic_selection 1.1642, equal_weights 1.1141, exhaustive_selection 0.4594, forward_selection 0.4542, learned_weights 1.2581, stacking 1.2477, threshold 1.2699, top_k 0.7993 | – | – |
| 5 | – | – | 2.9565 | – | backward_elimination 0.7365, best_party 0.2250, cost_aware 0.2436, diversity_selection 0.6484, dynamic_selection 1.1826, equal_weights 1.0097, exhaustive_selection 0.6302, forward_selection 0.8764, learned_weights 1.1482, stacking 1.2950, threshold 1.1151, top_k 0.9273 | – | – |
| 6 | – | – | 15.5283 | 0.4792 | – | – | – |
| 7 | – | – | 0.0072 | 0.2979 | – | – | – |
| 8 | – | – | 0.0090 | 0.3289 | – | – | – |
| 9 | – | – | 0.0074 | 0.2939 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
