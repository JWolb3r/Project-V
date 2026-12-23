# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65028 | 0.98056 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77934 | 0.98525 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84210 | 0.98800 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83995 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84627 | 0.98819 |
| 2 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.79191 | 0.98531 |
| 3 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67919 | 0.98131 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80371 | 0.98650 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82393 | 0.98700 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83467 | 0.98781 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82444 | 0.98731 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.83005 | 0.98713 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81929 | 0.98687 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.73026 | 0.98344 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.77638 | 0.98519 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82113 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82392 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.80352 | 0.98625 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.81951 | 0.98650 |
| 9 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70568 | 0.98175 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | +0.00548 | +0.00000 |
| 1 | best_party | 6 | paired | +0.00548 | +0.00000 |
| 1 | cost_aware | 6 | paired | +0.00548 | +0.00000 |
| 1 | diversity_selection | 6 | paired | +0.00548 | +0.00000 |
| 1 | dynamic_selection | 6 | paired | -0.19051 | -0.00762 |
| 1 | equal_weights | 6 | paired | -0.06145 | -0.00294 |
| 1 | exhaustive_selection | 6 | paired | +0.00548 | +0.00000 |
| 1 | forward_selection | 6 | paired | +0.00548 | +0.00000 |
| 1 | learned_weights | 6 | paired | +0.00131 | -0.00019 |
| 1 | stacking | 6 | paired | -0.00084 | -0.00031 |
| 1 | threshold | 6 | paired | +0.00548 | +0.00000 |
| 1 | top_k | 6 | paired | +0.00548 | +0.00000 |
| 2 | – | 6 | paired | -0.04888 | -0.00287 |
| 5 | backward_elimination | 4 | paired | -0.01552 | -0.00125 |
| 5 | best_party | 4 | paired | -0.01552 | -0.00125 |
| 5 | cost_aware | 4 | paired | -0.01552 | -0.00125 |
| 5 | diversity_selection | 4 | paired | -0.01552 | -0.00125 |
| 5 | dynamic_selection | 4 | paired | -0.16638 | -0.00706 |
| 5 | equal_weights | 4 | paired | -0.04186 | -0.00187 |
| 5 | exhaustive_selection | 4 | paired | -0.01552 | -0.00125 |
| 5 | forward_selection | 4 | paired | -0.01552 | -0.00125 |
| 5 | learned_weights | 4 | paired | -0.02164 | -0.00138 |
| 5 | stacking | 4 | paired | -0.01091 | -0.00056 |
| 5 | threshold | 4 | paired | -0.02113 | -0.00106 |
| 5 | top_k | 4 | paired | -0.01552 | -0.00125 |
| 7 | – | 4 | paired | -0.02628 | -0.00150 |
| 8 | backward_elimination | 3 | paired | -0.02851 | -0.00219 |
| 8 | best_party | 3 | paired | -0.02851 | -0.00219 |
| 8 | cost_aware | 3 | paired | -0.02851 | -0.00219 |
| 8 | diversity_selection | 3 | paired | -0.02851 | -0.00219 |
| 8 | dynamic_selection | 3 | paired | -0.11776 | -0.00525 |
| 8 | equal_weights | 3 | paired | -0.07164 | -0.00350 |
| 8 | exhaustive_selection | 3 | paired | -0.02851 | -0.00219 |
| 8 | forward_selection | 3 | paired | -0.02851 | -0.00219 |
| 8 | learned_weights | 3 | paired | -0.02690 | -0.00194 |
| 8 | stacking | 3 | paired | -0.02411 | -0.00163 |
| 8 | threshold | 3 | paired | -0.04451 | -0.00244 |
| 8 | top_k | 3 | paired | -0.02851 | -0.00219 |
| 9 | – | 3 | paired | -0.14234 | -0.00694 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07250 | -0.00377 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01195 | -0.00083 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02005 | -0.00117 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01574 | -0.00117 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05832 | -0.00277 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15822 | -0.00665 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7033 | – | backward_elimination 0.0303, best_party 0.0282, cost_aware 0.0470, diversity_selection 0.0299, dynamic_selection 0.1313, equal_weights 0.1962, exhaustive_selection 0.0525, forward_selection 0.0409, learned_weights 0.1335, stacking 0.1127, threshold 0.0272, top_k 0.0267 | – | – |
| 2 | – | – | 0.0108 | 0.0534 | – | – | – |
| 3 | – | – | 44.6179 | 0.0716 | – | – | – |
| 4 | – | – | 45.9600 | 0.0769 | – | – | – |
| 5 | – | – | 33.3381 | – | backward_elimination 0.0590, best_party 0.0514, cost_aware 0.0317, diversity_selection 0.0330, dynamic_selection 0.0831, equal_weights 0.1228, exhaustive_selection 0.0265, forward_selection 0.0241, learned_weights 0.0826, stacking 0.0773, threshold 0.0567, top_k 0.0253 | – | – |
| 6 | – | – | 48.5241 | 0.0879 | – | – | – |
| 7 | – | – | 0.0078 | 0.0320 | – | – | – |
| 8 | – | – | 10.9340 | – | backward_elimination 0.0272, best_party 0.0281, cost_aware 0.0244, diversity_selection 0.0237, dynamic_selection 0.0748, equal_weights 0.0887, exhaustive_selection 0.0235, forward_selection 0.0296, learned_weights 0.1054, stacking 0.1169, threshold 0.0548, top_k 0.0269 | – | – |
| 9 | – | – | 0.0085 | 0.0356 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
