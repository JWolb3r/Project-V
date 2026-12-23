# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 4 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87351 | 0.88450 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87351 | 0.88450 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87351 | 0.88450 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88482 | 0.89496 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87873 | 0.88920 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88239 | 0.89226 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87928 | 0.88927 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87613 | 0.88650 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88132 | 0.89186 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87613 | 0.88650 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88133 | 0.89181 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87993 | 0.89028 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87613 | 0.88650 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |
| 7 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87219 | 0.88321 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87219 | 0.88321 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87219 | 0.88321 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88086 | 0.89162 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87503 | 0.88598 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87803 | 0.88864 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87846 | 0.88904 |
| 9 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88181 | 0.89230 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 2 | paired | +0.00750 | +0.00931 |
| 5 | backward_elimination | 2 | paired | +0.01327 | +0.01408 |
| 5 | best_party | 2 | paired | +0.00750 | +0.00931 |
| 5 | cost_aware | 2 | paired | +0.00750 | +0.00931 |
| 5 | diversity_selection | 2 | paired | +0.01327 | +0.01408 |
| 5 | dynamic_selection | 2 | paired | +0.01881 | +0.01977 |
| 5 | equal_weights | 2 | paired | +0.01327 | +0.01408 |
| 5 | exhaustive_selection | 2 | paired | +0.01327 | +0.01408 |
| 5 | forward_selection | 2 | paired | +0.01327 | +0.01408 |
| 5 | learned_weights | 2 | paired | +0.01272 | +0.01401 |
| 5 | stacking | 2 | paired | +0.01638 | +0.01707 |
| 5 | threshold | 2 | paired | +0.01327 | +0.01408 |
| 5 | top_k | 2 | paired | +0.01327 | +0.01408 |
| 6 | backward_elimination | 3 | paired | +0.01597 | +0.01716 |
| 6 | best_party | 3 | paired | +0.01597 | +0.01716 |
| 6 | cost_aware | 3 | paired | +0.01597 | +0.01716 |
| 6 | diversity_selection | 3 | paired | +0.01028 | +0.01136 |
| 6 | dynamic_selection | 3 | paired | +0.01548 | +0.01672 |
| 6 | equal_weights | 3 | paired | +0.01028 | +0.01136 |
| 6 | exhaustive_selection | 3 | paired | +0.01597 | +0.01716 |
| 6 | forward_selection | 3 | paired | +0.01597 | +0.01716 |
| 6 | learned_weights | 3 | paired | +0.01549 | +0.01667 |
| 6 | stacking | 3 | paired | +0.01408 | +0.01514 |
| 6 | threshold | 3 | paired | +0.01028 | +0.01136 |
| 6 | top_k | 3 | paired | +0.01597 | +0.01716 |
| 7 | – | 1 | paired | +0.00601 | +0.00782 |
| 8 | backward_elimination | 1 | paired | +0.01228 | +0.01365 |
| 8 | best_party | 1 | paired | +0.00601 | +0.00782 |
| 8 | cost_aware | 1 | paired | +0.00601 | +0.00782 |
| 8 | diversity_selection | 1 | paired | +0.01228 | +0.01365 |
| 8 | dynamic_selection | 1 | paired | +0.01468 | +0.01623 |
| 8 | equal_weights | 1 | paired | +0.01228 | +0.01365 |
| 8 | exhaustive_selection | 1 | paired | +0.01228 | +0.01365 |
| 8 | forward_selection | 1 | paired | +0.01228 | +0.01365 |
| 8 | learned_weights | 1 | paired | +0.00886 | +0.01059 |
| 8 | stacking | 1 | paired | +0.01185 | +0.01325 |
| 8 | threshold | 1 | paired | +0.01228 | +0.01365 |
| 8 | top_k | 1 | paired | +0.01228 | +0.01365 |
| 9 | – | 3 | paired | +0.01597 | +0.01716 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01195 | +0.01303 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01384 | +0.01496 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00983 | +0.01143 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00983 | +0.01143 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01195 | +0.01303 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01384 | +0.01496 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01236 | +0.01375 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01411 | +0.01515 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01195 | +0.01303 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00983 | +0.01143 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01384 | +0.01496 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01632 | +0.01757 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01384 | +0.01496 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.9875 | 0.4187 | – | – | – |
| 2 | – | – | 4.9260 | 0.3927 | – | – | – |
| 3 | – | – | 12.2630 | 0.4695 | – | – | – |
| 4 | – | – | 0.0102 | 0.3555 | – | – | – |
| 5 | – | – | 3.2524 | – | backward_elimination 0.7585, best_party 0.2944, cost_aware 0.2691, diversity_selection 0.5363, dynamic_selection 0.6344, equal_weights 0.7102, exhaustive_selection 0.5330, forward_selection 0.5420, learned_weights 0.5399, stacking 0.5186, threshold 0.5965, top_k 0.6140 | – | – |
| 6 | – | – | 3.2042 | – | backward_elimination 0.2829, best_party 0.2664, cost_aware 0.2636, diversity_selection 0.5213, dynamic_selection 0.5725, equal_weights 0.6444, exhaustive_selection 0.3362, forward_selection 0.2736, learned_weights 0.5499, stacking 0.5787, threshold 0.5739, top_k 0.2769 | – | – |
| 7 | – | – | 0.0130 | 0.3461 | – | – | – |
| 8 | – | – | 3.3057 | – | backward_elimination 0.5829, best_party 0.2817, cost_aware 0.2891, diversity_selection 0.4814, dynamic_selection 0.5093, equal_weights 0.5005, exhaustive_selection 0.5314, forward_selection 0.5881, learned_weights 0.6030, stacking 0.5992, threshold 0.5990, top_k 0.5379 | – | – |
| 9 | – | – | 0.0131 | 0.3814 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
