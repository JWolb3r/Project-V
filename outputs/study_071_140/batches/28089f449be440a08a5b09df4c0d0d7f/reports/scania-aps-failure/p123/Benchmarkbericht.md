# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88238 | 0.99075 |
| 3 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91199 | 0.99256 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91199 | 0.99256 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88828 | 0.99138 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90380 | 0.99225 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90535 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 4 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90357 | 0.99231 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88332 | 0.99106 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90953 | 0.99262 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90077 | 0.99213 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.90782 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85854 | 0.98906 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88243 | 0.99094 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89604 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91704 | 0.99319 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91374 | 0.99294 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89604 | 0.99175 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 8 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.91776 | 0.99319 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.03378 | -0.00238 |
| 4 | backward_elimination | 3 | paired | -0.01259 | -0.00081 |
| 4 | best_party | 3 | paired | -0.00416 | -0.00056 |
| 4 | cost_aware | 3 | paired | -0.00416 | -0.00056 |
| 4 | diversity_selection | 3 | paired | -0.01259 | -0.00081 |
| 4 | dynamic_selection | 3 | paired | -0.02788 | -0.00175 |
| 4 | equal_weights | 3 | paired | -0.01259 | -0.00081 |
| 4 | exhaustive_selection | 3 | paired | -0.01259 | -0.00081 |
| 4 | forward_selection | 3 | paired | -0.01259 | -0.00081 |
| 4 | learned_weights | 3 | paired | -0.01236 | -0.00088 |
| 4 | stacking | 3 | paired | -0.01081 | -0.00075 |
| 4 | threshold | 3 | paired | -0.01259 | -0.00081 |
| 4 | top_k | 3 | paired | -0.01259 | -0.00081 |
| 5 | backward_elimination | 1 | paired | -0.01002 | -0.00075 |
| 5 | best_party | 1 | paired | -0.01002 | -0.00075 |
| 5 | cost_aware | 1 | paired | -0.01002 | -0.00075 |
| 5 | diversity_selection | 1 | paired | -0.01002 | -0.00075 |
| 5 | dynamic_selection | 1 | paired | -0.03451 | -0.00206 |
| 5 | equal_weights | 1 | paired | -0.02022 | -0.00125 |
| 5 | exhaustive_selection | 1 | paired | -0.01002 | -0.00075 |
| 5 | forward_selection | 1 | paired | -0.01002 | -0.00075 |
| 5 | learned_weights | 1 | paired | -0.00831 | -0.00050 |
| 5 | stacking | 1 | paired | -0.01707 | -0.00100 |
| 5 | threshold | 1 | paired | -0.02022 | -0.00125 |
| 5 | top_k | 1 | paired | -0.01002 | -0.00075 |
| 6 | – | 1 | paired | -0.05929 | -0.00406 |
| 7 | backward_elimination | 9 | paired | +0.00796 | +0.00056 |
| 7 | best_party | 9 | paired | +0.00796 | +0.00056 |
| 7 | cost_aware | 9 | paired | +0.00796 | +0.00056 |
| 7 | diversity_selection | 9 | paired | +0.00796 | +0.00056 |
| 7 | dynamic_selection | 9 | paired | -0.02737 | -0.00169 |
| 7 | equal_weights | 9 | paired | -0.01375 | -0.00087 |
| 7 | exhaustive_selection | 9 | paired | +0.00796 | +0.00056 |
| 7 | forward_selection | 9 | paired | +0.00796 | +0.00056 |
| 7 | learned_weights | 9 | paired | +0.00724 | +0.00056 |
| 7 | stacking | 9 | paired | +0.00395 | +0.00031 |
| 7 | threshold | 9 | paired | -0.01375 | -0.00087 |
| 7 | top_k | 9 | paired | +0.00796 | +0.00056 |
| 8 | – | 9 | paired | +0.00796 | +0.00056 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00797 | -0.00048 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00207 | -0.00025 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01552 | -0.00098 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00207 | -0.00025 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00488 | -0.00033 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00447 | -0.00027 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02837 | -0.00196 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01552 | -0.00098 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02992 | -0.00183 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.2368 | 0.0877 | – | – | – |
| 2 | – | – | 0.0101 | 0.0478 | – | – | – |
| 3 | – | – | 3.3613 | 0.0846 | – | – | – |
| 4 | – | – | 2.5701 | – | backward_elimination 0.0826, best_party 0.0415, cost_aware 0.0433, diversity_selection 0.0824, dynamic_selection 0.0820, equal_weights 0.0803, exhaustive_selection 0.0806, forward_selection 0.0800, learned_weights 0.0804, stacking 0.0974, threshold 0.0807, top_k 0.0798 | – | – |
| 5 | – | – | 2.5982 | – | backward_elimination 0.0407, best_party 0.0403, cost_aware 0.0388, diversity_selection 0.0385, dynamic_selection 0.0779, equal_weights 0.0756, exhaustive_selection 0.0376, forward_selection 0.0522, learned_weights 0.0776, stacking 0.0764, threshold 0.0771, top_k 0.0403 | – | – |
| 6 | – | – | 0.0097 | 0.0476 | – | – | – |
| 7 | – | – | 2.6198 | – | backward_elimination 0.0390, best_party 0.0387, cost_aware 0.0382, diversity_selection 0.0522, dynamic_selection 0.0783, equal_weights 0.0779, exhaustive_selection 0.0390, forward_selection 0.0380, learned_weights 0.0775, stacking 0.0774, threshold 0.0764, top_k 0.0380 | – | – |
| 8 | – | – | 0.0097 | 0.0517 | – | – | – |
| 9 | – | – | 3.2393 | 0.0810 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
