# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54190 | 0.88886 |
| 1 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56525 | 0.89019 |
| 1 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 1 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56503 | 0.88997 |
| 1 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62127 | 0.89174 |
| 1 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56525 | 0.89019 |
| 1 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59716 | 0.89052 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58297 | 0.88588 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54853 | 0.88356 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.53133 | 0.88378 |
| 7 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50672 | 0.88643 |
| 7 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54454 | 0.88942 |
| 7 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 7 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55985 | 0.88942 |
| 7 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62345 | 0.89152 |
| 7 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54454 | 0.88942 |
| 7 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59698 | 0.88698 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54126 | 0.88809 |
| 9 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56819 | 0.89052 |
| 9 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58756 | 0.89174 |
| 9 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62218 | 0.89207 |
| 9 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.59161 | 0.89218 |
| 9 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.60749 | 0.89185 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.03072 | -0.00033 |
| 1 | best_party | 5 | paired | -0.03072 | -0.00033 |
| 1 | cost_aware | 5 | paired | -0.03072 | -0.00033 |
| 1 | diversity_selection | 5 | paired | -0.03072 | -0.00033 |
| 1 | dynamic_selection | 5 | paired | -0.08598 | -0.00199 |
| 1 | equal_weights | 5 | paired | -0.06263 | -0.00066 |
| 1 | exhaustive_selection | 5 | paired | -0.03072 | -0.00033 |
| 1 | forward_selection | 5 | paired | -0.03072 | -0.00033 |
| 1 | learned_weights | 5 | paired | -0.06285 | -0.00088 |
| 1 | stacking | 5 | paired | -0.00661 | +0.00088 |
| 1 | threshold | 5 | paired | -0.06263 | -0.00066 |
| 1 | top_k | 5 | paired | -0.03072 | -0.00033 |
| 2 | – | 5 | paired | -0.04491 | -0.00498 |
| 3 | – | 8 | paired | -0.09592 | -0.01084 |
| 6 | – | 4 | paired | -0.11384 | -0.00984 |
| 7 | backward_elimination | 8 | paired | -0.04747 | -0.00741 |
| 7 | best_party | 8 | paired | -0.04747 | -0.00741 |
| 7 | cost_aware | 8 | paired | -0.04747 | -0.00741 |
| 7 | diversity_selection | 8 | paired | -0.04747 | -0.00741 |
| 7 | dynamic_selection | 8 | paired | -0.13772 | -0.00796 |
| 7 | equal_weights | 8 | paired | -0.09991 | -0.00498 |
| 7 | exhaustive_selection | 8 | paired | -0.04747 | -0.00741 |
| 7 | forward_selection | 8 | paired | -0.04747 | -0.00741 |
| 7 | learned_weights | 8 | paired | -0.08460 | -0.00498 |
| 7 | stacking | 8 | paired | -0.02100 | -0.00288 |
| 7 | threshold | 8 | paired | -0.09991 | -0.00498 |
| 7 | top_k | 8 | paired | -0.04747 | -0.00741 |
| 9 | backward_elimination | 4 | paired | -0.03767 | -0.00177 |
| 9 | best_party | 4 | paired | -0.03767 | -0.00177 |
| 9 | cost_aware | 4 | paired | -0.03767 | -0.00177 |
| 9 | diversity_selection | 4 | paired | -0.03767 | -0.00177 |
| 9 | dynamic_selection | 4 | paired | -0.10390 | -0.00553 |
| 9 | equal_weights | 4 | paired | -0.07697 | -0.00310 |
| 9 | exhaustive_selection | 4 | paired | -0.03767 | -0.00177 |
| 9 | forward_selection | 4 | paired | -0.03767 | -0.00177 |
| 9 | learned_weights | 4 | paired | -0.05760 | -0.00188 |
| 9 | stacking | 4 | paired | -0.02298 | -0.00155 |
| 9 | threshold | 4 | paired | -0.05355 | -0.00144 |
| 9 | top_k | 4 | paired | -0.03767 | -0.00177 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08489 | -0.00855 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10920 | -0.00516 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07984 | -0.00291 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03862 | -0.00317 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06835 | -0.00258 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07203 | -0.00236 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01686 | -0.00118 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3178 | – | backward_elimination 0.0200, best_party 0.0187, cost_aware 0.0186, diversity_selection 0.0184, dynamic_selection 0.0615, equal_weights 0.0644, exhaustive_selection 0.0184, forward_selection 0.0186, learned_weights 0.0592, stacking 0.0586, threshold 0.0585, top_k 0.0186 | – | – |
| 2 | – | – | 0.0044 | 0.0265 | – | – | – |
| 3 | – | – | 0.0043 | 0.0262 | – | – | – |
| 4 | – | – | 0.2890 | 0.0312 | – | – | – |
| 5 | – | – | 0.2995 | 0.0297 | – | – | – |
| 6 | – | – | 0.0047 | 0.0249 | – | – | – |
| 7 | – | – | 0.3138 | – | backward_elimination 0.0217, best_party 0.0214, cost_aware 0.0211, diversity_selection 0.0215, dynamic_selection 0.0606, equal_weights 0.0611, exhaustive_selection 0.0217, forward_selection 0.0212, learned_weights 0.0610, stacking 0.0598, threshold 0.0601, top_k 0.0212 | – | – |
| 8 | – | – | 0.2776 | 0.0285 | – | – | – |
| 9 | – | – | 0.3276 | – | backward_elimination 0.0213, best_party 0.0224, cost_aware 0.0218, diversity_selection 0.0226, dynamic_selection 0.0615, equal_weights 0.0583, exhaustive_selection 0.0212, forward_selection 0.0212, learned_weights 0.0584, stacking 0.0578, threshold 0.0607, top_k 0.0218 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
