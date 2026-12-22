# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83279 | 0.98731 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.79442 | 0.98569 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98706 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82731 | 0.98713 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82335 | 0.98700 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 5 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84039 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80971 | 0.98650 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81813 | 0.98681 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82160 | 0.98700 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83125 | 0.98750 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81813 | 0.98681 |
| 8 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83455 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83455 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82098 | 0.98706 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82844 | 0.98731 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82844 | 0.98731 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82956 | 0.98738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.01278 | -0.00106 |
| 4 | backward_elimination | 5 | paired | -0.00040 | -0.00038 |
| 4 | best_party | 5 | paired | -0.00040 | -0.00038 |
| 4 | cost_aware | 5 | paired | -0.00040 | -0.00038 |
| 4 | diversity_selection | 5 | paired | -0.00040 | -0.00038 |
| 4 | dynamic_selection | 5 | paired | -0.04637 | -0.00250 |
| 4 | equal_weights | 5 | paired | -0.01744 | -0.00119 |
| 4 | exhaustive_selection | 5 | paired | -0.00040 | -0.00038 |
| 4 | forward_selection | 5 | paired | -0.00040 | -0.00038 |
| 4 | learned_weights | 5 | paired | -0.01460 | -0.00113 |
| 4 | stacking | 5 | paired | -0.01348 | -0.00106 |
| 4 | threshold | 5 | paired | -0.01744 | -0.00119 |
| 4 | top_k | 5 | paired | -0.00040 | -0.00038 |
| 6 | – | 5 | paired | -0.00040 | -0.00038 |
| 7 | – | 2 | paired | -0.03602 | -0.00250 |
| 8 | backward_elimination | 2 | paired | -0.03602 | -0.00250 |
| 8 | best_party | 2 | paired | -0.03602 | -0.00250 |
| 8 | cost_aware | 2 | paired | -0.03602 | -0.00250 |
| 8 | diversity_selection | 2 | paired | -0.03602 | -0.00250 |
| 8 | dynamic_selection | 2 | paired | -0.03831 | -0.00219 |
| 8 | equal_weights | 2 | paired | -0.02989 | -0.00188 |
| 8 | exhaustive_selection | 2 | paired | -0.03602 | -0.00250 |
| 8 | forward_selection | 2 | paired | -0.03602 | -0.00250 |
| 8 | learned_weights | 2 | paired | -0.02642 | -0.00169 |
| 8 | stacking | 2 | paired | -0.01677 | -0.00119 |
| 8 | threshold | 2 | paired | -0.02989 | -0.00188 |
| 8 | top_k | 2 | paired | -0.03602 | -0.00250 |
| 9 | backward_elimination | 3 | paired | -0.01601 | -0.00100 |
| 9 | best_party | 3 | paired | -0.01102 | -0.00075 |
| 9 | cost_aware | 3 | paired | -0.01102 | -0.00075 |
| 9 | diversity_selection | 3 | paired | -0.01601 | -0.00100 |
| 9 | dynamic_selection | 3 | paired | -0.02459 | -0.00131 |
| 9 | equal_weights | 3 | paired | -0.01601 | -0.00100 |
| 9 | exhaustive_selection | 3 | paired | -0.01601 | -0.00100 |
| 9 | forward_selection | 3 | paired | -0.01601 | -0.00100 |
| 9 | learned_weights | 3 | paired | -0.01713 | -0.00106 |
| 9 | stacking | 3 | paired | -0.01713 | -0.00106 |
| 9 | threshold | 3 | paired | -0.01601 | -0.00100 |
| 9 | top_k | 3 | paired | -0.01601 | -0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02111 | -0.00135 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01938 | -0.00129 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01581 | -0.00121 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01640 | -0.00131 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01579 | -0.00110 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03642 | -0.00200 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02111 | -0.00135 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01581 | -0.00121 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0151 | 0.0464 | – | – | – |
| 2 | – | – | 42.0972 | 0.0666 | – | – | – |
| 3 | – | – | 46.2428 | 0.0701 | – | – | – |
| 4 | – | – | 3.4056 | – | backward_elimination 0.0255, best_party 0.0239, cost_aware 0.0241, diversity_selection 0.0240, dynamic_selection 0.0687, equal_weights 0.0653, exhaustive_selection 0.0219, forward_selection 0.0224, learned_weights 0.0648, stacking 0.0634, threshold 0.0644, top_k 0.0220 | – | – |
| 5 | – | – | 41.0326 | 0.0660 | – | – | – |
| 6 | – | – | 0.0090 | 0.0373 | – | – | – |
| 7 | – | – | 0.0080 | 0.0333 | – | – | – |
| 8 | – | – | 2.3999 | – | backward_elimination 0.0231, best_party 0.0371, cost_aware 0.0237, diversity_selection 0.0222, dynamic_selection 0.0657, equal_weights 0.0634, exhaustive_selection 0.0218, forward_selection 0.0235, learned_weights 0.0644, stacking 0.0634, threshold 0.0632, top_k 0.0222 | – | – |
| 9 | – | – | 7.0146 | – | backward_elimination 0.0675, best_party 0.0219, cost_aware 0.0220, diversity_selection 0.0641, dynamic_selection 0.0647, equal_weights 0.0640, exhaustive_selection 0.0643, forward_selection 0.0647, learned_weights 0.0641, stacking 0.0788, threshold 0.0660, top_k 0.0649 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
