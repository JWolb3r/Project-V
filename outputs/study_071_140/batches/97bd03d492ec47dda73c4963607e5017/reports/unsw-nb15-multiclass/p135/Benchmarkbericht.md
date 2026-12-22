# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51222 | 0.76509 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46981 | 0.75676 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49143 | 0.76356 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51575 | 0.75850 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48301 | 0.76892 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 2 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51558 | 0.75834 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50760 | 0.76173 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48294 | 0.75368 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48854 | 0.76093 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48337 | 0.75504 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47120 | 0.76821 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50760 | 0.76173 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48102 | 0.75393 |
| 4 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.37474 | 0.73790 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49538 | 0.75734 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49538 | 0.75734 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.45095 | 0.74769 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48995 | 0.76190 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49637 | 0.75761 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46821 | 0.77272 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 6 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50681 | 0.76067 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49538 | 0.75734 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.00914 | +0.00383 |
| 2 | backward_elimination | 8 | paired | +0.00041 | -0.00372 |
| 2 | best_party | 8 | paired | +0.00041 | -0.00372 |
| 2 | cost_aware | 8 | paired | +0.00041 | -0.00372 |
| 2 | diversity_selection | 8 | paired | +0.00041 | -0.00372 |
| 2 | dynamic_selection | 8 | paired | -0.04536 | -0.00530 |
| 2 | equal_weights | 8 | paired | -0.02374 | +0.00149 |
| 2 | exhaustive_selection | 8 | paired | +0.00041 | -0.00372 |
| 2 | forward_selection | 8 | paired | +0.00041 | -0.00372 |
| 2 | learned_weights | 8 | paired | +0.00057 | -0.00356 |
| 2 | stacking | 8 | paired | -0.03216 | +0.00686 |
| 2 | threshold | 8 | paired | +0.00041 | -0.00372 |
| 2 | top_k | 8 | paired | +0.00041 | -0.00372 |
| 3 | backward_elimination | 7 | paired | -0.04034 | -0.00733 |
| 3 | best_party | 7 | paired | -0.04034 | -0.00733 |
| 3 | cost_aware | 7 | paired | -0.04034 | -0.00733 |
| 3 | diversity_selection | 7 | paired | -0.01376 | +0.00047 |
| 3 | dynamic_selection | 7 | paired | -0.03841 | -0.00758 |
| 3 | equal_weights | 7 | paired | -0.03282 | -0.00033 |
| 3 | exhaustive_selection | 7 | paired | -0.04034 | -0.00733 |
| 3 | forward_selection | 7 | paired | -0.04034 | -0.00733 |
| 3 | learned_weights | 7 | paired | -0.03799 | -0.00622 |
| 3 | stacking | 7 | paired | -0.05015 | +0.00695 |
| 3 | threshold | 7 | paired | -0.01376 | +0.00047 |
| 3 | top_k | 7 | paired | -0.04034 | -0.00733 |
| 5 | – | 8 | paired | -0.14043 | -0.02416 |
| 6 | backward_elimination | 4 | paired | -0.01371 | -0.00023 |
| 6 | best_party | 4 | paired | -0.02514 | -0.00356 |
| 6 | cost_aware | 4 | paired | -0.02514 | -0.00356 |
| 6 | diversity_selection | 4 | paired | -0.01371 | -0.00023 |
| 6 | dynamic_selection | 4 | paired | -0.06957 | -0.01321 |
| 6 | equal_weights | 4 | paired | -0.03057 | +0.00100 |
| 6 | exhaustive_selection | 4 | paired | -0.01371 | -0.00023 |
| 6 | forward_selection | 4 | paired | -0.01371 | -0.00023 |
| 6 | learned_weights | 4 | paired | -0.02415 | -0.00329 |
| 6 | stacking | 4 | paired | -0.05231 | +0.01182 |
| 6 | threshold | 4 | paired | -0.01371 | -0.00023 |
| 6 | top_k | 4 | paired | -0.01371 | -0.00023 |
| 9 | – | 4 | paired | -0.02514 | -0.00356 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04488 | +0.00854 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00902 | -0.00116 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01788 | -0.00376 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00902 | -0.00116 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05824 | -0.00796 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02169 | -0.00487 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01788 | -0.00376 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02052 | -0.00436 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01788 | -0.00376 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02904 | +0.00072 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05111 | -0.00870 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01788 | -0.00376 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02169 | -0.00487 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0237 | 2.0516 | – | – | – |
| 2 | – | – | 19.5514 | – | backward_elimination 1.9756, best_party 1.9057, cost_aware 1.9054, diversity_selection 1.9313, dynamic_selection 5.6522, equal_weights 5.6617, exhaustive_selection 1.9674, forward_selection 1.9162, learned_weights 5.6627, stacking 5.7885, threshold 1.8460, top_k 1.9204 | – | – |
| 3 | – | – | 21.4453 | – | backward_elimination 1.9120, best_party 1.8961, cost_aware 1.8543, diversity_selection 3.7373, dynamic_selection 5.4718, equal_weights 5.2722, exhaustive_selection 2.0318, forward_selection 1.8618, learned_weights 5.4767, stacking 5.5035, threshold 3.5982, top_k 1.8197 | – | – |
| 4 | – | – | 18.9277 | 1.9820 | – | – | – |
| 5 | – | – | 0.0181 | 1.8382 | – | – | – |
| 6 | – | – | 20.4930 | – | backward_elimination 3.5283, best_party 1.7804, cost_aware 1.7933, diversity_selection 3.5876, dynamic_selection 5.3531, equal_weights 5.2297, exhaustive_selection 3.5328, forward_selection 3.4941, learned_weights 5.2692, stacking 5.2646, threshold 3.5407, top_k 3.4928 | – | – |
| 7 | – | – | 21.0967 | 2.0301 | – | – | – |
| 8 | – | – | 18.7074 | 1.9644 | – | – | – |
| 9 | – | – | 0.0215 | 2.0053 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
