# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.48936 | 0.88422 |
| 1 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55075 | 0.88842 |
| 1 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60038 | 0.89185 |
| 1 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63345 | 0.89262 |
| 1 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 1 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62840 | 0.89163 |
| 2 | bank-marketing | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50198 | 0.88544 |
| 2 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54484 | 0.88809 |
| 2 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62870 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64116 | 0.89395 |
| 2 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 2 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 3 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50723 | 0.88311 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52191 | 0.88743 |
| 6 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57016 | 0.89119 |
| 6 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 6 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55596 | 0.88886 |
| 6 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62314 | 0.88897 |
| 6 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57016 | 0.89119 |
| 6 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |
| 7 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64682 | 0.89484 |
| 8 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 9 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.62044 | 0.89307 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00052 | +0.00077 |
| 1 | best_party | 5 | paired | +0.00052 | +0.00077 |
| 1 | cost_aware | 5 | paired | +0.00052 | +0.00077 |
| 1 | diversity_selection | 5 | paired | +0.00052 | +0.00077 |
| 1 | dynamic_selection | 5 | paired | -0.13852 | -0.00663 |
| 1 | equal_weights | 5 | paired | -0.07713 | -0.00243 |
| 1 | exhaustive_selection | 5 | paired | +0.00052 | +0.00077 |
| 1 | forward_selection | 5 | paired | +0.00052 | +0.00077 |
| 1 | learned_weights | 5 | paired | -0.02750 | +0.00100 |
| 1 | stacking | 5 | paired | +0.00557 | +0.00177 |
| 1 | threshold | 5 | paired | +0.00052 | +0.00077 |
| 1 | top_k | 5 | paired | +0.00052 | +0.00077 |
| 2 | backward_elimination | 4 | paired | +0.00166 | +0.00122 |
| 2 | best_party | 4 | paired | +0.00166 | +0.00122 |
| 2 | cost_aware | 4 | paired | +0.00166 | +0.00122 |
| 2 | diversity_selection | 4 | paired | +0.00166 | +0.00122 |
| 2 | dynamic_selection | 4 | paired | -0.14318 | -0.00818 |
| 2 | equal_weights | 4 | paired | -0.10032 | -0.00553 |
| 2 | exhaustive_selection | 4 | paired | +0.00166 | +0.00122 |
| 2 | forward_selection | 4 | paired | +0.00166 | +0.00122 |
| 2 | learned_weights | 4 | paired | -0.01646 | +0.00122 |
| 2 | stacking | 4 | paired | -0.00400 | +0.00033 |
| 2 | threshold | 4 | paired | +0.00166 | +0.00122 |
| 2 | top_k | 4 | paired | +0.00166 | +0.00122 |
| 3 | – | 5 | paired | -0.12065 | -0.00774 |
| 6 | backward_elimination | 8 | paired | -0.02400 | -0.00133 |
| 6 | best_party | 8 | paired | -0.02400 | -0.00133 |
| 6 | cost_aware | 8 | paired | -0.02400 | -0.00133 |
| 6 | diversity_selection | 8 | paired | -0.02400 | -0.00133 |
| 6 | dynamic_selection | 8 | paired | -0.12254 | -0.00697 |
| 6 | equal_weights | 8 | paired | -0.07428 | -0.00321 |
| 6 | exhaustive_selection | 8 | paired | -0.02400 | -0.00133 |
| 6 | forward_selection | 8 | paired | -0.02400 | -0.00133 |
| 6 | learned_weights | 8 | paired | -0.08849 | -0.00553 |
| 6 | stacking | 8 | paired | -0.02130 | -0.00542 |
| 6 | threshold | 8 | paired | -0.07428 | -0.00321 |
| 6 | top_k | 8 | paired | -0.02400 | -0.00133 |
| 7 | – | 4 | paired | +0.00166 | +0.00122 |
| 9 | – | 8 | paired | -0.02400 | -0.00133 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08391 | -0.00372 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00658 | -0.00111 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04767 | -0.00262 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13475 | -0.00726 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04415 | -0.00111 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02404 | -0.00041 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00728 | +0.00022 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2499 | – | backward_elimination 0.0205, best_party 0.0179, cost_aware 0.0178, diversity_selection 0.0182, dynamic_selection 0.0363, equal_weights 0.0358, exhaustive_selection 0.0201, forward_selection 0.0186, learned_weights 0.0353, stacking 0.0356, threshold 0.0180, top_k 0.0178 | – | – |
| 2 | – | – | 0.2669 | – | backward_elimination 0.0177, best_party 0.0173, cost_aware 0.0176, diversity_selection 0.0174, dynamic_selection 0.0359, equal_weights 0.0356, exhaustive_selection 0.0180, forward_selection 0.0189, learned_weights 0.0354, stacking 0.0353, threshold 0.0179, top_k 0.0185 | – | – |
| 3 | – | – | 0.0047 | 0.0258 | – | – | – |
| 4 | – | – | 0.2768 | 0.0301 | – | – | – |
| 5 | – | – | 0.3041 | 0.0323 | – | – | – |
| 6 | – | – | 0.2607 | – | backward_elimination 0.0182, best_party 0.0179, cost_aware 0.0185, diversity_selection 0.0179, dynamic_selection 0.0360, equal_weights 0.0359, exhaustive_selection 0.0176, forward_selection 0.0185, learned_weights 0.0358, stacking 0.0359, threshold 0.0353, top_k 0.0177 | – | – |
| 7 | – | – | 0.0043 | 0.0228 | – | – | – |
| 8 | – | – | 0.2936 | 0.0302 | – | – | – |
| 9 | – | – | 0.0042 | 0.0230 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
