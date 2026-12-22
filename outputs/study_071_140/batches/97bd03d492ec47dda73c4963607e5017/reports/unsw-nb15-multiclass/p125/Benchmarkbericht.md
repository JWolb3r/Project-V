# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46861 | 0.75390 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47157 | 0.76129 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51190 | 0.76753 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47733 | 0.77106 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 1 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52909 | 0.76964 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40018 | 0.74305 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 5 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40997 | 0.74656 |
| 7 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46389 | 0.75011 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48632 | 0.76072 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.46913 | 0.76734 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 8 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53278 | 0.76372 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48299 | 0.75290 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48570 | 0.76007 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47632 | 0.76792 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52331 | 0.76388 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00773 | +0.00838 |
| 1 | best_party | 5 | paired | +0.00773 | +0.00838 |
| 1 | cost_aware | 5 | paired | +0.00773 | +0.00838 |
| 1 | diversity_selection | 5 | paired | +0.00773 | +0.00838 |
| 1 | dynamic_selection | 5 | paired | -0.05275 | -0.00736 |
| 1 | equal_weights | 5 | paired | -0.04978 | +0.00003 |
| 1 | exhaustive_selection | 5 | paired | +0.00773 | +0.00838 |
| 1 | forward_selection | 5 | paired | +0.00773 | +0.00838 |
| 1 | learned_weights | 5 | paired | -0.00945 | +0.00627 |
| 1 | stacking | 5 | paired | -0.04403 | +0.00980 |
| 1 | threshold | 5 | paired | +0.00773 | +0.00838 |
| 1 | top_k | 5 | paired | +0.00773 | +0.00838 |
| 3 | – | 2 | paired | -0.12034 | -0.01785 |
| 4 | – | 7 | paired | +0.00814 | +0.00182 |
| 6 | – | 5 | paired | -0.11138 | -0.01470 |
| 8 | backward_elimination | 2 | paired | +0.01226 | +0.00282 |
| 8 | best_party | 2 | paired | +0.01226 | +0.00282 |
| 8 | cost_aware | 2 | paired | +0.01226 | +0.00282 |
| 8 | diversity_selection | 2 | paired | +0.01226 | +0.00282 |
| 8 | dynamic_selection | 2 | paired | -0.05663 | -0.01079 |
| 8 | equal_weights | 2 | paired | -0.03420 | -0.00018 |
| 8 | exhaustive_selection | 2 | paired | +0.01226 | +0.00282 |
| 8 | forward_selection | 2 | paired | +0.01226 | +0.00282 |
| 8 | learned_weights | 2 | paired | +0.01226 | +0.00282 |
| 8 | stacking | 2 | paired | -0.05139 | +0.00644 |
| 8 | threshold | 2 | paired | +0.01226 | +0.00282 |
| 8 | top_k | 2 | paired | +0.01226 | +0.00282 |
| 9 | backward_elimination | 7 | paired | +0.00814 | +0.00182 |
| 9 | best_party | 7 | paired | +0.00814 | +0.00182 |
| 9 | cost_aware | 7 | paired | +0.00814 | +0.00182 |
| 9 | diversity_selection | 7 | paired | +0.00814 | +0.00182 |
| 9 | dynamic_selection | 7 | paired | -0.03218 | -0.00916 |
| 9 | equal_weights | 7 | paired | -0.02947 | -0.00199 |
| 9 | exhaustive_selection | 7 | paired | +0.00814 | +0.00182 |
| 9 | forward_selection | 7 | paired | +0.00814 | +0.00182 |
| 9 | learned_weights | 7 | paired | +0.00814 | +0.00182 |
| 9 | stacking | 7 | paired | -0.03885 | +0.00586 |
| 9 | threshold | 7 | paired | +0.00814 | +0.00182 |
| 9 | top_k | 7 | paired | +0.00814 | +0.00182 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00365 | +0.00364 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04475 | +0.00737 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04719 | -0.00910 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07453 | -0.01024 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03782 | -0.00071 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00434 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.9980 | – | backward_elimination 1.8236, best_party 1.8349, cost_aware 1.7441, diversity_selection 1.7403, dynamic_selection 3.4575, equal_weights 3.5948, exhaustive_selection 1.7579, forward_selection 1.7826, learned_weights 3.5281, stacking 3.5185, threshold 1.7633, top_k 1.7758 | – | – |
| 2 | – | – | 19.5543 | 2.1036 | – | – | – |
| 3 | – | – | 0.0193 | 1.9791 | – | – | – |
| 4 | – | – | 0.0214 | 2.1151 | – | – | – |
| 5 | – | – | 19.4058 | 1.9927 | – | – | – |
| 6 | – | – | 0.0194 | 1.8952 | – | – | – |
| 7 | – | – | 18.3376 | 1.9395 | – | – | – |
| 8 | – | – | 19.1809 | – | backward_elimination 1.8571, best_party 1.8274, cost_aware 1.8306, diversity_selection 1.8633, dynamic_selection 3.5602, equal_weights 3.7224, exhaustive_selection 1.8790, forward_selection 1.8982, learned_weights 3.6871, stacking 3.7642, threshold 1.8835, top_k 1.8531 | – | – |
| 9 | – | – | 18.7330 | – | backward_elimination 1.7922, best_party 1.8324, cost_aware 1.8716, diversity_selection 1.8412, dynamic_selection 3.7007, equal_weights 3.6702, exhaustive_selection 1.9342, forward_selection 1.8416, learned_weights 3.7242, stacking 3.8591, threshold 1.9091, top_k 1.8497 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
