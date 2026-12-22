# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70568 | 0.98175 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.67919 | 0.98131 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80371 | 0.98650 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82393 | 0.98700 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83467 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82444 | 0.98731 |
| 4 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83005 | 0.98713 |
| 5 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81929 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65028 | 0.98056 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77934 | 0.98525 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84210 | 0.98800 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83995 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84627 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.73026 | 0.98344 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77638 | 0.98519 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82113 | 0.98675 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82392 | 0.98706 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.80352 | 0.98625 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81951 | 0.98650 |
| 9 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.79191 | 0.98531 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.14234 | -0.00694 |
| 4 | backward_elimination | 3 | paired | -0.01552 | -0.00125 |
| 4 | best_party | 3 | paired | -0.01552 | -0.00125 |
| 4 | cost_aware | 3 | paired | -0.01552 | -0.00125 |
| 4 | diversity_selection | 3 | paired | -0.01552 | -0.00125 |
| 4 | dynamic_selection | 3 | paired | -0.16638 | -0.00706 |
| 4 | equal_weights | 3 | paired | -0.04186 | -0.00187 |
| 4 | exhaustive_selection | 3 | paired | -0.01552 | -0.00125 |
| 4 | forward_selection | 3 | paired | -0.01552 | -0.00125 |
| 4 | learned_weights | 3 | paired | -0.02164 | -0.00138 |
| 4 | stacking | 3 | paired | -0.01091 | -0.00056 |
| 4 | threshold | 3 | paired | -0.02113 | -0.00106 |
| 4 | top_k | 3 | paired | -0.01552 | -0.00125 |
| 5 | – | 3 | paired | -0.02628 | -0.00150 |
| 7 | backward_elimination | 6 | paired | +0.00548 | +0.00000 |
| 7 | best_party | 6 | paired | +0.00548 | +0.00000 |
| 7 | cost_aware | 6 | paired | +0.00548 | +0.00000 |
| 7 | diversity_selection | 6 | paired | +0.00548 | +0.00000 |
| 7 | dynamic_selection | 6 | paired | -0.19051 | -0.00762 |
| 7 | equal_weights | 6 | paired | -0.06145 | -0.00294 |
| 7 | exhaustive_selection | 6 | paired | +0.00548 | +0.00000 |
| 7 | forward_selection | 6 | paired | +0.00548 | +0.00000 |
| 7 | learned_weights | 6 | paired | +0.00131 | -0.00019 |
| 7 | stacking | 6 | paired | -0.00084 | -0.00031 |
| 7 | threshold | 6 | paired | +0.00548 | +0.00000 |
| 7 | top_k | 6 | paired | +0.00548 | +0.00000 |
| 8 | backward_elimination | 2 | paired | -0.02851 | -0.00219 |
| 8 | best_party | 2 | paired | -0.02851 | -0.00219 |
| 8 | cost_aware | 2 | paired | -0.02851 | -0.00219 |
| 8 | diversity_selection | 2 | paired | -0.02851 | -0.00219 |
| 8 | dynamic_selection | 2 | paired | -0.11776 | -0.00525 |
| 8 | equal_weights | 2 | paired | -0.07164 | -0.00350 |
| 8 | exhaustive_selection | 2 | paired | -0.02851 | -0.00219 |
| 8 | forward_selection | 2 | paired | -0.02851 | -0.00219 |
| 8 | learned_weights | 2 | paired | -0.02690 | -0.00194 |
| 8 | stacking | 2 | paired | -0.02411 | -0.00163 |
| 8 | threshold | 2 | paired | -0.04451 | -0.00244 |
| 8 | top_k | 2 | paired | -0.02851 | -0.00219 |
| 9 | – | 6 | paired | -0.04888 | -0.00287 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05832 | -0.00277 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01574 | -0.00117 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02005 | -0.00117 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01285 | -0.00115 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01195 | -0.00083 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07250 | -0.00377 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15822 | -0.00665 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0084 | 0.0368 | – | – | – |
| 2 | – | – | 44.7358 | 0.0671 | – | – | – |
| 3 | – | – | 45.9844 | 0.0754 | – | – | – |
| 4 | – | – | 33.2894 | – | backward_elimination 0.0360, best_party 0.0584, cost_aware 0.0578, diversity_selection 0.0507, dynamic_selection 0.1358, equal_weights 0.1163, exhaustive_selection 0.0324, forward_selection 0.0276, learned_weights 0.0866, stacking 0.1144, threshold 0.0744, top_k 0.0547 | – | – |
| 5 | – | – | 0.0081 | 0.0331 | – | – | – |
| 6 | – | – | 48.4878 | 0.0731 | – | – | – |
| 7 | – | – | 4.7060 | – | backward_elimination 0.0283, best_party 0.0267, cost_aware 0.0301, diversity_selection 0.0282, dynamic_selection 0.0775, equal_weights 0.0836, exhaustive_selection 0.0270, forward_selection 0.0339, learned_weights 0.0824, stacking 0.0738, threshold 0.0226, top_k 0.0230 | – | – |
| 8 | – | – | 10.9483 | – | backward_elimination 0.0281, best_party 0.0251, cost_aware 0.0242, diversity_selection 0.0256, dynamic_selection 0.0760, equal_weights 0.0690, exhaustive_selection 0.0300, forward_selection 0.0337, learned_weights 0.1170, stacking 0.0837, threshold 0.0526, top_k 0.0261 | – | – |
| 9 | – | – | 0.0110 | 0.0431 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
