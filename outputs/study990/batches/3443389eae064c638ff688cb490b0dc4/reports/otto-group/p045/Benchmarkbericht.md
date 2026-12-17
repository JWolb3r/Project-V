# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 3 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42580 | 0.51123 |
| 4 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 5 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42291 | 0.49127 |
| 5 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47092 | 0.62613 |
| 5 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46906 | 0.55931 |
| 5 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54384 | 0.67372 |
| 5 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 5 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48206 | 0.56949 |
| 6 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40040 | 0.48723 |
| 7 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42568 | 0.53450 |
| 8 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42568 | 0.53450 |
| 8 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47861 | 0.63082 |
| 8 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47298 | 0.56408 |
| 8 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54852 | 0.67057 |
| 8 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 8 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48088 | 0.56505 |
| 9 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42580 | 0.51123 |
| 9 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48679 | 0.64544 |
| 9 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46430 | 0.55389 |
| 9 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54074 | 0.67275 |
| 9 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |
| 9 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47699 | 0.56795 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.10518 | -0.10229 |
| 5 | backward_elimination | 1 | paired | -0.05023 | -0.04355 |
| 5 | best_party | 1 | paired | -0.10938 | -0.12177 |
| 5 | cost_aware | 1 | paired | -0.05023 | -0.04355 |
| 5 | diversity_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | dynamic_selection | 1 | paired | -0.06138 | +0.01309 |
| 5 | equal_weights | 1 | paired | -0.05023 | -0.04355 |
| 5 | exhaustive_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | forward_selection | 1 | paired | -0.05023 | -0.04355 |
| 5 | learned_weights | 1 | paired | -0.06323 | -0.05373 |
| 5 | stacking | 1 | paired | +0.01155 | +0.06068 |
| 5 | threshold | 1 | paired | -0.05023 | -0.04355 |
| 5 | top_k | 1 | paired | -0.05023 | -0.04355 |
| 6 | – | 1 | paired | -0.13189 | -0.12581 |
| 7 | – | 4 | paired | -0.11264 | -0.08266 |
| 8 | backward_elimination | 4 | paired | -0.05743 | -0.05212 |
| 8 | best_party | 4 | paired | -0.11264 | -0.08266 |
| 8 | cost_aware | 4 | paired | -0.05743 | -0.05212 |
| 8 | diversity_selection | 4 | paired | -0.05743 | -0.05212 |
| 8 | dynamic_selection | 4 | paired | -0.05971 | +0.01366 |
| 8 | equal_weights | 4 | paired | -0.05743 | -0.05212 |
| 8 | exhaustive_selection | 4 | paired | -0.05743 | -0.05212 |
| 8 | forward_selection | 4 | paired | -0.05743 | -0.05212 |
| 8 | learned_weights | 4 | paired | -0.06533 | -0.05309 |
| 8 | stacking | 4 | paired | +0.01021 | +0.05341 |
| 8 | threshold | 4 | paired | -0.05743 | -0.05212 |
| 8 | top_k | 4 | paired | -0.05743 | -0.05212 |
| 9 | backward_elimination | 2 | paired | -0.05399 | -0.04557 |
| 9 | best_party | 2 | paired | -0.10518 | -0.10229 |
| 9 | cost_aware | 2 | paired | -0.05399 | -0.04557 |
| 9 | diversity_selection | 2 | paired | -0.05399 | -0.04557 |
| 9 | dynamic_selection | 2 | paired | -0.04419 | +0.03192 |
| 9 | equal_weights | 2 | paired | -0.05399 | -0.04557 |
| 9 | exhaustive_selection | 2 | paired | -0.05399 | -0.04557 |
| 9 | forward_selection | 2 | paired | -0.05399 | -0.04557 |
| 9 | learned_weights | 2 | paired | -0.06668 | -0.05963 |
| 9 | stacking | 2 | paired | +0.00975 | +0.05923 |
| 9 | threshold | 2 | paired | -0.05399 | -0.04557 |
| 9 | top_k | 2 | paired | -0.05399 | -0.04557 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01050 | +0.05777 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10907 | -0.10224 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05509 | +0.01955 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11657 | -0.10359 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06508 | -0.05548 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05388 | -0.04708 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5946 | 0.3280 | – | – | – |
| 2 | – | – | 0.5449 | 0.3511 | – | – | – |
| 3 | – | – | 0.0410 | 0.1889 | – | 4329472 | – |
| 4 | – | – | 0.4535 | 0.4531 | – | – | – |
| 5 | – | – | 0.5269 | – | backward_elimination 0.2941, best_party 0.1713, cost_aware 0.3234, diversity_selection 0.3559, dynamic_selection 0.4244, equal_weights 0.3360, exhaustive_selection 0.3448, forward_selection 0.3334, learned_weights 0.3531, stacking 0.3514, threshold 0.3995, top_k 0.3446 | 11239424 | – |
| 6 | – | – | 0.0482 | 0.1733 | – | 2441216 | – |
| 7 | – | – | 0.0357 | 0.2074 | – | 995328 | – |
| 8 | – | – | 0.6962 | – | backward_elimination 0.4171, best_party 0.1103, cost_aware 0.2870, diversity_selection 0.3318, dynamic_selection 0.3018, equal_weights 0.2728, exhaustive_selection 0.3727, forward_selection 0.3471, learned_weights 0.3179, stacking 0.3003, threshold 0.3793, top_k 0.3443 | 11689984 | – |
| 9 | – | – | 0.5691 | – | backward_elimination 0.4316, best_party 0.1031, cost_aware 0.2787, diversity_selection 0.2889, dynamic_selection 0.3014, equal_weights 0.3324, exhaustive_selection 0.3493, forward_selection 0.2690, learned_weights 0.3412, stacking 0.3635, threshold 0.3435, top_k 0.3261 | 13225984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
