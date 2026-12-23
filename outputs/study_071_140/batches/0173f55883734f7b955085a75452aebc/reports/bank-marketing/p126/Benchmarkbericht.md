# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55541 | 0.88975 |
| 1 | bank-marketing | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59777 | 0.89251 |
| 1 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 1 | bank-marketing | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59764 | 0.89240 |
| 1 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.63063 | 0.89262 |
| 1 | bank-marketing | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.59777 | 0.89251 |
| 1 | bank-marketing | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61291 | 0.89196 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61559 | 0.88632 |
| 4 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 5 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 6 | bank-marketing | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55184 | 0.88964 |
| 7 | bank-marketing | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58323 | 0.89052 |
| 7 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 7 | bank-marketing | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58323 | 0.89052 |
| 7 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.62226 | 0.89174 |
| 7 | bank-marketing | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58323 | 0.89052 |
| 7 | bank-marketing | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60197 | 0.89085 |
| 8 | bank-marketing | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55314 | 0.89030 |
| 8 | bank-marketing | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58793 | 0.89207 |
| 8 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 8 | bank-marketing | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58793 | 0.89207 |
| 8 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61964 | 0.89163 |
| 8 | bank-marketing | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.58793 | 0.89207 |
| 8 | bank-marketing | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60359 | 0.89130 |
| 9 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.03154 | -0.00243 |
| 1 | best_party | 9 | paired | -0.03154 | -0.00243 |
| 1 | cost_aware | 9 | paired | -0.03154 | -0.00243 |
| 1 | diversity_selection | 9 | paired | -0.03154 | -0.00243 |
| 1 | dynamic_selection | 9 | paired | -0.08904 | -0.00464 |
| 1 | equal_weights | 9 | paired | -0.04668 | -0.00188 |
| 1 | exhaustive_selection | 9 | paired | -0.03154 | -0.00243 |
| 1 | forward_selection | 9 | paired | -0.03154 | -0.00243 |
| 1 | learned_weights | 9 | paired | -0.04680 | -0.00199 |
| 1 | stacking | 9 | paired | -0.01381 | -0.00177 |
| 1 | threshold | 9 | paired | -0.04668 | -0.00188 |
| 1 | top_k | 9 | paired | -0.03154 | -0.00243 |
| 2 | – | 5 | paired | -0.02429 | +0.00044 |
| 3 | – | 9 | paired | -0.02886 | -0.00807 |
| 6 | – | 4 | paired | -0.04319 | -0.00276 |
| 7 | backward_elimination | 4 | paired | -0.04319 | -0.00276 |
| 7 | best_party | 4 | paired | -0.04319 | -0.00276 |
| 7 | cost_aware | 4 | paired | -0.04319 | -0.00276 |
| 7 | diversity_selection | 4 | paired | -0.04319 | -0.00276 |
| 7 | dynamic_selection | 4 | paired | -0.09332 | -0.00398 |
| 7 | equal_weights | 4 | paired | -0.06193 | -0.00310 |
| 7 | exhaustive_selection | 4 | paired | -0.04319 | -0.00276 |
| 7 | forward_selection | 4 | paired | -0.04319 | -0.00276 |
| 7 | learned_weights | 4 | paired | -0.06193 | -0.00310 |
| 7 | stacking | 4 | paired | -0.02290 | -0.00188 |
| 7 | threshold | 4 | paired | -0.06193 | -0.00310 |
| 7 | top_k | 4 | paired | -0.04319 | -0.00276 |
| 8 | backward_elimination | 5 | paired | -0.02429 | +0.00044 |
| 8 | best_party | 5 | paired | -0.02429 | +0.00044 |
| 8 | cost_aware | 5 | paired | -0.02429 | +0.00044 |
| 8 | diversity_selection | 5 | paired | -0.02429 | +0.00044 |
| 8 | dynamic_selection | 5 | paired | -0.07474 | -0.00055 |
| 8 | equal_weights | 5 | paired | -0.03995 | +0.00122 |
| 8 | exhaustive_selection | 5 | paired | -0.02429 | +0.00044 |
| 8 | forward_selection | 5 | paired | -0.02429 | +0.00044 |
| 8 | learned_weights | 5 | paired | -0.03995 | +0.00122 |
| 8 | stacking | 5 | paired | -0.00824 | +0.00077 |
| 8 | threshold | 5 | paired | -0.03995 | +0.00122 |
| 8 | top_k | 5 | paired | -0.02429 | +0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01499 | -0.00096 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03211 | -0.00346 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04952 | -0.00125 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04956 | -0.00129 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04952 | -0.00125 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08570 | -0.00306 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03301 | -0.00159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2524 | – | backward_elimination 0.0185, best_party 0.0182, cost_aware 0.0170, diversity_selection 0.0162, dynamic_selection 0.0351, equal_weights 0.0338, exhaustive_selection 0.0161, forward_selection 0.0163, learned_weights 0.0327, stacking 0.0337, threshold 0.0332, top_k 0.0168 | – | – |
| 2 | – | – | 0.0041 | 0.0215 | – | – | – |
| 3 | – | – | 0.0043 | 0.0230 | – | – | – |
| 4 | – | – | 0.2811 | 0.0281 | – | – | – |
| 5 | – | – | 0.3155 | 0.0295 | – | – | – |
| 6 | – | – | 0.0041 | 0.0229 | – | – | – |
| 7 | – | – | 0.2605 | – | backward_elimination 0.0188, best_party 0.0185, cost_aware 0.0184, diversity_selection 0.0181, dynamic_selection 0.0341, equal_weights 0.0339, exhaustive_selection 0.0181, forward_selection 0.0187, learned_weights 0.0337, stacking 0.0329, threshold 0.0332, top_k 0.0204 | – | – |
| 8 | – | – | 0.2660 | – | backward_elimination 0.0173, best_party 0.0165, cost_aware 0.0173, diversity_selection 0.0167, dynamic_selection 0.0356, equal_weights 0.0339, exhaustive_selection 0.0164, forward_selection 0.0168, learned_weights 0.0325, stacking 0.0326, threshold 0.0324, top_k 0.0163 | – | – |
| 9 | – | – | 0.2747 | 0.0283 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
