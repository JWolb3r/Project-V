# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82051 | 0.98681 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80434 | 0.98581 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82959 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.81373 | 0.98687 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82959 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83070 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83127 | 0.98756 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82959 | 0.98750 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83784 | 0.98781 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82952 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82952 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.80953 | 0.98662 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82732 | 0.98731 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83451 | 0.98756 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 8 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82619 | 0.98719 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82448 | 0.98713 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84146 | 0.98787 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84203 | 0.98794 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83013 | 0.98744 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84146 | 0.98787 |
| 9 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83870 | 0.98762 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.00687 | -0.00075 |
| 3 | – | 6 | paired | -0.02028 | -0.00138 |
| 5 | – | 2 | paired | -0.04368 | -0.00288 |
| 7 | backward_elimination | 2 | paired | -0.01018 | -0.00088 |
| 7 | best_party | 2 | paired | -0.01018 | -0.00088 |
| 7 | cost_aware | 2 | paired | -0.01018 | -0.00088 |
| 7 | diversity_selection | 2 | paired | -0.01843 | -0.00119 |
| 7 | dynamic_selection | 2 | paired | -0.03429 | -0.00181 |
| 7 | equal_weights | 2 | paired | -0.01843 | -0.00119 |
| 7 | exhaustive_selection | 2 | paired | -0.01018 | -0.00088 |
| 7 | forward_selection | 2 | paired | -0.01018 | -0.00088 |
| 7 | learned_weights | 2 | paired | -0.01732 | -0.00119 |
| 7 | stacking | 2 | paired | -0.01675 | -0.00113 |
| 7 | threshold | 2 | paired | -0.01843 | -0.00119 |
| 7 | top_k | 2 | paired | -0.01018 | -0.00088 |
| 8 | backward_elimination | 6 | paired | -0.01461 | -0.00100 |
| 8 | best_party | 6 | paired | -0.01127 | -0.00100 |
| 8 | cost_aware | 6 | paired | -0.01127 | -0.00100 |
| 8 | diversity_selection | 6 | paired | -0.01461 | -0.00100 |
| 8 | dynamic_selection | 6 | paired | -0.03126 | -0.00156 |
| 8 | equal_weights | 6 | paired | -0.01461 | -0.00100 |
| 8 | exhaustive_selection | 6 | paired | -0.01461 | -0.00100 |
| 8 | forward_selection | 6 | paired | -0.01461 | -0.00100 |
| 8 | learned_weights | 6 | paired | -0.01347 | -0.00087 |
| 8 | stacking | 6 | paired | -0.00628 | -0.00062 |
| 8 | threshold | 6 | paired | -0.01461 | -0.00100 |
| 8 | top_k | 6 | paired | -0.01461 | -0.00100 |
| 9 | backward_elimination | 4 | paired | -0.00687 | -0.00075 |
| 9 | best_party | 4 | paired | -0.00687 | -0.00075 |
| 9 | cost_aware | 4 | paired | -0.00687 | -0.00075 |
| 9 | diversity_selection | 4 | paired | -0.00687 | -0.00075 |
| 9 | dynamic_selection | 4 | paired | -0.02109 | -0.00125 |
| 9 | equal_weights | 4 | paired | -0.00411 | -0.00050 |
| 9 | exhaustive_selection | 4 | paired | -0.00687 | -0.00075 |
| 9 | forward_selection | 4 | paired | -0.00687 | -0.00075 |
| 9 | learned_weights | 4 | paired | -0.00354 | -0.00044 |
| 9 | stacking | 4 | paired | -0.01544 | -0.00094 |
| 9 | threshold | 4 | paired | -0.00411 | -0.00050 |
| 9 | top_k | 4 | paired | -0.00687 | -0.00075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01145 | -0.00083 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02888 | -0.00154 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01238 | -0.00090 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01282 | -0.00090 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00944 | -0.00088 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01330 | -0.00098 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01238 | -0.00090 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00944 | -0.00088 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02361 | -0.00167 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0106 | 0.0458 | – | – | – |
| 2 | – | – | 42.3625 | 0.0651 | – | – | – |
| 3 | – | – | 0.0110 | 0.0462 | – | – | – |
| 4 | – | – | 44.3974 | 0.0658 | – | – | – |
| 5 | – | – | 0.0088 | 0.0524 | – | – | – |
| 6 | – | – | 45.6249 | 0.1264 | – | – | – |
| 7 | – | – | 6.0722 | – | backward_elimination 0.0313, best_party 0.0278, cost_aware 0.0428, diversity_selection 0.0620, dynamic_selection 0.0574, equal_weights 0.0558, exhaustive_selection 0.0287, forward_selection 0.0283, learned_weights 0.0562, stacking 0.0568, threshold 0.0553, top_k 0.0280 | – | – |
| 8 | – | – | 16.1225 | – | backward_elimination 0.0561, best_party 0.0288, cost_aware 0.0282, diversity_selection 0.0553, dynamic_selection 0.0567, equal_weights 0.0572, exhaustive_selection 0.0602, forward_selection 0.0551, learned_weights 0.0714, stacking 0.0553, threshold 0.0554, top_k 0.0553 | – | – |
| 9 | – | – | 14.6690 | – | backward_elimination 0.0285, best_party 0.0284, cost_aware 0.0297, diversity_selection 0.0306, dynamic_selection 0.0578, equal_weights 0.0554, exhaustive_selection 0.0278, forward_selection 0.0288, learned_weights 0.0559, stacking 0.0585, threshold 0.0560, top_k 0.0282 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
