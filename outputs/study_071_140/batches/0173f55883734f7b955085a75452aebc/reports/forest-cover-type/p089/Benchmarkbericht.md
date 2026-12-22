# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 2 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60806 | 0.77381 |
| 2 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.27665 | 0.66997 |
| 2 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74476 | 0.79677 |
| 2 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 2 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 3 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57396 | 0.78281 |
| 4 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26708 | 0.67987 |
| 4 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75870 | 0.81594 |
| 4 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 4 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69200 | 0.80044 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68384 | 0.77074 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56274 | 0.76458 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26999 | 0.67188 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73185 | 0.79446 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64832 | 0.76758 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00201 | -0.01756 |
| 2 | backward_elimination | 8 | paired | +0.03122 | -0.00773 |
| 2 | best_party | 8 | paired | +0.03122 | -0.00773 |
| 2 | cost_aware | 8 | paired | +0.03122 | -0.00773 |
| 2 | diversity_selection | 8 | paired | +0.03122 | -0.00773 |
| 2 | dynamic_selection | 8 | paired | -0.04456 | -0.00466 |
| 2 | equal_weights | 8 | paired | -0.37597 | -0.10849 |
| 2 | exhaustive_selection | 8 | paired | +0.03122 | -0.00773 |
| 2 | forward_selection | 8 | paired | +0.03122 | -0.00773 |
| 2 | learned_weights | 8 | paired | +0.03122 | -0.00773 |
| 2 | stacking | 8 | paired | +0.09214 | +0.01830 |
| 2 | threshold | 8 | paired | +0.03122 | -0.00773 |
| 2 | top_k | 8 | paired | +0.03122 | -0.00773 |
| 3 | – | 6 | paired | +0.04151 | +0.01799 |
| 4 | backward_elimination | 6 | paired | +0.04151 | +0.01799 |
| 4 | best_party | 6 | paired | +0.04151 | +0.01799 |
| 4 | cost_aware | 6 | paired | +0.04151 | +0.01799 |
| 4 | diversity_selection | 6 | paired | +0.04151 | +0.01799 |
| 4 | dynamic_selection | 6 | paired | -0.07652 | +0.00036 |
| 4 | equal_weights | 6 | paired | -0.38341 | -0.10258 |
| 4 | exhaustive_selection | 6 | paired | +0.04151 | +0.01799 |
| 4 | forward_selection | 6 | paired | +0.04151 | +0.01799 |
| 4 | learned_weights | 6 | paired | +0.04151 | +0.01799 |
| 4 | stacking | 6 | paired | +0.10821 | +0.03349 |
| 4 | threshold | 6 | paired | +0.04151 | +0.01799 |
| 4 | top_k | 6 | paired | +0.04151 | +0.01799 |
| 7 | – | 8 | paired | +0.03122 | -0.00773 |
| 9 | backward_elimination | 5 | paired | -0.00201 | -0.01756 |
| 9 | best_party | 5 | paired | -0.00201 | -0.01756 |
| 9 | cost_aware | 5 | paired | -0.00201 | -0.01756 |
| 9 | diversity_selection | 5 | paired | -0.00201 | -0.01756 |
| 9 | dynamic_selection | 5 | paired | -0.08760 | -0.02057 |
| 9 | equal_weights | 5 | paired | -0.38035 | -0.11327 |
| 9 | exhaustive_selection | 5 | paired | -0.00201 | -0.01756 |
| 9 | forward_selection | 5 | paired | -0.00201 | -0.01756 |
| 9 | learned_weights | 5 | paired | -0.00201 | -0.01756 |
| 9 | stacking | 5 | paired | +0.08151 | +0.00932 |
| 9 | threshold | 5 | paired | -0.00201 | -0.01756 |
| 9 | top_k | 5 | paired | -0.00201 | -0.01756 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37991 | -0.10811 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06956 | -0.00829 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.09395 | +0.02037 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1418 | 1.1896 | – | – | – |
| 2 | – | – | 74.3730 | – | backward_elimination 0.9870, best_party 1.0021, cost_aware 0.9902, diversity_selection 1.0600, dynamic_selection 4.8845, equal_weights 4.4160, exhaustive_selection 0.9681, forward_selection 0.9760, learned_weights 4.1262, stacking 4.3500, threshold 1.0578, top_k 1.0324 | – | – |
| 3 | – | – | 0.1865 | 1.3639 | – | – | – |
| 4 | – | – | 74.1147 | – | backward_elimination 1.1274, best_party 1.0730, cost_aware 1.0551, diversity_selection 1.0698, dynamic_selection 3.3753, equal_weights 3.4296, exhaustive_selection 1.0610, forward_selection 1.0549, learned_weights 3.7077, stacking 4.2748, threshold 1.2595, top_k 1.0982 | – | – |
| 5 | – | – | 31.2582 | 1.0686 | – | – | – |
| 6 | – | – | 34.0502 | 1.4180 | – | – | – |
| 7 | – | – | 0.1174 | 1.1802 | – | – | – |
| 8 | – | – | 28.6562 | 1.0433 | – | – | – |
| 9 | – | – | 70.8450 | – | backward_elimination 0.9237, best_party 0.9513, cost_aware 1.0490, diversity_selection 1.0717, dynamic_selection 3.9771, equal_weights 3.5359, exhaustive_selection 0.9679, forward_selection 0.9541, learned_weights 3.4192, stacking 3.5186, threshold 1.0484, top_k 1.0787 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
