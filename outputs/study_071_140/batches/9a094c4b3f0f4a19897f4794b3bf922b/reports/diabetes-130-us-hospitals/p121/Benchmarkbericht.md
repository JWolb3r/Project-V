# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31519 | 0.56660 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35317 | 0.58167 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38946 | 0.58798 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.41150 | 0.59219 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 1 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39353 | 0.58862 |
| 2 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31126 | 0.55520 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32250 | 0.55686 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30867 | 0.56766 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35113 | 0.58185 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35334 | 0.58289 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39988 | 0.58914 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35113 | 0.58185 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.37501 | 0.58195 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33401 | 0.56402 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30858 | 0.56690 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35105 | 0.58136 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38678 | 0.58664 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.40182 | 0.59030 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 6 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39403 | 0.58511 |
| 7 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 8 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 9 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.00199 | -0.00015 |
| 1 | best_party | 7 | paired | -0.00199 | -0.00015 |
| 1 | cost_aware | 7 | paired | -0.00199 | -0.00015 |
| 1 | diversity_selection | 7 | paired | -0.00199 | -0.00015 |
| 1 | dynamic_selection | 7 | paired | -0.08033 | -0.02217 |
| 1 | equal_weights | 7 | paired | -0.04236 | -0.00710 |
| 1 | exhaustive_selection | 7 | paired | -0.00199 | -0.00015 |
| 1 | forward_selection | 7 | paired | -0.00199 | -0.00015 |
| 1 | learned_weights | 7 | paired | -0.00607 | -0.00078 |
| 1 | stacking | 7 | paired | +0.01597 | +0.00343 |
| 1 | threshold | 7 | paired | -0.00199 | -0.00015 |
| 1 | top_k | 7 | paired | -0.00199 | -0.00015 |
| 2 | – | 9 | paired | -0.08475 | -0.03499 |
| 3 | – | 7 | paired | -0.07303 | -0.03190 |
| 4 | backward_elimination | 8 | paired | -0.01875 | -0.01035 |
| 4 | best_party | 8 | paired | -0.01875 | -0.01035 |
| 4 | cost_aware | 8 | paired | -0.01875 | -0.01035 |
| 4 | diversity_selection | 8 | paired | -0.01875 | -0.01035 |
| 4 | dynamic_selection | 8 | paired | -0.08509 | -0.02463 |
| 4 | equal_weights | 8 | paired | -0.04262 | -0.01044 |
| 4 | exhaustive_selection | 8 | paired | -0.01875 | -0.01035 |
| 4 | forward_selection | 8 | paired | -0.01875 | -0.01035 |
| 4 | learned_weights | 8 | paired | -0.04041 | -0.00941 |
| 4 | stacking | 8 | paired | +0.00613 | -0.00315 |
| 4 | threshold | 8 | paired | -0.04262 | -0.01044 |
| 4 | top_k | 8 | paired | -0.01875 | -0.01035 |
| 5 | – | 8 | paired | -0.05974 | -0.02828 |
| 6 | backward_elimination | 9 | paired | -0.00198 | -0.00508 |
| 6 | best_party | 9 | paired | -0.00198 | -0.00508 |
| 6 | cost_aware | 9 | paired | -0.00198 | -0.00508 |
| 6 | diversity_selection | 9 | paired | -0.00198 | -0.00508 |
| 6 | dynamic_selection | 9 | paired | -0.08743 | -0.02330 |
| 6 | equal_weights | 9 | paired | -0.04496 | -0.00883 |
| 6 | exhaustive_selection | 9 | paired | -0.00198 | -0.00508 |
| 6 | forward_selection | 9 | paired | -0.00198 | -0.00508 |
| 6 | learned_weights | 9 | paired | -0.00923 | -0.00355 |
| 6 | stacking | 9 | paired | +0.00581 | +0.00010 |
| 6 | threshold | 9 | paired | -0.00198 | -0.00508 |
| 6 | top_k | 9 | paired | -0.00198 | -0.00508 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04331 | -0.00879 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01857 | -0.00458 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01553 | -0.00522 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07251 | -0.03173 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08429 | -0.02336 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00930 | +0.00012 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00757 | -0.00519 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.1370 | – | backward_elimination 0.2353, best_party 0.1850, cost_aware 0.1931, diversity_selection 0.1855, dynamic_selection 0.3972, equal_weights 0.4016, exhaustive_selection 0.1947, forward_selection 0.1930, learned_weights 0.3852, stacking 0.4047, threshold 0.2089, top_k 0.2129 | – | – |
| 2 | – | – | 0.0130 | 0.2165 | – | – | – |
| 3 | – | – | 0.0295 | 0.2244 | – | – | – |
| 4 | – | – | 11.9853 | – | backward_elimination 0.2077, best_party 0.1953, cost_aware 0.1954, diversity_selection 0.2143, dynamic_selection 0.3903, equal_weights 0.3811, exhaustive_selection 0.1976, forward_selection 0.1970, learned_weights 0.3778, stacking 0.3895, threshold 0.3843, top_k 0.2004 | – | – |
| 5 | – | – | 0.0149 | 0.2331 | – | – | – |
| 6 | – | – | 11.4313 | – | backward_elimination 0.1834, best_party 0.2071, cost_aware 0.1945, diversity_selection 0.2021, dynamic_selection 0.3932, equal_weights 0.3903, exhaustive_selection 0.1937, forward_selection 0.1908, learned_weights 0.4091, stacking 0.3753, threshold 0.1883, top_k 0.1965 | – | – |
| 7 | – | – | 11.0890 | 0.2784 | – | – | – |
| 8 | – | – | 11.6643 | 0.3224 | – | – | – |
| 9 | – | – | 14.7637 | 0.7904 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
