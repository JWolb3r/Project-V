# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82448 | 0.98713 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84146 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84203 | 0.98794 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83013 | 0.98744 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84146 | 0.98787 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 2 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83870 | 0.98762 |
| 3 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82952 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82952 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80953 | 0.98662 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82732 | 0.98731 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83451 | 0.98756 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82619 | 0.98719 |
| 5 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82959 | 0.98750 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.81373 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82959 | 0.98750 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83070 | 0.98750 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83127 | 0.98756 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82959 | 0.98750 |
| 6 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82051 | 0.98681 |
| 9 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80434 | 0.98581 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00687 | -0.00075 |
| 1 | best_party | 5 | paired | -0.00687 | -0.00075 |
| 1 | cost_aware | 5 | paired | -0.00687 | -0.00075 |
| 1 | diversity_selection | 5 | paired | -0.00687 | -0.00075 |
| 1 | dynamic_selection | 5 | paired | -0.02109 | -0.00125 |
| 1 | equal_weights | 5 | paired | -0.00411 | -0.00050 |
| 1 | exhaustive_selection | 5 | paired | -0.00687 | -0.00075 |
| 1 | forward_selection | 5 | paired | -0.00687 | -0.00075 |
| 1 | learned_weights | 5 | paired | -0.00354 | -0.00044 |
| 1 | stacking | 5 | paired | -0.01544 | -0.00094 |
| 1 | threshold | 5 | paired | -0.00411 | -0.00050 |
| 1 | top_k | 5 | paired | -0.00687 | -0.00075 |
| 2 | – | 5 | paired | -0.00687 | -0.00075 |
| 4 | backward_elimination | 7 | paired | -0.01461 | -0.00100 |
| 4 | best_party | 7 | paired | -0.01127 | -0.00100 |
| 4 | cost_aware | 7 | paired | -0.01127 | -0.00100 |
| 4 | diversity_selection | 7 | paired | -0.01461 | -0.00100 |
| 4 | dynamic_selection | 7 | paired | -0.03126 | -0.00156 |
| 4 | equal_weights | 7 | paired | -0.01461 | -0.00100 |
| 4 | exhaustive_selection | 7 | paired | -0.01461 | -0.00100 |
| 4 | forward_selection | 7 | paired | -0.01461 | -0.00100 |
| 4 | learned_weights | 7 | paired | -0.01347 | -0.00087 |
| 4 | stacking | 7 | paired | -0.00628 | -0.00062 |
| 4 | threshold | 7 | paired | -0.01461 | -0.00100 |
| 4 | top_k | 7 | paired | -0.01461 | -0.00100 |
| 6 | backward_elimination | 3 | paired | -0.01018 | -0.00088 |
| 6 | best_party | 3 | paired | -0.01018 | -0.00088 |
| 6 | cost_aware | 3 | paired | -0.01018 | -0.00088 |
| 6 | diversity_selection | 3 | paired | -0.01843 | -0.00119 |
| 6 | dynamic_selection | 3 | paired | -0.03429 | -0.00181 |
| 6 | equal_weights | 3 | paired | -0.01843 | -0.00119 |
| 6 | exhaustive_selection | 3 | paired | -0.01018 | -0.00088 |
| 6 | forward_selection | 3 | paired | -0.01018 | -0.00088 |
| 6 | learned_weights | 3 | paired | -0.01732 | -0.00119 |
| 6 | stacking | 3 | paired | -0.01675 | -0.00113 |
| 6 | threshold | 3 | paired | -0.01843 | -0.00119 |
| 6 | top_k | 3 | paired | -0.01018 | -0.00088 |
| 8 | – | 7 | paired | -0.02028 | -0.00138 |
| 9 | – | 3 | paired | -0.04368 | -0.00288 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00090 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00944 | -0.00088 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01238 | -0.00090 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00944 | -0.00088 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01330 | -0.00098 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02361 | -0.00167 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02888 | -0.00154 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01145 | -0.00083 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00088 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01282 | -0.00090 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.6774 | – | backward_elimination 0.0299, best_party 0.0282, cost_aware 0.0432, diversity_selection 0.0284, dynamic_selection 0.0570, equal_weights 0.0574, exhaustive_selection 0.0287, forward_selection 0.0296, learned_weights 0.0609, stacking 0.0564, threshold 0.0556, top_k 0.0294 | – | – |
| 2 | – | – | 0.0104 | 0.0424 | – | – | – |
| 3 | – | – | 42.2986 | 0.0682 | – | – | – |
| 4 | – | – | 16.1966 | – | backward_elimination 0.0587, best_party 0.0282, cost_aware 0.0285, diversity_selection 0.0563, dynamic_selection 0.0572, equal_weights 0.0555, exhaustive_selection 0.0553, forward_selection 0.0570, learned_weights 0.0616, stacking 0.0553, threshold 0.0559, top_k 0.0555 | – | – |
| 5 | – | – | 44.3121 | 0.0669 | – | – | – |
| 6 | – | – | 6.0804 | – | backward_elimination 0.0436, best_party 0.0287, cost_aware 0.0284, diversity_selection 0.0555, dynamic_selection 0.0604, equal_weights 0.0569, exhaustive_selection 0.0282, forward_selection 0.0281, learned_weights 0.0561, stacking 0.0564, threshold 0.0585, top_k 0.0436 | – | – |
| 7 | – | – | 45.4573 | 0.1475 | – | – | – |
| 8 | – | – | 0.0108 | 0.0448 | – | – | – |
| 9 | – | – | 0.0257 | 0.0387 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
