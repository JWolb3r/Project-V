# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26647 | 0.63595 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16424 | 0.54889 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20360 | 0.57763 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27999 | 0.65409 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34964 | 0.71615 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26647 | 0.63595 |
| 1 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30027 | 0.67431 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26647 | 0.63595 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21008 | 0.56371 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20481 | 0.58292 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24147 | 0.60041 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22294 | 0.54904 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27259 | 0.62380 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27259 | 0.62380 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.15740 | 0.54015 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21668 | 0.58132 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27259 | 0.62380 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27259 | 0.62380 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22962 | 0.58289 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32943 | 0.72214 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21668 | 0.58132 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27259 | 0.62380 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24843 | 0.60897 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25674 | 0.62145 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25674 | 0.62145 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25120 | 0.61872 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.18811 | 0.56232 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24221 | 0.60210 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25783 | 0.61239 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25120 | 0.61872 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24372 | 0.60567 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32729 | 0.71477 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25532 | 0.62203 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25674 | 0.62145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.03902 | -0.03506 |
| 1 | best_party | 3 | paired | -0.07282 | -0.07342 |
| 1 | cost_aware | 3 | paired | -0.03902 | -0.03506 |
| 1 | diversity_selection | 3 | paired | -0.03902 | -0.03506 |
| 1 | dynamic_selection | 3 | paired | -0.17505 | -0.16048 |
| 1 | equal_weights | 3 | paired | -0.13569 | -0.13174 |
| 1 | exhaustive_selection | 3 | paired | -0.03902 | -0.03506 |
| 1 | forward_selection | 3 | paired | -0.03902 | -0.03506 |
| 1 | learned_weights | 3 | paired | -0.05930 | -0.05528 |
| 1 | stacking | 3 | paired | +0.01035 | +0.00679 |
| 1 | threshold | 3 | paired | -0.07282 | -0.07342 |
| 1 | top_k | 3 | paired | -0.03902 | -0.03506 |
| 2 | – | 3 | paired | -0.07282 | -0.07342 |
| 5 | – | 4 | paired | -0.13033 | -0.14401 |
| 7 | – | 6 | paired | -0.13540 | -0.12505 |
| 8 | backward_elimination | 4 | paired | -0.09894 | -0.10731 |
| 8 | best_party | 4 | paired | -0.11747 | -0.15868 |
| 8 | cost_aware | 4 | paired | -0.06782 | -0.08392 |
| 8 | diversity_selection | 4 | paired | -0.06782 | -0.08392 |
| 8 | dynamic_selection | 4 | paired | -0.18301 | -0.16756 |
| 8 | equal_weights | 4 | paired | -0.12373 | -0.12640 |
| 8 | exhaustive_selection | 4 | paired | -0.06782 | -0.08392 |
| 8 | forward_selection | 4 | paired | -0.06782 | -0.08392 |
| 8 | learned_weights | 4 | paired | -0.11079 | -0.12483 |
| 8 | stacking | 4 | paired | -0.01098 | +0.01442 |
| 8 | threshold | 4 | paired | -0.12373 | -0.12640 |
| 8 | top_k | 4 | paired | -0.06782 | -0.08392 |
| 9 | backward_elimination | 6 | paired | -0.09179 | -0.09900 |
| 9 | best_party | 6 | paired | -0.08347 | -0.08652 |
| 9 | cost_aware | 6 | paired | -0.08347 | -0.08652 |
| 9 | diversity_selection | 6 | paired | -0.08902 | -0.08925 |
| 9 | dynamic_selection | 6 | paired | -0.15211 | -0.14565 |
| 9 | equal_weights | 6 | paired | -0.09801 | -0.10587 |
| 9 | exhaustive_selection | 6 | paired | -0.08239 | -0.09558 |
| 9 | forward_selection | 6 | paired | -0.08902 | -0.08925 |
| 9 | learned_weights | 6 | paired | -0.09649 | -0.10230 |
| 9 | stacking | 6 | paired | -0.01293 | +0.00680 |
| 9 | threshold | 6 | paired | -0.08490 | -0.08594 |
| 9 | top_k | 6 | paired | -0.08347 | -0.08652 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09382 | -0.09525 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06308 | -0.07152 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09126 | -0.10621 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06344 | -0.06850 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00452 | +0.00934 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06529 | -0.06941 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06529 | -0.06941 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06344 | -0.06850 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11914 | -0.12134 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17006 | -0.15790 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11285 | -0.11416 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07658 | -0.08045 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08886 | -0.09414 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.9049 | – | backward_elimination 0.6736, best_party 0.2989, cost_aware 0.5648, diversity_selection 0.5386, dynamic_selection 1.3506, equal_weights 1.4034, exhaustive_selection 0.5631, forward_selection 0.5636, learned_weights 1.4010, stacking 1.4197, threshold 0.2961, top_k 0.5374 | – | – |
| 2 | – | – | 0.0142 | 0.4581 | – | – | – |
| 3 | – | – | 176.7814 | 0.5813 | – | – | – |
| 4 | – | – | 155.2623 | 0.4710 | – | – | – |
| 5 | – | – | 0.0109 | 0.3419 | – | – | – |
| 6 | – | – | 107.3472 | 0.5354 | – | – | – |
| 7 | – | – | 0.0148 | 0.5231 | – | – | – |
| 8 | – | – | 21.0511 | – | backward_elimination 1.0110, best_party 0.2500, cost_aware 0.5425, diversity_selection 0.5472, dynamic_selection 1.4418, equal_weights 1.4286, exhaustive_selection 0.5846, forward_selection 0.5480, learned_weights 1.4304, stacking 1.3641, threshold 1.3543, top_k 0.5334 | – | – |
| 9 | – | – | 33.1041 | – | backward_elimination 1.1501, best_party 0.2865, cost_aware 0.3140, diversity_selection 0.5744, dynamic_selection 1.4534, equal_weights 1.5156, exhaustive_selection 0.6286, forward_selection 0.5630, learned_weights 1.5081, stacking 1.4582, threshold 0.8746, top_k 0.3158 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
