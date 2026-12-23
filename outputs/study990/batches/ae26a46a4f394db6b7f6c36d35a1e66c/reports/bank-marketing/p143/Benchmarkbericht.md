# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 2 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55165 | 0.88112 |
| 3 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55214 | 0.88997 |
| 3 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60683 | 0.88776 |
| 3 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 3 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60657 | 0.89063 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49924 | 0.88345 |
| 7 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 8 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50947 | 0.88687 |
| 8 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60896 | 0.89174 |
| 8 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 8 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59643 | 0.89185 |
| 9 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 9 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |
| 9 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54818 | 0.89030 |
| 9 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61928 | 0.88975 |
| 9 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55525 | 0.89108 |
| 9 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60639 | 0.89273 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02131 | -0.00022 |
| 2 | – | 7 | paired | -0.09279 | -0.01327 |
| 3 | backward_elimination | 5 | paired | -0.02131 | -0.00022 |
| 3 | best_party | 5 | paired | -0.02131 | -0.00022 |
| 3 | cost_aware | 5 | paired | -0.02131 | -0.00022 |
| 3 | diversity_selection | 5 | paired | -0.02131 | -0.00022 |
| 3 | dynamic_selection | 5 | paired | -0.15895 | -0.00785 |
| 3 | equal_weights | 5 | paired | -0.15895 | -0.00785 |
| 3 | exhaustive_selection | 5 | paired | -0.02131 | -0.00022 |
| 3 | forward_selection | 5 | paired | -0.02131 | -0.00022 |
| 3 | learned_weights | 5 | paired | -0.07574 | -0.00088 |
| 3 | stacking | 5 | paired | -0.02105 | -0.00310 |
| 3 | threshold | 5 | paired | -0.02131 | -0.00022 |
| 3 | top_k | 5 | paired | -0.02131 | -0.00022 |
| 6 | – | 4 | paired | -0.14592 | -0.01017 |
| 8 | backward_elimination | 4 | paired | -0.04873 | -0.00177 |
| 8 | best_party | 4 | paired | -0.04873 | -0.00177 |
| 8 | cost_aware | 4 | paired | -0.04873 | -0.00177 |
| 8 | diversity_selection | 4 | paired | -0.04873 | -0.00177 |
| 8 | dynamic_selection | 4 | paired | -0.17623 | -0.01062 |
| 8 | equal_weights | 4 | paired | -0.17623 | -0.01062 |
| 8 | exhaustive_selection | 4 | paired | -0.04873 | -0.00177 |
| 8 | forward_selection | 4 | paired | -0.04873 | -0.00177 |
| 8 | learned_weights | 4 | paired | -0.13569 | -0.00675 |
| 8 | stacking | 4 | paired | -0.03620 | -0.00188 |
| 8 | threshold | 4 | paired | -0.04873 | -0.00177 |
| 8 | top_k | 4 | paired | -0.04873 | -0.00177 |
| 9 | backward_elimination | 7 | paired | -0.03805 | -0.00166 |
| 9 | best_party | 7 | paired | -0.03805 | -0.00166 |
| 9 | cost_aware | 7 | paired | -0.03805 | -0.00166 |
| 9 | diversity_selection | 7 | paired | -0.03805 | -0.00166 |
| 9 | dynamic_selection | 7 | paired | -0.17551 | -0.01139 |
| 9 | equal_weights | 7 | paired | -0.17454 | -0.01128 |
| 9 | exhaustive_selection | 7 | paired | -0.03805 | -0.00166 |
| 9 | forward_selection | 7 | paired | -0.03805 | -0.00166 |
| 9 | learned_weights | 7 | paired | -0.09626 | -0.00409 |
| 9 | stacking | 7 | paired | -0.02517 | -0.00464 |
| 9 | threshold | 7 | paired | -0.08920 | -0.00332 |
| 9 | top_k | 7 | paired | -0.03805 | -0.00166 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17023 | -0.00995 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02748 | -0.00321 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05308 | -0.00177 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16991 | -0.00992 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08668 | -0.00789 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03603 | -0.00122 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10257 | -0.00391 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0166 | 0.0371 | – | 331776 | – |
| 2 | – | – | 0.0154 | 0.0351 | – | 114688 | – |
| 3 | – | – | 0.7805 | – | backward_elimination 0.0284, best_party 0.0281, cost_aware 0.0391, diversity_selection 0.0434, dynamic_selection 0.1887, equal_weights 0.2107, exhaustive_selection 0.0378, forward_selection 0.0354, learned_weights 0.1731, stacking 0.1961, threshold 0.0370, top_k 0.0370 | 6602752 | – |
| 4 | – | – | 0.4198 | 0.0503 | – | – | – |
| 5 | – | – | 1.2175 | 0.0555 | – | – | – |
| 6 | – | – | 0.0169 | 0.0386 | – | 40960 | – |
| 7 | – | – | 0.4061 | 0.0751 | – | – | – |
| 8 | – | – | 0.7473 | – | backward_elimination 0.0499, best_party 0.0437, cost_aware 0.0448, diversity_selection 0.0531, dynamic_selection 0.2238, equal_weights 0.2046, exhaustive_selection 0.0470, forward_selection 0.0468, learned_weights 0.2079, stacking 0.1490, threshold 0.0383, top_k 0.0567 | 5382144 | – |
| 9 | – | – | 0.7435 | – | backward_elimination 0.0378, best_party 0.0605, cost_aware 0.0484, diversity_selection 0.0776, dynamic_selection 0.2103, equal_weights 0.1976, exhaustive_selection 0.0257, forward_selection 0.0256, learned_weights 0.1962, stacking 0.2146, threshold 0.0857, top_k 0.0414 | 5758976 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
