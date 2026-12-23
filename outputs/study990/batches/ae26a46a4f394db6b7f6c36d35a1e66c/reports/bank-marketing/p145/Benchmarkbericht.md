# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48118 | 0.88378 |
| 2 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50120 | 0.88555 |
| 2 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52292 | 0.88776 |
| 2 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61444 | 0.89152 |
| 2 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57901 | 0.89174 |
| 2 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61094 | 0.89163 |
| 3 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53828 | 0.88444 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47184 | 0.88334 |
| 5 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49147 | 0.88499 |
| 5 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 5 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54053 | 0.88986 |
| 5 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61953 | 0.89395 |
| 5 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56039 | 0.89141 |
| 5 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60110 | 0.89152 |
| 6 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 6 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47853 | 0.88400 |
| 6 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 6 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57517 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61079 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57643 | 0.89108 |
| 6 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59358 | 0.89085 |
| 7 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 8 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58484 | 0.88709 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.04335 | -0.00288 |
| 2 | backward_elimination | 4 | paired | -0.03423 | -0.00199 |
| 2 | best_party | 4 | paired | -0.03423 | -0.00199 |
| 2 | cost_aware | 4 | paired | -0.03423 | -0.00199 |
| 2 | diversity_selection | 4 | paired | -0.03423 | -0.00199 |
| 2 | dynamic_selection | 4 | paired | -0.16399 | -0.00984 |
| 2 | equal_weights | 4 | paired | -0.14396 | -0.00807 |
| 2 | exhaustive_selection | 4 | paired | -0.03423 | -0.00199 |
| 2 | forward_selection | 4 | paired | -0.03423 | -0.00199 |
| 2 | learned_weights | 4 | paired | -0.12224 | -0.00586 |
| 2 | stacking | 4 | paired | -0.03073 | -0.00210 |
| 2 | threshold | 4 | paired | -0.06615 | -0.00188 |
| 2 | top_k | 4 | paired | -0.03423 | -0.00199 |
| 3 | – | 4 | paired | -0.10688 | -0.00918 |
| 5 | backward_elimination | 9 | paired | -0.04335 | -0.00288 |
| 5 | best_party | 9 | paired | -0.04335 | -0.00288 |
| 5 | cost_aware | 9 | paired | -0.04335 | -0.00288 |
| 5 | diversity_selection | 9 | paired | -0.04335 | -0.00288 |
| 5 | dynamic_selection | 9 | paired | -0.17260 | -0.01106 |
| 5 | equal_weights | 9 | paired | -0.15298 | -0.00940 |
| 5 | exhaustive_selection | 9 | paired | -0.04335 | -0.00288 |
| 5 | forward_selection | 9 | paired | -0.04335 | -0.00288 |
| 5 | learned_weights | 9 | paired | -0.10392 | -0.00453 |
| 5 | stacking | 9 | paired | -0.02492 | -0.00044 |
| 5 | threshold | 9 | paired | -0.08405 | -0.00299 |
| 5 | top_k | 9 | paired | -0.04335 | -0.00288 |
| 6 | backward_elimination | 7 | paired | -0.03430 | +0.00000 |
| 6 | best_party | 7 | paired | -0.03430 | +0.00000 |
| 6 | cost_aware | 7 | paired | -0.03430 | +0.00000 |
| 6 | diversity_selection | 7 | paired | -0.03430 | +0.00000 |
| 6 | dynamic_selection | 7 | paired | -0.15798 | -0.00774 |
| 6 | equal_weights | 7 | paired | -0.14935 | -0.00686 |
| 6 | exhaustive_selection | 7 | paired | -0.03430 | +0.00000 |
| 6 | forward_selection | 7 | paired | -0.03430 | +0.00000 |
| 6 | learned_weights | 7 | paired | -0.05271 | +0.00022 |
| 6 | stacking | 7 | paired | -0.01709 | +0.00022 |
| 6 | threshold | 7 | paired | -0.05145 | +0.00022 |
| 6 | top_k | 7 | paired | -0.03430 | +0.00000 |
| 8 | – | 7 | paired | -0.04304 | -0.00376 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06442 | -0.00527 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02425 | -0.00077 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16485 | -0.00955 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06722 | -0.00155 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14876 | -0.00811 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03729 | -0.00162 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09295 | -0.00339 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0171 | 0.0399 | – | 36864 | – |
| 2 | – | – | 0.7792 | – | backward_elimination 0.0380, best_party 0.0381, cost_aware 0.0618, diversity_selection 0.0555, dynamic_selection 0.3188, equal_weights 0.2051, exhaustive_selection 0.0504, forward_selection 0.0468, learned_weights 0.2097, stacking 0.1837, threshold 0.0951, top_k 0.0663 | 5554176 | – |
| 3 | – | – | 0.0155 | 0.0437 | – | 745472 | – |
| 4 | – | – | 0.4331 | 0.0514 | – | – | – |
| 5 | – | – | 0.8130 | – | backward_elimination 0.0493, best_party 0.0943, cost_aware 0.0497, diversity_selection 0.0437, dynamic_selection 0.2543, equal_weights 0.2397, exhaustive_selection 0.0550, forward_selection 0.0501, learned_weights 0.2382, stacking 0.1978, threshold 0.1499, top_k 0.0963 | 5742592 | – |
| 6 | – | – | 0.9845 | – | backward_elimination 0.0716, best_party 0.0599, cost_aware 0.0491, diversity_selection 0.0559, dynamic_selection 0.2659, equal_weights 0.3175, exhaustive_selection 0.0575, forward_selection 0.0597, learned_weights 0.2531, stacking 0.2818, threshold 0.0857, top_k 0.0580 | 6184960 | – |
| 7 | – | – | 1.2918 | 0.0541 | – | – | – |
| 8 | – | – | 0.0178 | 0.0470 | – | 49152 | – |
| 9 | – | – | 0.4307 | 0.0576 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
