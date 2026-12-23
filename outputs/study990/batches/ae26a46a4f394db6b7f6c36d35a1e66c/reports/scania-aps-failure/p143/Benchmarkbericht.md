# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90853 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87499 | 0.98975 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87499 | 0.98975 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90853 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85639 | 0.98950 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88342 | 0.99100 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88868 | 0.99131 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90853 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90853 | 0.99250 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90887 | 0.99238 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89320 | 0.99156 |
| 1 | scania-aps-failure | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90853 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83342 | 0.98750 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90658 | 0.99225 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90658 | 0.99225 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84027 | 0.98869 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.86712 | 0.99013 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90979 | 0.99262 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91348 | 0.99281 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89635 | 0.99169 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89762 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87448 | 0.99025 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88844 | 0.99081 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88844 | 0.99081 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89383 | 0.99162 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83912 | 0.98862 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.87048 | 0.99038 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89383 | 0.99162 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89383 | 0.99162 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88946 | 0.99119 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.91311 | 0.99287 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88708 | 0.99119 |
| 6 | scania-aps-failure | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88844 | 0.99081 |
| 7 | scania-aps-failure | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.83488 | 0.98731 |
| 8 | scania-aps-failure | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70319 | 0.98206 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.00930 | -0.00062 |
| 1 | best_party | 2 | paired | -0.04284 | -0.00338 |
| 1 | cost_aware | 2 | paired | -0.04284 | -0.00338 |
| 1 | diversity_selection | 2 | paired | -0.00930 | -0.00062 |
| 1 | dynamic_selection | 2 | paired | -0.06145 | -0.00362 |
| 1 | equal_weights | 2 | paired | -0.03442 | -0.00213 |
| 1 | exhaustive_selection | 2 | paired | -0.02916 | -0.00181 |
| 1 | forward_selection | 2 | paired | -0.00930 | -0.00062 |
| 1 | learned_weights | 2 | paired | -0.00930 | -0.00062 |
| 1 | stacking | 2 | paired | -0.00896 | -0.00075 |
| 1 | threshold | 2 | paired | -0.02464 | -0.00156 |
| 1 | top_k | 2 | paired | -0.00930 | -0.00062 |
| 3 | – | 2 | paired | -0.08442 | -0.00562 |
| 4 | backward_elimination | 9 | paired | -0.01218 | -0.00075 |
| 4 | best_party | 9 | paired | -0.00322 | -0.00038 |
| 4 | cost_aware | 9 | paired | -0.00322 | -0.00038 |
| 4 | diversity_selection | 9 | paired | -0.01218 | -0.00075 |
| 4 | dynamic_selection | 9 | paired | -0.06952 | -0.00394 |
| 4 | equal_weights | 9 | paired | -0.04267 | -0.00250 |
| 4 | exhaustive_selection | 9 | paired | -0.01218 | -0.00075 |
| 4 | forward_selection | 9 | paired | -0.01218 | -0.00075 |
| 4 | learned_weights | 9 | paired | +0.00000 | +0.00000 |
| 4 | stacking | 9 | paired | +0.00369 | +0.00019 |
| 4 | threshold | 9 | paired | -0.01344 | -0.00094 |
| 4 | top_k | 9 | paired | -0.01218 | -0.00075 |
| 6 | backward_elimination | 5 | paired | -0.04167 | -0.00288 |
| 6 | best_party | 5 | paired | -0.02771 | -0.00231 |
| 6 | cost_aware | 5 | paired | -0.02771 | -0.00231 |
| 6 | diversity_selection | 5 | paired | -0.02233 | -0.00150 |
| 6 | dynamic_selection | 5 | paired | -0.07704 | -0.00450 |
| 6 | equal_weights | 5 | paired | -0.04567 | -0.00275 |
| 6 | exhaustive_selection | 5 | paired | -0.02233 | -0.00150 |
| 6 | forward_selection | 5 | paired | -0.02233 | -0.00150 |
| 6 | learned_weights | 5 | paired | -0.02670 | -0.00194 |
| 6 | stacking | 5 | paired | -0.00305 | -0.00025 |
| 6 | threshold | 5 | paired | -0.02908 | -0.00194 |
| 6 | top_k | 5 | paired | -0.02771 | -0.00231 |
| 7 | – | 9 | paired | -0.07491 | -0.00531 |
| 8 | – | 5 | paired | -0.21297 | -0.01106 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04092 | -0.00246 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01200 | -0.00085 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01460 | -0.00096 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01460 | -0.00096 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02105 | -0.00142 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02122 | -0.00135 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06934 | -0.00402 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02239 | -0.00148 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01640 | -0.00123 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02459 | -0.00202 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02459 | -0.00202 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12410 | -0.00733 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00278 | -0.00027 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2220 | – | backward_elimination 0.2863, best_party 0.0528, cost_aware 0.0513, diversity_selection 0.2859, dynamic_selection 0.2791, equal_weights 0.3476, exhaustive_selection 0.1627, forward_selection 0.1596, learned_weights 0.2977, stacking 0.2625, threshold 0.2139, top_k 0.1708 | 22343680 | – |
| 2 | – | – | 6.9322 | 0.3509 | – | – | – |
| 3 | – | – | 0.0454 | 0.1561 | – | 2932736 | – |
| 4 | – | – | 7.1813 | – | backward_elimination 0.1388, best_party 0.0757, cost_aware 0.0736, diversity_selection 0.1430, dynamic_selection 0.2750, equal_weights 0.3005, exhaustive_selection 0.1202, forward_selection 0.1074, learned_weights 0.2399, stacking 0.2937, threshold 0.1726, top_k 0.1015 | 22163456 | – |
| 5 | – | – | 7.2963 | 0.2090 | – | – | – |
| 6 | – | – | 7.0661 | – | backward_elimination 0.2203, best_party 0.0753, cost_aware 0.0722, diversity_selection 0.1477, dynamic_selection 0.3514, equal_weights 0.2712, exhaustive_selection 0.1003, forward_selection 0.1022, learned_weights 0.2722, stacking 0.2731, threshold 0.2301, top_k 0.0543 | 24494080 | – |
| 7 | – | – | 0.0567 | 0.0915 | – | 2809856 | – |
| 8 | – | – | 0.0475 | 0.1487 | – | 4460544 | – |
| 9 | – | – | 6.4545 | 0.2157 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
