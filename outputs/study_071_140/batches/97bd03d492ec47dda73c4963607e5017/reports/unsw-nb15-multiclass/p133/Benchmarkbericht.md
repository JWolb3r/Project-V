# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23313 | 0.59541 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48451 | 0.76156 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45992 | 0.75389 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46769 | 0.76624 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51344 | 0.75770 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45882 | 0.72952 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38434 | 0.70521 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46647 | 0.76453 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51142 | 0.76062 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.05817 | 0.32696 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48038 | 0.74110 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32271 | 0.68788 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47382 | 0.76681 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51783 | 0.76083 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.28204 | -0.16665 |
| 3 | backward_elimination | 1 | paired | -0.00709 | -0.00320 |
| 3 | best_party | 1 | paired | -0.00709 | -0.00320 |
| 3 | cost_aware | 1 | paired | -0.00709 | -0.00320 |
| 3 | diversity_selection | 1 | paired | -0.00709 | -0.00320 |
| 3 | dynamic_selection | 1 | paired | -0.03601 | +0.00066 |
| 3 | equal_weights | 1 | paired | -0.06060 | -0.00701 |
| 3 | exhaustive_selection | 1 | paired | -0.00709 | -0.00320 |
| 3 | forward_selection | 1 | paired | -0.00709 | -0.00320 |
| 3 | learned_weights | 1 | paired | -0.00709 | -0.00320 |
| 3 | stacking | 1 | paired | -0.05283 | +0.00534 |
| 3 | threshold | 1 | paired | -0.00709 | -0.00320 |
| 3 | top_k | 1 | paired | -0.00709 | -0.00320 |
| 4 | backward_elimination | 8 | paired | -0.00375 | -0.00145 |
| 4 | best_party | 8 | paired | -0.00375 | -0.00145 |
| 4 | cost_aware | 8 | paired | -0.00375 | -0.00145 |
| 4 | diversity_selection | 8 | paired | -0.00375 | -0.00145 |
| 4 | dynamic_selection | 8 | paired | -0.05635 | -0.03254 |
| 4 | equal_weights | 8 | paired | -0.13083 | -0.05685 |
| 4 | exhaustive_selection | 8 | paired | -0.00375 | -0.00145 |
| 4 | forward_selection | 8 | paired | -0.00375 | -0.00145 |
| 4 | learned_weights | 8 | paired | -0.00375 | -0.00145 |
| 4 | stacking | 8 | paired | -0.04870 | +0.00247 |
| 4 | threshold | 8 | paired | -0.00375 | -0.00145 |
| 4 | top_k | 8 | paired | -0.00375 | -0.00145 |
| 6 | – | 1 | paired | -0.46235 | -0.43394 |
| 7 | backward_elimination | 5 | paired | -0.00353 | -0.00043 |
| 7 | best_party | 5 | paired | -0.00353 | -0.00043 |
| 7 | cost_aware | 5 | paired | -0.00353 | -0.00043 |
| 7 | diversity_selection | 5 | paired | -0.00353 | -0.00043 |
| 7 | dynamic_selection | 5 | paired | -0.04097 | -0.02016 |
| 7 | equal_weights | 5 | paired | -0.19865 | -0.07338 |
| 7 | exhaustive_selection | 5 | paired | -0.00353 | -0.00043 |
| 7 | forward_selection | 5 | paired | -0.00353 | -0.00043 |
| 7 | learned_weights | 5 | paired | -0.00353 | -0.00043 |
| 7 | stacking | 5 | paired | -0.04753 | +0.00555 |
| 7 | threshold | 5 | paired | -0.00353 | -0.00043 |
| 7 | top_k | 5 | paired | -0.00353 | -0.00043 |
| 9 | – | 5 | paired | -0.00353 | -0.00043 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04444 | -0.01735 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13003 | -0.04575 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24931 | -0.20034 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00479 | -0.00169 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04969 | +0.00445 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 19.6664 | 2.0517 | – | – | – |
| 2 | – | – | 0.0177 | 1.8936 | – | – | – |
| 3 | – | – | 17.6750 | – | backward_elimination 2.0107, best_party 1.8170, cost_aware 1.8288, diversity_selection 1.8075, dynamic_selection 4.8459, equal_weights 4.6428, exhaustive_selection 1.7466, forward_selection 2.3418, learned_weights 5.2469, stacking 4.9681, threshold 1.7933, top_k 1.8410 | – | – |
| 4 | – | – | 16.8887 | – | backward_elimination 1.8539, best_party 1.7857, cost_aware 1.7874, diversity_selection 1.7997, dynamic_selection 4.5971, equal_weights 4.5670, exhaustive_selection 1.8696, forward_selection 1.7826, learned_weights 4.5886, stacking 4.5789, threshold 1.8709, top_k 1.9103 | – | – |
| 5 | – | – | 19.6654 | 1.9457 | – | – | – |
| 6 | – | – | 0.0123 | 1.3045 | – | – | – |
| 7 | – | – | 15.3960 | – | backward_elimination 1.8706, best_party 1.8868, cost_aware 1.8654, diversity_selection 1.8232, dynamic_selection 4.2595, equal_weights 4.3316, exhaustive_selection 1.9063, forward_selection 1.8559, learned_weights 4.4284, stacking 4.3398, threshold 1.7671, top_k 1.8172 | – | – |
| 8 | – | – | 19.1578 | 2.0267 | – | – | – |
| 9 | – | – | 0.0238 | 1.9679 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
