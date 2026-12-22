# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88941 | 0.99125 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87459 | 0.99006 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87459 | 0.99006 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88941 | 0.99125 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87712 | 0.99075 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88787 | 0.99144 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88941 | 0.99125 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88941 | 0.99125 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89161 | 0.99144 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90995 | 0.99256 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88787 | 0.99144 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88941 | 0.99125 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89048 | 0.99113 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89048 | 0.99113 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87756 | 0.99056 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90195 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90486 | 0.99219 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89636 | 0.99175 |
| 4 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89048 | 0.99113 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90969 | 0.99256 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87562 | 0.99056 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90016 | 0.99213 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91208 | 0.99287 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91655 | 0.99319 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90016 | 0.99213 |
| 5 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.90969 | 0.99256 |
| 8 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.82675 | 0.98719 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.02039 | -0.00138 |
| 1 | best_party | 9 | paired | -0.03520 | -0.00256 |
| 1 | cost_aware | 9 | paired | -0.03520 | -0.00256 |
| 1 | diversity_selection | 9 | paired | -0.02039 | -0.00138 |
| 1 | dynamic_selection | 9 | paired | -0.03267 | -0.00187 |
| 1 | equal_weights | 9 | paired | -0.02193 | -0.00119 |
| 1 | exhaustive_selection | 9 | paired | -0.02039 | -0.00138 |
| 1 | forward_selection | 9 | paired | -0.02039 | -0.00138 |
| 1 | learned_weights | 9 | paired | -0.01818 | -0.00119 |
| 1 | stacking | 9 | paired | +0.00016 | -0.00006 |
| 1 | threshold | 9 | paired | -0.02193 | -0.00119 |
| 1 | top_k | 9 | paired | -0.02039 | -0.00138 |
| 3 | backward_elimination | 2 | paired | -0.02148 | -0.00138 |
| 3 | best_party | 2 | paired | -0.02735 | -0.00200 |
| 3 | cost_aware | 2 | paired | -0.02735 | -0.00200 |
| 3 | diversity_selection | 2 | paired | -0.02148 | -0.00138 |
| 3 | dynamic_selection | 2 | paired | -0.04027 | -0.00256 |
| 3 | equal_weights | 2 | paired | -0.02148 | -0.00138 |
| 3 | exhaustive_selection | 2 | paired | -0.02148 | -0.00138 |
| 3 | forward_selection | 2 | paired | -0.02148 | -0.00138 |
| 3 | learned_weights | 2 | paired | -0.01588 | -0.00100 |
| 3 | stacking | 2 | paired | -0.01297 | -0.00094 |
| 3 | threshold | 2 | paired | -0.02148 | -0.00138 |
| 3 | top_k | 2 | paired | -0.02148 | -0.00138 |
| 4 | – | 2 | paired | -0.02735 | -0.00200 |
| 5 | backward_elimination | 6 | paired | -0.00103 | -0.00013 |
| 5 | best_party | 6 | paired | -0.00646 | -0.00056 |
| 5 | cost_aware | 6 | paired | -0.00103 | -0.00013 |
| 5 | diversity_selection | 6 | paired | -0.00103 | -0.00013 |
| 5 | dynamic_selection | 6 | paired | -0.04053 | -0.00256 |
| 5 | equal_weights | 6 | paired | -0.01599 | -0.00100 |
| 5 | exhaustive_selection | 6 | paired | -0.00103 | -0.00013 |
| 5 | forward_selection | 6 | paired | -0.00103 | -0.00013 |
| 5 | learned_weights | 6 | paired | -0.00408 | -0.00025 |
| 5 | stacking | 6 | paired | +0.00040 | +0.00006 |
| 5 | threshold | 6 | paired | -0.01599 | -0.00100 |
| 5 | top_k | 6 | paired | -0.00103 | -0.00013 |
| 7 | – | 6 | paired | -0.00646 | -0.00056 |
| 8 | – | 9 | paired | -0.08304 | -0.00544 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01980 | -0.00119 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.00267 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01271 | -0.00081 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03783 | -0.00233 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02301 | -0.00171 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02119 | -0.00156 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00414 | -0.00031 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01430 | -0.00096 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01980 | -0.00119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.8998 | – | backward_elimination 0.0669, best_party 0.0384, cost_aware 0.0477, diversity_selection 0.0899, dynamic_selection 0.1111, equal_weights 0.1125, exhaustive_selection 0.0729, forward_selection 0.0729, learned_weights 0.1091, stacking 0.1073, threshold 0.1023, top_k 0.0656 | – | – |
| 2 | – | – | 3.4992 | 0.0943 | – | – | – |
| 3 | – | – | 2.9921 | – | backward_elimination 0.1127, best_party 0.0330, cost_aware 0.0330, diversity_selection 0.0973, dynamic_selection 0.0977, equal_weights 0.0996, exhaustive_selection 0.0987, forward_selection 0.0979, learned_weights 0.0974, stacking 0.0979, threshold 0.0965, top_k 0.1194 | – | – |
| 4 | – | – | 0.0100 | 0.0443 | – | – | – |
| 5 | – | – | 3.0776 | – | backward_elimination 0.0660, best_party 0.0339, cost_aware 0.0652, diversity_selection 0.0640, dynamic_selection 0.1013, equal_weights 0.0955, exhaustive_selection 0.0643, forward_selection 0.0642, learned_weights 0.0987, stacking 0.0960, threshold 0.1030, top_k 0.0652 | – | – |
| 6 | – | – | 3.8978 | 0.0946 | – | – | – |
| 7 | – | – | 0.0103 | 0.0479 | – | – | – |
| 8 | – | – | 0.0091 | 0.0433 | – | – | – |
| 9 | – | – | 3.6720 | 0.0819 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
