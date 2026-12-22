# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.30939 | 0.56744 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35413 | 0.58146 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35413 | 0.58146 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40283 | 0.59247 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35413 | 0.58146 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37278 | 0.57588 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34514 | 0.56200 |
| 4 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35165 | 0.56577 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.30816 | 0.56493 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35094 | 0.58074 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35106 | 0.58069 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40057 | 0.58818 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35094 | 0.58074 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37178 | 0.57775 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31806 | 0.56909 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35662 | 0.58520 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37588 | 0.58830 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.40860 | 0.59195 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35662 | 0.58520 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38506 | 0.58461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02374 | -0.01101 |
| 2 | backward_elimination | 8 | paired | -0.02323 | -0.01431 |
| 2 | best_party | 8 | paired | -0.02323 | -0.01431 |
| 2 | cost_aware | 8 | paired | -0.02323 | -0.01431 |
| 2 | diversity_selection | 8 | paired | -0.02323 | -0.01431 |
| 2 | dynamic_selection | 8 | paired | -0.08662 | -0.02275 |
| 2 | equal_weights | 8 | paired | -0.04189 | -0.00874 |
| 2 | exhaustive_selection | 8 | paired | -0.02323 | -0.01431 |
| 2 | forward_selection | 8 | paired | -0.02323 | -0.01431 |
| 2 | learned_weights | 8 | paired | -0.04188 | -0.00874 |
| 2 | stacking | 8 | paired | +0.00681 | +0.00227 |
| 2 | threshold | 8 | paired | -0.04189 | -0.00874 |
| 2 | top_k | 8 | paired | -0.02323 | -0.01431 |
| 3 | – | 6 | paired | -0.04861 | -0.03030 |
| 4 | – | 8 | paired | -0.04437 | -0.02443 |
| 7 | backward_elimination | 5 | paired | -0.02374 | -0.01101 |
| 7 | best_party | 5 | paired | -0.02374 | -0.01101 |
| 7 | cost_aware | 5 | paired | -0.02374 | -0.01101 |
| 7 | diversity_selection | 5 | paired | -0.02374 | -0.01101 |
| 7 | dynamic_selection | 5 | paired | -0.08737 | -0.02383 |
| 7 | equal_weights | 5 | paired | -0.04459 | -0.00803 |
| 7 | exhaustive_selection | 5 | paired | -0.02374 | -0.01101 |
| 7 | forward_selection | 5 | paired | -0.02374 | -0.01101 |
| 7 | learned_weights | 5 | paired | -0.04446 | -0.00807 |
| 7 | stacking | 5 | paired | +0.00504 | -0.00059 |
| 7 | threshold | 5 | paired | -0.04459 | -0.00803 |
| 7 | top_k | 5 | paired | -0.02374 | -0.01101 |
| 9 | backward_elimination | 6 | paired | -0.00870 | -0.00769 |
| 9 | best_party | 6 | paired | -0.00870 | -0.00769 |
| 9 | cost_aware | 6 | paired | -0.00870 | -0.00769 |
| 9 | diversity_selection | 6 | paired | -0.00870 | -0.00769 |
| 9 | dynamic_selection | 6 | paired | -0.07570 | -0.02320 |
| 9 | equal_weights | 6 | paired | -0.03714 | -0.00709 |
| 9 | exhaustive_selection | 6 | paired | -0.00870 | -0.00769 |
| 9 | forward_selection | 6 | paired | -0.00870 | -0.00769 |
| 9 | learned_weights | 6 | paired | -0.01787 | -0.00399 |
| 9 | stacking | 6 | paired | +0.01484 | -0.00034 |
| 9 | threshold | 6 | paired | -0.03714 | -0.00709 |
| 9 | top_k | 6 | paired | -0.00870 | -0.00769 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03474 | -0.00693 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08323 | -0.02326 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00890 | +0.00045 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04120 | -0.00795 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04120 | -0.00795 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01856 | -0.01100 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03891 | -0.02191 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0227 | 0.2129 | – | – | – |
| 2 | – | – | 11.2119 | – | backward_elimination 0.1518, best_party 0.1526, cost_aware 0.1519, diversity_selection 0.1751, dynamic_selection 0.3082, equal_weights 0.2891, exhaustive_selection 0.1540, forward_selection 0.1570, learned_weights 0.2886, stacking 0.2963, threshold 0.3016, top_k 0.1489 | – | – |
| 3 | – | – | 0.0130 | 0.1830 | – | – | – |
| 4 | – | – | 0.0113 | 0.1546 | – | – | – |
| 5 | – | – | 10.9398 | 0.3077 | – | – | – |
| 6 | – | – | 11.7224 | 0.3025 | – | – | – |
| 7 | – | – | 10.8771 | – | backward_elimination 0.1554, best_party 0.1530, cost_aware 0.1639, diversity_selection 0.1706, dynamic_selection 0.2754, equal_weights 0.3021, exhaustive_selection 0.1517, forward_selection 0.1502, learned_weights 0.2775, stacking 0.2831, threshold 0.2815, top_k 0.1626 | – | – |
| 8 | – | – | 12.8987 | 0.4248 | – | – | – |
| 9 | – | – | 11.7454 | – | backward_elimination 0.1391, best_party 0.1384, cost_aware 0.1369, diversity_selection 0.1410, dynamic_selection 0.2945, equal_weights 0.2954, exhaustive_selection 0.1347, forward_selection 0.1620, learned_weights 0.2962, stacking 0.2824, threshold 0.3046, top_k 0.1452 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
