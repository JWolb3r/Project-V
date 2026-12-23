# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 2 | forest-cover-type | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.09365 | 0.48760 |
| 3 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39019 | 0.68620 |
| 3 | forest-cover-type | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37173 | 0.67932 |
| 3 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39038 | 0.68634 |
| 3 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39187 | 0.68682 |
| 3 | forest-cover-type | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 3 | forest-cover-type | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39049 | 0.68642 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 6 | forest-cover-type | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 6 | forest-cover-type | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 6 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34150 | 0.73240 |
| 6 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37523 | 0.72826 |
| 6 | forest-cover-type | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34150 | 0.73240 |
| 6 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 6 | forest-cover-type | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 6 | forest-cover-type | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32555 | 0.72563 |
| 6 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46149 | 0.75798 |
| 6 | forest-cover-type | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34150 | 0.73240 |
| 6 | forest-cover-type | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35402 | 0.66097 |
| 7 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31952 | 0.71842 |
| 7 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32605 | 0.71181 |
| 7 | forest-cover-type | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31952 | 0.71842 |
| 7 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32617 | 0.71439 |
| 7 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46320 | 0.74130 |
| 7 | forest-cover-type | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 7 | forest-cover-type | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32631 | 0.71299 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32026 | 0.71150 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | +0.23266 | +0.22539 |
| 2 | – | 4 | paired | -0.25170 | -0.25807 |
| 3 | backward_elimination | 4 | paired | +0.04514 | -0.05925 |
| 3 | best_party | 4 | paired | +0.04514 | -0.05925 |
| 3 | cost_aware | 4 | paired | +0.04514 | -0.05925 |
| 3 | diversity_selection | 4 | paired | +0.04514 | -0.05925 |
| 3 | dynamic_selection | 4 | paired | +0.04484 | -0.05947 |
| 3 | equal_weights | 4 | paired | +0.02638 | -0.06635 |
| 3 | exhaustive_selection | 4 | paired | +0.04514 | -0.05925 |
| 3 | forward_selection | 4 | paired | +0.04514 | -0.05925 |
| 3 | learned_weights | 4 | paired | +0.04502 | -0.05933 |
| 3 | stacking | 4 | paired | +0.04652 | -0.05885 |
| 3 | threshold | 4 | paired | +0.04514 | -0.05925 |
| 3 | top_k | 4 | paired | +0.04514 | -0.05925 |
| 6 | backward_elimination | 5 | paired | -0.11116 | -0.14525 |
| 6 | best_party | 5 | paired | -0.11116 | -0.14525 |
| 6 | cost_aware | 5 | paired | -0.11116 | -0.14525 |
| 6 | diversity_selection | 5 | paired | -0.12368 | -0.07383 |
| 6 | dynamic_selection | 5 | paired | -0.08995 | -0.07797 |
| 6 | equal_weights | 5 | paired | -0.12368 | -0.07383 |
| 6 | exhaustive_selection | 5 | paired | -0.11116 | -0.14525 |
| 6 | forward_selection | 5 | paired | -0.11116 | -0.14525 |
| 6 | learned_weights | 5 | paired | -0.13963 | -0.08060 |
| 6 | stacking | 5 | paired | -0.00369 | -0.04824 |
| 6 | threshold | 5 | paired | -0.12368 | -0.07383 |
| 6 | top_k | 5 | paired | -0.11116 | -0.14525 |
| 7 | backward_elimination | 8 | paired | +0.23266 | +0.22539 |
| 7 | best_party | 8 | paired | +0.23266 | +0.22539 |
| 7 | cost_aware | 8 | paired | +0.23266 | +0.22539 |
| 7 | diversity_selection | 8 | paired | +0.22587 | +0.23082 |
| 7 | dynamic_selection | 8 | paired | +0.23240 | +0.22420 |
| 7 | equal_weights | 8 | paired | +0.22587 | +0.23082 |
| 7 | exhaustive_selection | 8 | paired | +0.23266 | +0.22539 |
| 7 | forward_selection | 8 | paired | +0.23266 | +0.22539 |
| 7 | learned_weights | 8 | paired | +0.23252 | +0.22678 |
| 7 | stacking | 8 | paired | +0.36954 | +0.25369 |
| 7 | threshold | 8 | paired | +0.23266 | +0.22539 |
| 7 | top_k | 8 | paired | +0.23266 | +0.22539 |
| 9 | – | 5 | paired | -0.14492 | -0.09472 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04597 | +0.02895 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04286 | +0.03021 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05137 | +0.03077 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04911 | +0.03258 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.13746 | +0.04887 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05465 | -0.04247 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05554 | +0.00696 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.06243 | +0.02892 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1635 | 0.7005 | – | 12791808 | – |
| 2 | – | – | 0.1809 | 0.6289 | – | 16650240 | – |
| 3 | – | – | 545.5416 | – | backward_elimination 0.3821, best_party 0.3632, cost_aware 0.3792, diversity_selection 0.3907, dynamic_selection 0.8900, equal_weights 0.7602, exhaustive_selection 0.3768, forward_selection 0.3665, learned_weights 0.7913, stacking 0.7667, threshold 0.3087, top_k 0.3773 | 19972096 | – |
| 4 | – | – | 555.7810 | 0.8413 | – | – | – |
| 5 | – | – | 564.2533 | 0.8286 | – | – | – |
| 6 | – | – | 1081.0028 | – | backward_elimination 0.4165, best_party 0.3828, cost_aware 0.3920, diversity_selection 0.7788, dynamic_selection 0.7056, equal_weights 0.7567, exhaustive_selection 0.3511, forward_selection 0.3475, learned_weights 0.7773, stacking 0.5942, threshold 0.6834, top_k 0.3773 | 20369408 | – |
| 7 | – | – | 1037.1111 | – | backward_elimination 0.4131, best_party 0.3815, cost_aware 0.4154, diversity_selection 0.6911, dynamic_selection 0.7687, equal_weights 0.6516, exhaustive_selection 0.3033, forward_selection 0.3110, learned_weights 0.7365, stacking 0.6993, threshold 0.3959, top_k 0.3046 | 18915328 | – |
| 8 | – | – | 20.4310 | 0.8341 | – | – | – |
| 9 | – | – | 0.1720 | 0.6803 | – | 16314368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
