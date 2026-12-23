# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 2 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 2 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64716 | 0.72447 |
| 2 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67283 | 0.75994 |
| 2 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 2 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67692 | 0.76713 |
| 2 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 2 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 2 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 2 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67602 | 0.75865 |
| 2 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73823 | 0.78830 |
| 2 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.64716 | 0.72447 |
| 2 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67840 | 0.76891 |
| 3 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61203 | 0.71534 |
| 3 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66418 | 0.75162 |
| 3 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66960 | 0.76357 |
| 3 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65897 | 0.75461 |
| 3 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73501 | 0.78676 |
| 3 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 3 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67241 | 0.76576 |
| 4 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62465 | 0.72285 |
| 5 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61203 | 0.71534 |
| 6 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56346 | 0.68043 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 8 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62465 | 0.72285 |
| 8 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66492 | 0.76026 |
| 8 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 8 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67026 | 0.76551 |
| 8 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 8 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 8 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 8 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66474 | 0.75921 |
| 8 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74040 | 0.79177 |
| 8 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66492 | 0.76026 |
| 8 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.67353 | 0.76818 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.06759 | -0.02901 |
| 2 | best_party | 1 | paired | -0.09883 | -0.07345 |
| 2 | cost_aware | 1 | paired | -0.07316 | -0.03798 |
| 2 | diversity_selection | 1 | paired | -0.06759 | -0.02901 |
| 2 | dynamic_selection | 1 | paired | -0.06907 | -0.03079 |
| 2 | equal_weights | 1 | paired | -0.06759 | -0.02901 |
| 2 | exhaustive_selection | 1 | paired | -0.06759 | -0.02901 |
| 2 | forward_selection | 1 | paired | -0.06759 | -0.02901 |
| 2 | learned_weights | 1 | paired | -0.06997 | -0.03927 |
| 2 | stacking | 1 | paired | -0.00776 | -0.00962 |
| 2 | threshold | 1 | paired | -0.09883 | -0.07345 |
| 2 | top_k | 1 | paired | -0.06759 | -0.02901 |
| 3 | backward_elimination | 7 | paired | -0.07405 | -0.03329 |
| 3 | best_party | 7 | paired | -0.13443 | -0.08371 |
| 3 | cost_aware | 7 | paired | -0.08228 | -0.04743 |
| 3 | diversity_selection | 7 | paired | -0.07405 | -0.03329 |
| 3 | dynamic_selection | 7 | paired | -0.07686 | -0.03547 |
| 3 | equal_weights | 7 | paired | -0.07405 | -0.03329 |
| 3 | exhaustive_selection | 7 | paired | -0.07405 | -0.03329 |
| 3 | forward_selection | 7 | paired | -0.07405 | -0.03329 |
| 3 | learned_weights | 7 | paired | -0.08749 | -0.04444 |
| 3 | stacking | 7 | paired | -0.01145 | -0.01228 |
| 3 | threshold | 7 | paired | -0.07405 | -0.03329 |
| 3 | top_k | 7 | paired | -0.07405 | -0.03329 |
| 4 | – | 9 | paired | -0.12317 | -0.07741 |
| 5 | – | 7 | paired | -0.13443 | -0.08371 |
| 6 | – | 1 | paired | -0.18253 | -0.11749 |
| 8 | backward_elimination | 9 | paired | -0.07429 | -0.03208 |
| 8 | best_party | 9 | paired | -0.12317 | -0.07741 |
| 8 | cost_aware | 9 | paired | -0.08290 | -0.04000 |
| 8 | diversity_selection | 9 | paired | -0.07429 | -0.03208 |
| 8 | dynamic_selection | 9 | paired | -0.07756 | -0.03474 |
| 8 | equal_weights | 9 | paired | -0.07429 | -0.03208 |
| 8 | exhaustive_selection | 9 | paired | -0.07429 | -0.03208 |
| 8 | forward_selection | 9 | paired | -0.07429 | -0.03208 |
| 8 | learned_weights | 9 | paired | -0.08308 | -0.04105 |
| 8 | stacking | 9 | paired | -0.00742 | -0.00848 |
| 8 | threshold | 9 | paired | -0.08290 | -0.04000 |
| 8 | top_k | 9 | paired | -0.07429 | -0.03208 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07945 | -0.04180 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08526 | -0.04891 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08018 | -0.04159 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07198 | -0.03146 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00888 | -0.01013 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14671 | -0.09287 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07450 | -0.03367 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11881 | -0.07819 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.3701 | 0.1269 | – | – | – |
| 2 | – | – | 5.3258 | – | backward_elimination 0.2730, best_party 0.0926, cost_aware 0.1882, diversity_selection 0.2944, dynamic_selection 0.2874, equal_weights 0.2742, exhaustive_selection 0.2749, forward_selection 0.2740, learned_weights 0.2731, stacking 0.2706, threshold 0.0917, top_k 0.2687 | – | – |
| 3 | – | – | 5.5784 | – | backward_elimination 0.2693, best_party 0.0905, cost_aware 0.1777, diversity_selection 0.2686, dynamic_selection 0.2734, equal_weights 0.2723, exhaustive_selection 0.2700, forward_selection 0.2682, learned_weights 0.2742, stacking 0.2907, threshold 0.2755, top_k 0.2739 | – | – |
| 4 | – | – | 0.0159 | 0.1011 | – | – | – |
| 5 | – | – | 0.0176 | 0.1006 | – | – | – |
| 6 | – | – | 0.0155 | 0.1031 | – | – | – |
| 7 | – | – | 4.5533 | 0.1249 | – | – | – |
| 8 | – | – | 5.4393 | – | backward_elimination 0.2709, best_party 0.0914, cost_aware 0.1789, diversity_selection 0.2724, dynamic_selection 0.2747, equal_weights 0.2683, exhaustive_selection 0.2689, forward_selection 0.2711, learned_weights 0.2679, stacking 0.2754, threshold 0.1827, top_k 0.2689 | – | – |
| 9 | – | – | 4.3942 | 0.1429 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
