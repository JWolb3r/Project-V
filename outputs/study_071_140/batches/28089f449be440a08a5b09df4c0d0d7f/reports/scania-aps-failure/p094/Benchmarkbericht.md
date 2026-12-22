# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77391 | 0.98519 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.81010 | 0.98669 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84694 | 0.98831 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83893 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 1 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76665 | 0.98494 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.80427 | 0.98656 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84655 | 0.98838 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83742 | 0.98794 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85068 | 0.98856 |
| 3 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 4 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.71786 | 0.98281 |
| 5 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74344 | 0.98369 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85678 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74888 | 0.98413 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.79445 | 0.98594 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84916 | 0.98850 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.83742 | 0.98794 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85589 | 0.98887 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.00876 | +0.00019 |
| 1 | best_party | 3 | paired | +0.00876 | +0.00019 |
| 1 | cost_aware | 3 | paired | +0.00876 | +0.00019 |
| 1 | diversity_selection | 3 | paired | +0.00876 | +0.00019 |
| 1 | dynamic_selection | 3 | paired | -0.07412 | -0.00350 |
| 1 | equal_weights | 3 | paired | -0.03793 | -0.00200 |
| 1 | exhaustive_selection | 3 | paired | +0.00876 | +0.00019 |
| 1 | forward_selection | 3 | paired | +0.00876 | +0.00019 |
| 1 | learned_weights | 3 | paired | -0.00108 | -0.00038 |
| 1 | stacking | 3 | paired | -0.00909 | -0.00081 |
| 1 | threshold | 3 | paired | +0.00876 | +0.00019 |
| 1 | top_k | 3 | paired | +0.00876 | +0.00019 |
| 2 | backward_elimination | 7 | paired | +0.00989 | +0.00038 |
| 2 | best_party | 7 | paired | +0.00989 | +0.00038 |
| 2 | cost_aware | 7 | paired | +0.00989 | +0.00038 |
| 2 | diversity_selection | 7 | paired | +0.00989 | +0.00038 |
| 2 | dynamic_selection | 7 | paired | -0.07414 | -0.00325 |
| 2 | equal_weights | 7 | paired | -0.03652 | -0.00162 |
| 2 | exhaustive_selection | 7 | paired | +0.00989 | +0.00038 |
| 2 | forward_selection | 7 | paired | +0.00989 | +0.00038 |
| 2 | learned_weights | 7 | paired | +0.00576 | +0.00019 |
| 2 | stacking | 7 | paired | -0.00337 | -0.00025 |
| 2 | threshold | 7 | paired | +0.00989 | +0.00038 |
| 2 | top_k | 7 | paired | +0.00989 | +0.00038 |
| 4 | – | 5 | paired | -0.12771 | -0.00556 |
| 6 | – | 7 | paired | -0.09735 | -0.00450 |
| 8 | – | 3 | paired | +0.00876 | +0.00019 |
| 9 | backward_elimination | 5 | paired | +0.01032 | +0.00050 |
| 9 | best_party | 5 | paired | +0.01032 | +0.00050 |
| 9 | cost_aware | 5 | paired | +0.01032 | +0.00050 |
| 9 | diversity_selection | 5 | paired | +0.01032 | +0.00050 |
| 9 | dynamic_selection | 5 | paired | -0.09669 | -0.00425 |
| 9 | equal_weights | 5 | paired | -0.05112 | -0.00244 |
| 9 | exhaustive_selection | 5 | paired | +0.01032 | +0.00050 |
| 9 | forward_selection | 5 | paired | +0.01032 | +0.00050 |
| 9 | learned_weights | 5 | paired | +0.00359 | +0.00013 |
| 9 | stacking | 5 | paired | -0.00815 | -0.00044 |
| 9 | threshold | 5 | paired | +0.01032 | +0.00050 |
| 9 | top_k | 5 | paired | +0.01032 | +0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00687 | -0.00050 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00275 | -0.00002 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04186 | -0.00202 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07210 | -0.00329 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00966 | +0.00035 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08165 | -0.00367 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 27.1207 | – | backward_elimination 0.0364, best_party 0.0355, cost_aware 0.0500, diversity_selection 0.0317, dynamic_selection 0.0635, equal_weights 0.0605, exhaustive_selection 0.0280, forward_selection 0.0287, learned_weights 0.0597, stacking 0.0560, threshold 0.0288, top_k 0.0316 | – | – |
| 2 | – | – | 48.9944 | – | backward_elimination 0.0351, best_party 0.0310, cost_aware 0.0314, diversity_selection 0.0301, dynamic_selection 0.0591, equal_weights 0.0579, exhaustive_selection 0.0285, forward_selection 0.0280, learned_weights 0.0577, stacking 0.0573, threshold 0.0285, top_k 0.0275 | – | – |
| 3 | – | – | 40.4799 | 0.0663 | – | – | – |
| 4 | – | – | 0.0098 | 0.0408 | – | – | – |
| 5 | – | – | 40.4449 | 0.0657 | – | – | – |
| 6 | – | – | 0.0099 | 0.0412 | – | – | – |
| 7 | – | – | 49.9090 | 0.0982 | – | – | – |
| 8 | – | – | 0.0280 | 0.0414 | – | – | – |
| 9 | – | – | 85.7591 | – | backward_elimination 0.0300, best_party 0.0279, cost_aware 0.0272, diversity_selection 0.0301, dynamic_selection 0.0603, equal_weights 0.0818, exhaustive_selection 0.0338, forward_selection 0.0319, learned_weights 0.0607, stacking 0.0603, threshold 0.0301, top_k 0.0312 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
