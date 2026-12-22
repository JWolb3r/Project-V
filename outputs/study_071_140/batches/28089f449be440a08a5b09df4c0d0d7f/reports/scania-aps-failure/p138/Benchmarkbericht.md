# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89270 | 0.99113 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90542 | 0.99244 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91311 | 0.99287 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91121 | 0.99269 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91933 | 0.99325 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91311 | 0.99287 |
| 2 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90311 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89182 | 0.99100 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89182 | 0.99100 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90311 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91043 | 0.99269 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91424 | 0.99294 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90311 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90311 | 0.99213 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91664 | 0.99313 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91222 | 0.99281 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91424 | 0.99294 |
| 3 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90844 | 0.99244 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89825 | 0.99194 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90570 | 0.99244 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90507 | 0.99238 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.91147 | 0.99269 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90570 | 0.99244 |
| 4 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90177 | 0.99187 |
| 5 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 6 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.90058 | 0.99181 |
| 7 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |
| 8 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.89234 | 0.99125 |
| 9 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.87399 | 0.99000 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.00843 | -0.00062 |
| 2 | best_party | 5 | paired | -0.02345 | -0.00200 |
| 2 | cost_aware | 5 | paired | -0.00843 | -0.00062 |
| 2 | diversity_selection | 5 | paired | -0.00843 | -0.00062 |
| 2 | dynamic_selection | 5 | paired | -0.01073 | -0.00069 |
| 2 | equal_weights | 5 | paired | -0.00305 | -0.00025 |
| 2 | exhaustive_selection | 5 | paired | -0.00843 | -0.00062 |
| 2 | forward_selection | 5 | paired | -0.00843 | -0.00062 |
| 2 | learned_weights | 5 | paired | -0.00495 | -0.00044 |
| 2 | stacking | 5 | paired | +0.00317 | +0.00012 |
| 2 | threshold | 5 | paired | -0.00305 | -0.00025 |
| 2 | top_k | 5 | paired | -0.00843 | -0.00062 |
| 3 | backward_elimination | 1 | paired | -0.01472 | -0.00100 |
| 3 | best_party | 1 | paired | -0.02602 | -0.00213 |
| 3 | cost_aware | 1 | paired | -0.02602 | -0.00213 |
| 3 | diversity_selection | 1 | paired | -0.01472 | -0.00100 |
| 3 | dynamic_selection | 1 | paired | -0.00741 | -0.00044 |
| 3 | equal_weights | 1 | paired | -0.00359 | -0.00019 |
| 3 | exhaustive_selection | 1 | paired | -0.01472 | -0.00100 |
| 3 | forward_selection | 1 | paired | -0.01472 | -0.00100 |
| 3 | learned_weights | 1 | paired | -0.00119 | +0.00000 |
| 3 | stacking | 1 | paired | -0.00562 | -0.00031 |
| 3 | threshold | 1 | paired | -0.00359 | -0.00019 |
| 3 | top_k | 1 | paired | -0.00940 | -0.00069 |
| 4 | backward_elimination | 7 | paired | -0.00802 | -0.00075 |
| 4 | best_party | 7 | paired | -0.00802 | -0.00075 |
| 4 | cost_aware | 7 | paired | -0.00802 | -0.00075 |
| 4 | diversity_selection | 7 | paired | -0.00802 | -0.00075 |
| 4 | dynamic_selection | 7 | paired | -0.01154 | -0.00069 |
| 4 | equal_weights | 7 | paired | -0.00409 | -0.00019 |
| 4 | exhaustive_selection | 7 | paired | -0.00802 | -0.00075 |
| 4 | forward_selection | 7 | paired | -0.00802 | -0.00075 |
| 4 | learned_weights | 7 | paired | -0.00473 | -0.00025 |
| 4 | stacking | 7 | paired | +0.00167 | +0.00006 |
| 4 | threshold | 7 | paired | -0.00409 | -0.00019 |
| 4 | top_k | 7 | paired | -0.00802 | -0.00075 |
| 6 | – | 1 | paired | -0.01725 | -0.00131 |
| 8 | – | 5 | paired | -0.02381 | -0.00188 |
| 9 | – | 7 | paired | -0.03580 | -0.00262 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01916 | -0.00163 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.02562 | -0.00194 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00989 | -0.00060 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00358 | -0.00021 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01416 | -0.00117 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00026 | -0.00004 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00362 | -0.00023 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00862 | -0.00069 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.00358 | -0.00021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.1129 | 0.0905 | – | – | – |
| 2 | – | – | 2.7427 | – | backward_elimination 0.0731, best_party 0.0415, cost_aware 0.0791, diversity_selection 0.0807, dynamic_selection 0.1101, equal_weights 0.1082, exhaustive_selection 0.0730, forward_selection 0.0666, learned_weights 0.0986, stacking 0.0974, threshold 0.0990, top_k 0.0659 | – | – |
| 3 | – | – | 3.2915 | – | backward_elimination 0.0653, best_party 0.0328, cost_aware 0.0325, diversity_selection 0.0638, dynamic_selection 0.1059, equal_weights 0.0986, exhaustive_selection 0.0651, forward_selection 0.0657, learned_weights 0.0977, stacking 0.0969, threshold 0.0949, top_k 0.0644 | – | – |
| 4 | – | – | 3.2282 | – | backward_elimination 0.0334, best_party 0.0331, cost_aware 0.0327, diversity_selection 0.0332, dynamic_selection 0.1024, equal_weights 0.0995, exhaustive_selection 0.0327, forward_selection 0.0332, learned_weights 0.0967, stacking 0.0956, threshold 0.0961, top_k 0.0333 | – | – |
| 5 | – | – | 4.4213 | 0.1658 | – | – | – |
| 6 | – | – | 0.0224 | 0.0774 | – | – | – |
| 7 | – | – | 4.1005 | 0.1128 | – | – | – |
| 8 | – | – | 0.0097 | 0.0439 | – | – | – |
| 9 | – | – | 0.0087 | 0.0436 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
