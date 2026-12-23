# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83279 | 0.98731 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83455 | 0.98762 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83455 | 0.98762 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82098 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82844 | 0.98731 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82844 | 0.98731 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82956 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79442 | 0.98569 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82619 | 0.98706 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82731 | 0.98713 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82335 | 0.98700 |
| 6 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84039 | 0.98781 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80971 | 0.98650 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81813 | 0.98681 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82160 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83125 | 0.98750 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81813 | 0.98681 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81201 | 0.98619 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.01278 | -0.00106 |
| 3 | – | 2 | paired | -0.03602 | -0.00250 |
| 5 | backward_elimination | 4 | paired | -0.01601 | -0.00100 |
| 5 | best_party | 4 | paired | -0.01102 | -0.00075 |
| 5 | cost_aware | 4 | paired | -0.01102 | -0.00075 |
| 5 | diversity_selection | 4 | paired | -0.01601 | -0.00100 |
| 5 | dynamic_selection | 4 | paired | -0.02459 | -0.00131 |
| 5 | equal_weights | 4 | paired | -0.01601 | -0.00100 |
| 5 | exhaustive_selection | 4 | paired | -0.01601 | -0.00100 |
| 5 | forward_selection | 4 | paired | -0.01601 | -0.00100 |
| 5 | learned_weights | 4 | paired | -0.01713 | -0.00106 |
| 5 | stacking | 4 | paired | -0.01713 | -0.00106 |
| 5 | threshold | 4 | paired | -0.01601 | -0.00100 |
| 5 | top_k | 4 | paired | -0.01601 | -0.00100 |
| 6 | backward_elimination | 7 | paired | -0.00040 | -0.00038 |
| 6 | best_party | 7 | paired | -0.00040 | -0.00038 |
| 6 | cost_aware | 7 | paired | -0.00040 | -0.00038 |
| 6 | diversity_selection | 7 | paired | -0.00040 | -0.00038 |
| 6 | dynamic_selection | 7 | paired | -0.04637 | -0.00250 |
| 6 | equal_weights | 7 | paired | -0.01744 | -0.00119 |
| 6 | exhaustive_selection | 7 | paired | -0.00040 | -0.00038 |
| 6 | forward_selection | 7 | paired | -0.00040 | -0.00038 |
| 6 | learned_weights | 7 | paired | -0.01460 | -0.00113 |
| 6 | stacking | 7 | paired | -0.01348 | -0.00106 |
| 6 | threshold | 7 | paired | -0.01744 | -0.00119 |
| 6 | top_k | 7 | paired | -0.00040 | -0.00038 |
| 8 | – | 7 | paired | -0.00040 | -0.00038 |
| 9 | backward_elimination | 2 | paired | -0.03602 | -0.00250 |
| 9 | best_party | 2 | paired | -0.03602 | -0.00250 |
| 9 | cost_aware | 2 | paired | -0.03602 | -0.00250 |
| 9 | diversity_selection | 2 | paired | -0.03602 | -0.00250 |
| 9 | dynamic_selection | 2 | paired | -0.03831 | -0.00219 |
| 9 | equal_weights | 2 | paired | -0.02989 | -0.00188 |
| 9 | exhaustive_selection | 2 | paired | -0.03602 | -0.00250 |
| 9 | forward_selection | 2 | paired | -0.03602 | -0.00250 |
| 9 | learned_weights | 2 | paired | -0.02642 | -0.00169 |
| 9 | stacking | 2 | paired | -0.01677 | -0.00119 |
| 9 | threshold | 2 | paired | -0.02989 | -0.00188 |
| 9 | top_k | 2 | paired | -0.03602 | -0.00250 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02111 | -0.00135 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01579 | -0.00110 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01581 | -0.00121 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03642 | -0.00200 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01640 | -0.00131 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01938 | -0.00129 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02111 | -0.00135 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01747 | -0.00129 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01581 | -0.00121 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0081 | 0.0333 | – | – | – |
| 2 | – | – | 42.0445 | 0.0704 | – | – | – |
| 3 | – | – | 0.0076 | 0.0330 | – | – | – |
| 4 | – | – | 46.1645 | 0.0706 | – | – | – |
| 5 | – | – | 6.9086 | – | backward_elimination 0.0709, best_party 0.0394, cost_aware 0.0241, diversity_selection 0.0688, dynamic_selection 0.0670, equal_weights 0.0657, exhaustive_selection 0.0645, forward_selection 0.0647, learned_weights 0.0649, stacking 0.0648, threshold 0.0641, top_k 0.0646 | – | – |
| 6 | – | – | 3.4185 | – | backward_elimination 0.0224, best_party 0.0231, cost_aware 0.0219, diversity_selection 0.0221, dynamic_selection 0.0649, equal_weights 0.0641, exhaustive_selection 0.0220, forward_selection 0.0219, learned_weights 0.0637, stacking 0.0635, threshold 0.0633, top_k 0.0218 | – | – |
| 7 | – | – | 41.0285 | 0.0672 | – | – | – |
| 8 | – | – | 0.0082 | 0.0339 | – | – | – |
| 9 | – | – | 2.3599 | – | backward_elimination 0.0248, best_party 0.0219, cost_aware 0.0220, diversity_selection 0.0215, dynamic_selection 0.0659, equal_weights 0.0674, exhaustive_selection 0.0221, forward_selection 0.0220, learned_weights 0.0636, stacking 0.0629, threshold 0.0793, top_k 0.0218 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
