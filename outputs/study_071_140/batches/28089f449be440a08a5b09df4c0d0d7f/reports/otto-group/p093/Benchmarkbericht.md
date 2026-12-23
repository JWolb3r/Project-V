# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50296 | 0.66823 |
| 2 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58990 | 0.71970 |
| 2 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 2 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.51857 | 0.68512 |
| 2 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66526 | 0.75000 |
| 2 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50296 | 0.66823 |
| 2 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58766 | 0.72689 |
| 3 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37655 | 0.59324 |
| 4 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53097 | 0.65207 |
| 4 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55626 | 0.70435 |
| 4 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 4 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56225 | 0.70249 |
| 4 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66139 | 0.75509 |
| 4 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53097 | 0.65207 |
| 4 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57199 | 0.72204 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47436 | 0.63348 |
| 6 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57851 | 0.71768 |
| 6 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57276 | 0.72269 |
| 6 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66277 | 0.75024 |
| 6 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 6 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58416 | 0.72527 |
| 7 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 8 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47193 | 0.62007 |
| 9 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50296 | 0.66823 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.08319 | -0.03062 |
| 2 | best_party | 5 | paired | -0.16789 | -0.08929 |
| 2 | cost_aware | 5 | paired | -0.08319 | -0.03062 |
| 2 | diversity_selection | 5 | paired | -0.08319 | -0.03062 |
| 2 | dynamic_selection | 5 | paired | -0.08096 | -0.03782 |
| 2 | equal_weights | 5 | paired | -0.08319 | -0.03062 |
| 2 | exhaustive_selection | 5 | paired | -0.08319 | -0.03062 |
| 2 | forward_selection | 5 | paired | -0.08319 | -0.03062 |
| 2 | learned_weights | 5 | paired | -0.15228 | -0.07240 |
| 2 | stacking | 5 | paired | -0.00559 | -0.00751 |
| 2 | threshold | 5 | paired | -0.16789 | -0.08929 |
| 2 | top_k | 5 | paired | -0.08319 | -0.03062 |
| 3 | – | 7 | paired | -0.28576 | -0.16144 |
| 4 | backward_elimination | 7 | paired | -0.09033 | -0.03264 |
| 4 | best_party | 7 | paired | -0.13135 | -0.10262 |
| 4 | cost_aware | 7 | paired | -0.09033 | -0.03264 |
| 4 | diversity_selection | 7 | paired | -0.09033 | -0.03264 |
| 4 | dynamic_selection | 7 | paired | -0.10605 | -0.05034 |
| 4 | equal_weights | 7 | paired | -0.09033 | -0.03264 |
| 4 | exhaustive_selection | 7 | paired | -0.09033 | -0.03264 |
| 4 | forward_selection | 7 | paired | -0.09033 | -0.03264 |
| 4 | learned_weights | 7 | paired | -0.10007 | -0.05220 |
| 4 | stacking | 7 | paired | -0.00092 | +0.00040 |
| 4 | threshold | 7 | paired | -0.13135 | -0.10262 |
| 4 | top_k | 7 | paired | -0.09033 | -0.03264 |
| 6 | backward_elimination | 1 | paired | -0.08012 | -0.02691 |
| 6 | best_party | 1 | paired | -0.18992 | -0.11870 |
| 6 | cost_aware | 1 | paired | -0.08012 | -0.02691 |
| 6 | diversity_selection | 1 | paired | -0.08012 | -0.02691 |
| 6 | dynamic_selection | 1 | paired | -0.08577 | -0.03450 |
| 6 | equal_weights | 1 | paired | -0.08012 | -0.02691 |
| 6 | exhaustive_selection | 1 | paired | -0.08012 | -0.02691 |
| 6 | forward_selection | 1 | paired | -0.08012 | -0.02691 |
| 6 | learned_weights | 1 | paired | -0.09152 | -0.02949 |
| 6 | stacking | 1 | paired | -0.00152 | -0.00194 |
| 6 | threshold | 1 | paired | -0.08012 | -0.02691 |
| 6 | top_k | 1 | paired | -0.08012 | -0.02691 |
| 8 | – | 1 | paired | -0.19235 | -0.13211 |
| 9 | – | 5 | paired | -0.16789 | -0.08929 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16305 | -0.10353 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12646 | -0.07294 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09093 | -0.04089 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00268 | -0.00302 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.21533 | -0.12761 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11462 | -0.05136 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08455 | -0.03006 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.7596 | 0.0471 | – | – | – |
| 2 | – | – | 10.6498 | – | backward_elimination 0.0421, best_party 0.0224, cost_aware 0.0388, diversity_selection 0.0397, dynamic_selection 0.0405, equal_weights 0.0397, exhaustive_selection 0.0411, forward_selection 0.0439, learned_weights 0.0395, stacking 0.0404, threshold 0.0206, top_k 0.0416 | – | – |
| 3 | – | – | 0.0080 | 0.0318 | – | – | – |
| 4 | – | – | 10.1453 | – | backward_elimination 0.0483, best_party 0.0270, cost_aware 0.0458, diversity_selection 0.0493, dynamic_selection 0.0475, equal_weights 0.0487, exhaustive_selection 0.0443, forward_selection 0.0430, learned_weights 0.0432, stacking 0.0437, threshold 0.0220, top_k 0.0423 | – | – |
| 5 | – | – | 13.4300 | 0.0450 | – | – | – |
| 6 | – | – | 10.4268 | – | backward_elimination 0.0411, best_party 0.0219, cost_aware 0.0424, diversity_selection 0.0558, dynamic_selection 0.0455, equal_weights 0.0467, exhaustive_selection 0.0461, forward_selection 0.0425, learned_weights 0.0447, stacking 0.0454, threshold 0.0402, top_k 0.0406 | – | – |
| 7 | – | – | 13.4895 | 0.0473 | – | – | – |
| 8 | – | – | 0.0076 | 0.0327 | – | – | – |
| 9 | – | – | 0.0070 | 0.0322 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
