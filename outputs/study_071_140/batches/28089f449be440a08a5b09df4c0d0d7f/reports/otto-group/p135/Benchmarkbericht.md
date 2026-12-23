# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62465 | 0.72285 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64716 | 0.72447 |
| 3 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67283 | 0.75994 |
| 3 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67692 | 0.76713 |
| 3 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67602 | 0.75865 |
| 3 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73823 | 0.78830 |
| 3 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64716 | 0.72447 |
| 3 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67840 | 0.76891 |
| 4 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56346 | 0.68043 |
| 5 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 5 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62465 | 0.72285 |
| 5 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66492 | 0.76026 |
| 5 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 5 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67026 | 0.76551 |
| 5 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 5 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 5 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 5 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66474 | 0.75921 |
| 5 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.74040 | 0.79177 |
| 5 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66492 | 0.76026 |
| 5 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67353 | 0.76818 |
| 6 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 7 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61203 | 0.71534 |
| 7 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66418 | 0.75162 |
| 7 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.66960 | 0.76357 |
| 7 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65897 | 0.75461 |
| 7 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73501 | 0.78676 |
| 7 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 7 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67241 | 0.76576 |
| 8 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61203 | 0.71534 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.12317 | -0.07741 |
| 3 | backward_elimination | 2 | paired | -0.06759 | -0.02901 |
| 3 | best_party | 2 | paired | -0.09883 | -0.07345 |
| 3 | cost_aware | 2 | paired | -0.07316 | -0.03798 |
| 3 | diversity_selection | 2 | paired | -0.06759 | -0.02901 |
| 3 | dynamic_selection | 2 | paired | -0.06907 | -0.03079 |
| 3 | equal_weights | 2 | paired | -0.06759 | -0.02901 |
| 3 | exhaustive_selection | 2 | paired | -0.06759 | -0.02901 |
| 3 | forward_selection | 2 | paired | -0.06759 | -0.02901 |
| 3 | learned_weights | 2 | paired | -0.06997 | -0.03927 |
| 3 | stacking | 2 | paired | -0.00776 | -0.00962 |
| 3 | threshold | 2 | paired | -0.09883 | -0.07345 |
| 3 | top_k | 2 | paired | -0.06759 | -0.02901 |
| 4 | – | 2 | paired | -0.18253 | -0.11749 |
| 5 | backward_elimination | 9 | paired | -0.07429 | -0.03208 |
| 5 | best_party | 9 | paired | -0.12317 | -0.07741 |
| 5 | cost_aware | 9 | paired | -0.08290 | -0.04000 |
| 5 | diversity_selection | 9 | paired | -0.07429 | -0.03208 |
| 5 | dynamic_selection | 9 | paired | -0.07756 | -0.03474 |
| 5 | equal_weights | 9 | paired | -0.07429 | -0.03208 |
| 5 | exhaustive_selection | 9 | paired | -0.07429 | -0.03208 |
| 5 | forward_selection | 9 | paired | -0.07429 | -0.03208 |
| 5 | learned_weights | 9 | paired | -0.08308 | -0.04105 |
| 5 | stacking | 9 | paired | -0.00742 | -0.00848 |
| 5 | threshold | 9 | paired | -0.08290 | -0.04000 |
| 5 | top_k | 9 | paired | -0.07429 | -0.03208 |
| 7 | backward_elimination | 6 | paired | -0.07405 | -0.03329 |
| 7 | best_party | 6 | paired | -0.13443 | -0.08371 |
| 7 | cost_aware | 6 | paired | -0.08228 | -0.04743 |
| 7 | diversity_selection | 6 | paired | -0.07405 | -0.03329 |
| 7 | dynamic_selection | 6 | paired | -0.07686 | -0.03547 |
| 7 | equal_weights | 6 | paired | -0.07405 | -0.03329 |
| 7 | exhaustive_selection | 6 | paired | -0.07405 | -0.03329 |
| 7 | forward_selection | 6 | paired | -0.07405 | -0.03329 |
| 7 | learned_weights | 6 | paired | -0.08749 | -0.04444 |
| 7 | stacking | 6 | paired | -0.01145 | -0.01228 |
| 7 | threshold | 6 | paired | -0.07405 | -0.03329 |
| 7 | top_k | 6 | paired | -0.07405 | -0.03329 |
| 8 | – | 6 | paired | -0.13443 | -0.08371 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11881 | -0.07819 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08526 | -0.04891 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14671 | -0.09287 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07450 | -0.03367 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00888 | -0.01013 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08018 | -0.04159 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07945 | -0.04180 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0156 | 0.1019 | – | – | – |
| 2 | – | – | 4.3608 | 0.1259 | – | – | – |
| 3 | – | – | 5.2974 | – | backward_elimination 0.2766, best_party 0.0924, cost_aware 0.2049, diversity_selection 0.2913, dynamic_selection 0.2861, equal_weights 0.2876, exhaustive_selection 0.2728, forward_selection 0.2726, learned_weights 0.2691, stacking 0.2742, threshold 0.0892, top_k 0.2692 | – | – |
| 4 | – | – | 0.0157 | 0.1030 | – | – | – |
| 5 | – | – | 5.4168 | – | backward_elimination 0.2689, best_party 0.0897, cost_aware 0.1789, diversity_selection 0.2668, dynamic_selection 0.2832, equal_weights 0.2693, exhaustive_selection 0.2691, forward_selection 0.2921, learned_weights 0.2898, stacking 0.2751, threshold 0.1837, top_k 0.2699 | – | – |
| 6 | – | – | 4.5439 | 0.1249 | – | – | – |
| 7 | – | – | 5.5419 | – | backward_elimination 0.2677, best_party 0.0899, cost_aware 0.1770, diversity_selection 0.2676, dynamic_selection 0.2752, equal_weights 0.2690, exhaustive_selection 0.2676, forward_selection 0.2744, learned_weights 0.2686, stacking 0.2679, threshold 0.2757, top_k 0.2691 | – | – |
| 8 | – | – | 0.0173 | 0.1007 | – | – | – |
| 9 | – | – | 4.3783 | 0.1442 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
