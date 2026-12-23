# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 2 | forest-cover-type | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41368 | 0.70249 |
| 2 | forest-cover-type | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 2 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 2 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43597 | 0.72005 |
| 2 | forest-cover-type | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31860 | 0.68374 |
| 2 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 2 | forest-cover-type | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 2 | forest-cover-type | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41314 | 0.70253 |
| 2 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.64765 | 0.74938 |
| 2 | forest-cover-type | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41368 | 0.70249 |
| 2 | forest-cover-type | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43625 | 0.70464 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56779 | 0.74787 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39391 | 0.69986 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69373 | 0.76847 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63642 | 0.75150 |
| 5 | forest-cover-type | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26425 | 0.54542 |
| 6 | forest-cover-type | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27879 | 0.56233 |
| 7 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53099 | 0.72582 |
| 7 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48665 | 0.73330 |
| 7 | forest-cover-type | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36039 | 0.68703 |
| 7 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66992 | 0.76081 |
| 7 | forest-cover-type | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 7 | forest-cover-type | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53879 | 0.71150 |
| 8 | forest-cover-type | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37702 | 0.60209 |
| 9 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.31632 | -0.10378 |
| 2 | best_party | 3 | paired | -0.33889 | -0.10594 |
| 2 | cost_aware | 3 | paired | -0.31632 | -0.10378 |
| 2 | diversity_selection | 3 | paired | -0.31632 | -0.10378 |
| 2 | dynamic_selection | 3 | paired | -0.31660 | -0.08837 |
| 2 | equal_weights | 3 | paired | -0.43397 | -0.12468 |
| 2 | exhaustive_selection | 3 | paired | -0.31632 | -0.10378 |
| 2 | forward_selection | 3 | paired | -0.31632 | -0.10378 |
| 2 | learned_weights | 3 | paired | -0.33943 | -0.10589 |
| 2 | stacking | 3 | paired | -0.10492 | -0.05904 |
| 2 | threshold | 3 | paired | -0.33889 | -0.10594 |
| 2 | top_k | 3 | paired | -0.31632 | -0.10378 |
| 4 | backward_elimination | 1 | paired | -0.11144 | -0.06123 |
| 4 | best_party | 1 | paired | -0.11144 | -0.06123 |
| 4 | cost_aware | 1 | paired | -0.11144 | -0.06123 |
| 4 | diversity_selection | 1 | paired | -0.11144 | -0.06123 |
| 4 | dynamic_selection | 1 | paired | -0.18007 | -0.06486 |
| 4 | equal_weights | 1 | paired | -0.35395 | -0.11287 |
| 4 | exhaustive_selection | 1 | paired | -0.11144 | -0.06123 |
| 4 | forward_selection | 1 | paired | -0.11144 | -0.06123 |
| 4 | learned_weights | 1 | paired | -0.11144 | -0.06123 |
| 4 | stacking | 1 | paired | -0.05412 | -0.04427 |
| 4 | threshold | 1 | paired | -0.11144 | -0.06123 |
| 4 | top_k | 1 | paired | -0.11144 | -0.06123 |
| 5 | – | 1 | paired | -0.48361 | -0.26731 |
| 6 | – | 3 | paired | -0.47378 | -0.24610 |
| 7 | backward_elimination | 9 | paired | -0.21205 | -0.09958 |
| 7 | best_party | 9 | paired | -0.21205 | -0.09958 |
| 7 | cost_aware | 9 | paired | -0.21205 | -0.09958 |
| 7 | diversity_selection | 9 | paired | -0.21985 | -0.08526 |
| 7 | dynamic_selection | 9 | paired | -0.26419 | -0.07778 |
| 7 | equal_weights | 9 | paired | -0.39045 | -0.12405 |
| 7 | exhaustive_selection | 9 | paired | -0.21205 | -0.09958 |
| 7 | forward_selection | 9 | paired | -0.21205 | -0.09958 |
| 7 | learned_weights | 9 | paired | -0.21205 | -0.09958 |
| 7 | stacking | 9 | paired | -0.08092 | -0.05027 |
| 7 | threshold | 9 | paired | -0.21205 | -0.09958 |
| 7 | top_k | 9 | paired | -0.21205 | -0.09958 |
| 8 | – | 9 | paired | -0.37382 | -0.20899 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22097 | -0.08890 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.39279 | -0.12053 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.25362 | -0.07700 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21587 | -0.08343 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22079 | -0.08892 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07999 | -0.05119 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21327 | -0.08820 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22079 | -0.08892 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.44374 | -0.24080 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 46.3237 | 2.6279 | – | – | – |
| 2 | – | – | 120.3212 | – | backward_elimination 2.9711, best_party 1.7125, cost_aware 2.9149, diversity_selection 2.6057, dynamic_selection 7.0690, equal_weights 7.6199, exhaustive_selection 3.2416, forward_selection 3.0770, learned_weights 7.0474, stacking 6.7224, threshold 1.5016, top_k 2.5492 | 18690048 | – |
| 3 | – | – | 42.3105 | 2.3336 | – | – | – |
| 4 | – | – | 127.8962 | – | backward_elimination 1.3872, best_party 1.6353, cost_aware 1.3297, diversity_selection 1.6524, dynamic_selection 6.5177, equal_weights 6.6914, exhaustive_selection 1.5096, forward_selection 1.3721, learned_weights 7.7959, stacking 6.9320, threshold 1.3500, top_k 1.4782 | 18612224 | – |
| 5 | – | – | 0.2203 | 1.7194 | – | 15736832 | – |
| 6 | – | – | 0.1574 | 1.3970 | – | 15347712 | – |
| 7 | – | – | 134.4199 | – | backward_elimination 1.6024, best_party 1.4658, cost_aware 1.2538, diversity_selection 2.5612, dynamic_selection 6.5434, equal_weights 7.2750, exhaustive_selection 1.1738, forward_selection 1.2557, learned_weights 6.9258, stacking 7.1635, threshold 1.4974, top_k 1.7817 | 19296256 | – |
| 8 | – | – | 0.1957 | 1.7715 | – | 12984320 | – |
| 9 | – | – | 47.8053 | 2.5273 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
