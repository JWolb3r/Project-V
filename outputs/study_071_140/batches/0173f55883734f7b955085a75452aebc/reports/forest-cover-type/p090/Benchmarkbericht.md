# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57396 | 0.78281 |
| 2 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26708 | 0.67987 |
| 2 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.75870 | 0.81594 |
| 2 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 2 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69200 | 0.80044 |
| 3 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 4 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.60806 | 0.77381 |
| 4 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27665 | 0.66997 |
| 4 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.74476 | 0.79677 |
| 4 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 4 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68384 | 0.77074 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.56274 | 0.76458 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.26999 | 0.67188 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.73185 | 0.79446 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64832 | 0.76758 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.04151 | +0.01799 |
| 2 | backward_elimination | 6 | paired | +0.04151 | +0.01799 |
| 2 | best_party | 6 | paired | +0.04151 | +0.01799 |
| 2 | cost_aware | 6 | paired | +0.04151 | +0.01799 |
| 2 | diversity_selection | 6 | paired | +0.04151 | +0.01799 |
| 2 | dynamic_selection | 6 | paired | -0.07652 | +0.00036 |
| 2 | equal_weights | 6 | paired | -0.38341 | -0.10258 |
| 2 | exhaustive_selection | 6 | paired | +0.04151 | +0.01799 |
| 2 | forward_selection | 6 | paired | +0.04151 | +0.01799 |
| 2 | learned_weights | 6 | paired | +0.04151 | +0.01799 |
| 2 | stacking | 6 | paired | +0.10821 | +0.03349 |
| 2 | threshold | 6 | paired | +0.04151 | +0.01799 |
| 2 | top_k | 6 | paired | +0.04151 | +0.01799 |
| 3 | – | 5 | paired | -0.00201 | -0.01756 |
| 4 | backward_elimination | 8 | paired | +0.03122 | -0.00773 |
| 4 | best_party | 8 | paired | +0.03122 | -0.00773 |
| 4 | cost_aware | 8 | paired | +0.03122 | -0.00773 |
| 4 | diversity_selection | 8 | paired | +0.03122 | -0.00773 |
| 4 | dynamic_selection | 8 | paired | -0.04456 | -0.00466 |
| 4 | equal_weights | 8 | paired | -0.37597 | -0.10849 |
| 4 | exhaustive_selection | 8 | paired | +0.03122 | -0.00773 |
| 4 | forward_selection | 8 | paired | +0.03122 | -0.00773 |
| 4 | learned_weights | 8 | paired | +0.03122 | -0.00773 |
| 4 | stacking | 8 | paired | +0.09214 | +0.01830 |
| 4 | threshold | 8 | paired | +0.03122 | -0.00773 |
| 4 | top_k | 8 | paired | +0.03122 | -0.00773 |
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
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.09395 | +0.02037 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06956 | -0.00829 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.37991 | -0.10811 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02357 | -0.00243 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1615 | 1.2055 | – | – | – |
| 2 | – | – | 73.0801 | – | backward_elimination 1.3576, best_party 1.2837, cost_aware 1.1837, diversity_selection 1.0546, dynamic_selection 3.4529, equal_weights 3.8581, exhaustive_selection 1.1961, forward_selection 1.1412, learned_weights 3.5573, stacking 3.5104, threshold 1.0539, top_k 1.0835 | – | – |
| 3 | – | – | 0.1906 | 1.3138 | – | – | – |
| 4 | – | – | 74.5131 | – | backward_elimination 0.9959, best_party 0.9812, cost_aware 1.0206, diversity_selection 0.9915, dynamic_selection 3.8520, equal_weights 4.5218, exhaustive_selection 1.2275, forward_selection 1.2093, learned_weights 3.8825, stacking 3.8378, threshold 1.0485, top_k 1.1466 | – | – |
| 5 | – | – | 30.1599 | 1.0727 | – | – | – |
| 6 | – | – | 33.5168 | 1.1305 | – | – | – |
| 7 | – | – | 0.1788 | 1.3354 | – | – | – |
| 8 | – | – | 28.5684 | 1.0263 | – | – | – |
| 9 | – | – | 70.7459 | – | backward_elimination 0.9509, best_party 0.9489, cost_aware 0.9366, diversity_selection 0.9677, dynamic_selection 3.4642, equal_weights 3.5369, exhaustive_selection 0.9129, forward_selection 1.0384, learned_weights 3.8254, stacking 3.8761, threshold 1.0242, top_k 1.0186 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
