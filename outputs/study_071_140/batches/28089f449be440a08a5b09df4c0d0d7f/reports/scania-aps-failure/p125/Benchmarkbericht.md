# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89909 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89909 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89909 | 0.99175 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91027 | 0.99275 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91513 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91388 | 0.99300 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91601 | 0.99306 |
| 4 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89950 | 0.99200 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90682 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90826 | 0.99250 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90764 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90682 | 0.99244 |
| 5 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90975 | 0.99244 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91058 | 0.99262 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91058 | 0.99262 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90478 | 0.99238 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91704 | 0.99319 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.90570 | 0.99244 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 6 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91502 | 0.99306 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88309 | 0.99075 |
| 8 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.91058 | 0.99262 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01706 | -0.00138 |
| 3 | backward_elimination | 4 | paired | -0.00015 | -0.00006 |
| 3 | best_party | 4 | paired | -0.01706 | -0.00138 |
| 3 | cost_aware | 4 | paired | -0.01706 | -0.00138 |
| 3 | diversity_selection | 4 | paired | -0.00015 | -0.00006 |
| 3 | dynamic_selection | 4 | paired | -0.00588 | -0.00038 |
| 3 | equal_weights | 4 | paired | -0.00015 | -0.00006 |
| 3 | exhaustive_selection | 4 | paired | -0.00015 | -0.00006 |
| 3 | forward_selection | 4 | paired | -0.00015 | -0.00006 |
| 3 | learned_weights | 4 | paired | -0.00103 | -0.00013 |
| 3 | stacking | 4 | paired | -0.00228 | -0.00013 |
| 3 | threshold | 4 | paired | -0.00015 | -0.00006 |
| 3 | top_k | 4 | paired | -0.00015 | -0.00006 |
| 5 | backward_elimination | 9 | paired | -0.00005 | -0.00019 |
| 5 | best_party | 9 | paired | -0.00005 | -0.00019 |
| 5 | cost_aware | 9 | paired | -0.00005 | -0.00019 |
| 5 | diversity_selection | 9 | paired | -0.00005 | -0.00019 |
| 5 | dynamic_selection | 9 | paired | -0.01030 | -0.00062 |
| 5 | equal_weights | 9 | paired | -0.00298 | -0.00019 |
| 5 | exhaustive_selection | 9 | paired | -0.00005 | -0.00019 |
| 5 | forward_selection | 9 | paired | -0.00005 | -0.00019 |
| 5 | learned_weights | 9 | paired | -0.00153 | -0.00012 |
| 5 | stacking | 9 | paired | -0.00216 | -0.00019 |
| 5 | threshold | 9 | paired | -0.00298 | -0.00019 |
| 5 | top_k | 9 | paired | -0.00005 | -0.00019 |
| 6 | backward_elimination | 1 | paired | -0.00281 | -0.00006 |
| 6 | best_party | 1 | paired | -0.00725 | -0.00050 |
| 6 | cost_aware | 1 | paired | -0.00725 | -0.00050 |
| 6 | diversity_selection | 1 | paired | -0.00281 | -0.00006 |
| 6 | dynamic_selection | 1 | paired | -0.01305 | -0.00075 |
| 6 | equal_weights | 1 | paired | -0.00281 | -0.00006 |
| 6 | exhaustive_selection | 1 | paired | -0.00281 | -0.00006 |
| 6 | forward_selection | 1 | paired | -0.00281 | -0.00006 |
| 6 | learned_weights | 1 | paired | -0.00080 | +0.00006 |
| 6 | stacking | 1 | paired | -0.01213 | -0.00069 |
| 6 | threshold | 1 | paired | -0.00281 | -0.00006 |
| 6 | top_k | 1 | paired | -0.00281 | -0.00006 |
| 7 | – | 9 | paired | -0.02670 | -0.00187 |
| 8 | – | 1 | paired | -0.00725 | -0.00050 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | -0.00069 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00100 | -0.00010 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00100 | -0.00010 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01701 | -0.00125 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | -0.00058 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00100 | -0.00010 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00812 | -0.00069 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00100 | -0.00010 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00100 | -0.00010 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00112 | -0.00006 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00552 | -0.00033 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00010 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00198 | -0.00010 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.1643 | 0.0828 | – | – | – |
| 2 | – | – | 0.0097 | 0.0474 | – | – | – |
| 3 | – | – | 2.5371 | – | backward_elimination 0.1307, best_party 0.0443, cost_aware 0.0438, diversity_selection 0.0877, dynamic_selection 0.0901, equal_weights 0.0834, exhaustive_selection 0.0796, forward_selection 0.0797, learned_weights 0.0793, stacking 0.0955, threshold 0.0797, top_k 0.0794 | – | – |
| 4 | – | – | 3.3334 | 0.0837 | – | – | – |
| 5 | – | – | 2.7442 | – | backward_elimination 0.0415, best_party 0.0399, cost_aware 0.0401, diversity_selection 0.0392, dynamic_selection 0.0787, equal_weights 0.0787, exhaustive_selection 0.0545, forward_selection 0.0391, learned_weights 0.0773, stacking 0.0779, threshold 0.0780, top_k 0.0390 | – | – |
| 6 | – | – | 2.4662 | – | backward_elimination 0.0762, best_party 0.0383, cost_aware 0.0402, diversity_selection 0.0930, dynamic_selection 0.0783, equal_weights 0.0781, exhaustive_selection 0.0762, forward_selection 0.0763, learned_weights 0.0759, stacking 0.0772, threshold 0.0758, top_k 0.0920 | – | – |
| 7 | – | – | 0.0127 | 0.0597 | – | – | – |
| 8 | – | – | 0.0096 | 0.0465 | – | – | – |
| 9 | – | – | 3.2220 | 0.0837 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
