# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89234 | 0.99125 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90311 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89182 | 0.99100 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89182 | 0.99100 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90311 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91043 | 0.99269 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91424 | 0.99294 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90311 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90311 | 0.99213 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91664 | 0.99313 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91222 | 0.99281 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91424 | 0.99294 |
| 2 | scania-aps-failure | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90844 | 0.99244 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89270 | 0.99113 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90542 | 0.99244 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91311 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91121 | 0.99269 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91933 | 0.99325 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91311 | 0.99287 |
| 3 | scania-aps-failure | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90772 | 0.99250 |
| 4 | scania-aps-failure | xgboost | 123 | central | identity / 1 | 0.91783 | 0.99313 |
| 5 | scania-aps-failure | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90058 | 0.99181 |
| 6 | scania-aps-failure | xgboost | 42 | central | identity / 1 | 0.91615 | 0.99313 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.89825 | 0.99194 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90570 | 0.99244 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90507 | 0.99238 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.91147 | 0.99269 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90570 | 0.99244 |
| 7 | scania-aps-failure | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.90177 | 0.99187 |
| 8 | scania-aps-failure | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.87399 | 0.99000 |
| 9 | scania-aps-failure | xgboost | 456 | central | identity / 1 | 0.90979 | 0.99262 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02381 | -0.00188 |
| 2 | backward_elimination | 4 | paired | -0.01472 | -0.00100 |
| 2 | best_party | 4 | paired | -0.02602 | -0.00213 |
| 2 | cost_aware | 4 | paired | -0.02602 | -0.00213 |
| 2 | diversity_selection | 4 | paired | -0.01472 | -0.00100 |
| 2 | dynamic_selection | 4 | paired | -0.00741 | -0.00044 |
| 2 | equal_weights | 4 | paired | -0.00359 | -0.00019 |
| 2 | exhaustive_selection | 4 | paired | -0.01472 | -0.00100 |
| 2 | forward_selection | 4 | paired | -0.01472 | -0.00100 |
| 2 | learned_weights | 4 | paired | -0.00119 | +0.00000 |
| 2 | stacking | 4 | paired | -0.00562 | -0.00031 |
| 2 | threshold | 4 | paired | -0.00359 | -0.00019 |
| 2 | top_k | 4 | paired | -0.00940 | -0.00069 |
| 3 | backward_elimination | 6 | paired | -0.00843 | -0.00062 |
| 3 | best_party | 6 | paired | -0.02345 | -0.00200 |
| 3 | cost_aware | 6 | paired | -0.00843 | -0.00062 |
| 3 | diversity_selection | 6 | paired | -0.00843 | -0.00062 |
| 3 | dynamic_selection | 6 | paired | -0.01073 | -0.00069 |
| 3 | equal_weights | 6 | paired | -0.00305 | -0.00025 |
| 3 | exhaustive_selection | 6 | paired | -0.00843 | -0.00062 |
| 3 | forward_selection | 6 | paired | -0.00843 | -0.00062 |
| 3 | learned_weights | 6 | paired | -0.00495 | -0.00044 |
| 3 | stacking | 6 | paired | +0.00317 | +0.00012 |
| 3 | threshold | 6 | paired | -0.00305 | -0.00025 |
| 3 | top_k | 6 | paired | -0.00843 | -0.00062 |
| 5 | – | 4 | paired | -0.01725 | -0.00131 |
| 7 | backward_elimination | 9 | paired | -0.00802 | -0.00075 |
| 7 | best_party | 9 | paired | -0.00802 | -0.00075 |
| 7 | cost_aware | 9 | paired | -0.00802 | -0.00075 |
| 7 | diversity_selection | 9 | paired | -0.00802 | -0.00075 |
| 7 | dynamic_selection | 9 | paired | -0.01154 | -0.00069 |
| 7 | equal_weights | 9 | paired | -0.00409 | -0.00019 |
| 7 | exhaustive_selection | 9 | paired | -0.00802 | -0.00075 |
| 7 | forward_selection | 9 | paired | -0.00802 | -0.00075 |
| 7 | learned_weights | 9 | paired | -0.00473 | -0.00025 |
| 7 | stacking | 9 | paired | +0.00167 | +0.00006 |
| 7 | threshold | 9 | paired | -0.00409 | -0.00019 |
| 7 | top_k | 9 | paired | -0.00802 | -0.00075 |
| 8 | – | 9 | paired | -0.03580 | -0.00262 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01416 | -0.00117 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01916 | -0.00163 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00862 | -0.00069 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00362 | -0.00023 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00026 | -0.00004 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02562 | -0.00194 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00989 | -0.00060 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00358 | -0.00021 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01039 | -0.00079 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00358 | -0.00021 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0095 | 0.0459 | – | – | – |
| 2 | – | – | 3.2762 | – | backward_elimination 0.0679, best_party 0.0366, cost_aware 0.0656, diversity_selection 0.0811, dynamic_selection 0.1350, equal_weights 0.1095, exhaustive_selection 0.0714, forward_selection 0.0714, learned_weights 0.0987, stacking 0.0968, threshold 0.0964, top_k 0.0647 | – | – |
| 3 | – | – | 2.7537 | – | backward_elimination 0.0662, best_party 0.0332, cost_aware 0.0661, diversity_selection 0.0654, dynamic_selection 0.0985, equal_weights 0.1044, exhaustive_selection 0.0662, forward_selection 0.0657, learned_weights 0.0986, stacking 0.0984, threshold 0.0975, top_k 0.0646 | – | – |
| 4 | – | – | 4.1088 | 0.0910 | – | – | – |
| 5 | – | – | 0.0248 | 0.0887 | – | – | – |
| 6 | – | – | 4.2877 | 0.2019 | – | – | – |
| 7 | – | – | 3.2859 | – | backward_elimination 0.0338, best_party 0.0332, cost_aware 0.0332, diversity_selection 0.0328, dynamic_selection 0.0999, equal_weights 0.0975, exhaustive_selection 0.0328, forward_selection 0.0333, learned_weights 0.0973, stacking 0.0960, threshold 0.0967, top_k 0.0501 | – | – |
| 8 | – | – | 0.0087 | 0.0434 | – | – | – |
| 9 | – | – | 4.0592 | 0.1196 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
