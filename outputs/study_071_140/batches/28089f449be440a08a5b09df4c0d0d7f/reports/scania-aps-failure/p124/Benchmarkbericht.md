# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88243 | 0.99094 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89604 | 0.99175 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91704 | 0.99319 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91374 | 0.99294 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89604 | 0.99175 |
| 1 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88332 | 0.99106 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90953 | 0.99262 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90077 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.89762 | 0.99187 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90782 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85854 | 0.98906 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88238 | 0.99075 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91199 | 0.99256 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91199 | 0.99256 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.88828 | 0.99138 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90380 | 0.99225 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90535 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 7 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.90357 | 0.99231 |
| 8 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.91776 | 0.99319 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00796 | +0.00056 |
| 1 | best_party | 8 | paired | +0.00796 | +0.00056 |
| 1 | cost_aware | 8 | paired | +0.00796 | +0.00056 |
| 1 | diversity_selection | 8 | paired | +0.00796 | +0.00056 |
| 1 | dynamic_selection | 8 | paired | -0.02737 | -0.00169 |
| 1 | equal_weights | 8 | paired | -0.01375 | -0.00087 |
| 1 | exhaustive_selection | 8 | paired | +0.00796 | +0.00056 |
| 1 | forward_selection | 8 | paired | +0.00796 | +0.00056 |
| 1 | learned_weights | 8 | paired | +0.00724 | +0.00056 |
| 1 | stacking | 8 | paired | +0.00395 | +0.00031 |
| 1 | threshold | 8 | paired | -0.01375 | -0.00087 |
| 1 | top_k | 8 | paired | +0.00796 | +0.00056 |
| 3 | backward_elimination | 2 | paired | -0.01002 | -0.00075 |
| 3 | best_party | 2 | paired | -0.01002 | -0.00075 |
| 3 | cost_aware | 2 | paired | -0.01002 | -0.00075 |
| 3 | diversity_selection | 2 | paired | -0.01002 | -0.00075 |
| 3 | dynamic_selection | 2 | paired | -0.03451 | -0.00206 |
| 3 | equal_weights | 2 | paired | -0.02022 | -0.00125 |
| 3 | exhaustive_selection | 2 | paired | -0.01002 | -0.00075 |
| 3 | forward_selection | 2 | paired | -0.01002 | -0.00075 |
| 3 | learned_weights | 2 | paired | -0.00831 | -0.00050 |
| 3 | stacking | 2 | paired | -0.01707 | -0.00100 |
| 3 | threshold | 2 | paired | -0.02022 | -0.00125 |
| 3 | top_k | 2 | paired | -0.01002 | -0.00075 |
| 4 | – | 2 | paired | -0.05929 | -0.00406 |
| 6 | – | 5 | paired | -0.03378 | -0.00238 |
| 7 | backward_elimination | 5 | paired | -0.01259 | -0.00081 |
| 7 | best_party | 5 | paired | -0.00416 | -0.00056 |
| 7 | cost_aware | 5 | paired | -0.00416 | -0.00056 |
| 7 | diversity_selection | 5 | paired | -0.01259 | -0.00081 |
| 7 | dynamic_selection | 5 | paired | -0.02788 | -0.00175 |
| 7 | equal_weights | 5 | paired | -0.01259 | -0.00081 |
| 7 | exhaustive_selection | 5 | paired | -0.01259 | -0.00081 |
| 7 | forward_selection | 5 | paired | -0.01259 | -0.00081 |
| 7 | learned_weights | 5 | paired | -0.01236 | -0.00088 |
| 7 | stacking | 5 | paired | -0.01081 | -0.00075 |
| 7 | threshold | 5 | paired | -0.01259 | -0.00081 |
| 7 | top_k | 5 | paired | -0.01259 | -0.00081 |
| 9 | – | 8 | paired | +0.00796 | +0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02992 | -0.00183 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01552 | -0.00098 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00207 | -0.00025 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01552 | -0.00098 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00207 | -0.00025 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02837 | -0.00196 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00447 | -0.00027 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00797 | -0.00048 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6341 | – | backward_elimination 0.0423, best_party 0.0564, cost_aware 0.0409, diversity_selection 0.0401, dynamic_selection 0.0908, equal_weights 0.0842, exhaustive_selection 0.0418, forward_selection 0.0408, learned_weights 0.0830, stacking 0.0805, threshold 0.0807, top_k 0.0410 | – | – |
| 2 | – | – | 3.2494 | 0.0818 | – | – | – |
| 3 | – | – | 2.6103 | – | backward_elimination 0.0407, best_party 0.0402, cost_aware 0.0397, diversity_selection 0.0398, dynamic_selection 0.0813, equal_weights 0.0765, exhaustive_selection 0.0373, forward_selection 0.0379, learned_weights 0.0765, stacking 0.0898, threshold 0.0764, top_k 0.0381 | – | – |
| 4 | – | – | 0.0095 | 0.0497 | – | – | – |
| 5 | – | – | 3.3700 | 0.0834 | – | – | – |
| 6 | – | – | 0.0096 | 0.0479 | – | – | – |
| 7 | – | – | 2.5833 | – | backward_elimination 0.0824, best_party 0.0389, cost_aware 0.0382, diversity_selection 0.0787, dynamic_selection 0.0781, equal_weights 0.0772, exhaustive_selection 0.0768, forward_selection 0.0785, learned_weights 0.0781, stacking 0.0780, threshold 0.0777, top_k 0.0774 | – | – |
| 8 | – | – | 3.2490 | 0.0806 | – | – | – |
| 9 | – | – | 0.0105 | 0.0509 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
