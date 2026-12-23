# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | knn | 123 | central | identity / 1 | 0.86463 | 0.92208 |
| 2 | forest-cover-type | knn | 42 | central | identity / 1 | 0.86457 | 0.92022 |
| 3 | forest-cover-type | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74620 | 0.86112 |
| 3 | forest-cover-type | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34249 | 0.69212 |
| 3 | forest-cover-type | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84765 | 0.90897 |
| 3 | forest-cover-type | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84887 | 0.90918 |
| 3 | forest-cover-type | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 3 | forest-cover-type | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 4 | forest-cover-type | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 5 | forest-cover-type | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72408 | 0.84139 |
| 5 | forest-cover-type | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37097 | 0.71597 |
| 5 | forest-cover-type | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79759 | 0.87370 |
| 5 | forest-cover-type | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80362 | 0.87514 |
| 5 | forest-cover-type | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 5 | forest-cover-type | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 6 | forest-cover-type | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79603 | 0.87332 |
| 7 | forest-cover-type | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.84623 | 0.90862 |
| 8 | forest-cover-type | knn | 456 | central | identity / 1 | 0.86632 | 0.92072 |
| 9 | forest-cover-type | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73177 | 0.85040 |
| 9 | forest-cover-type | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37992 | 0.73154 |
| 9 | forest-cover-type | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79051 | 0.87477 |
| 9 | forest-cover-type | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80528 | 0.87829 |
| 9 | forest-cover-type | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |
| 9 | forest-cover-type | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79008 | 0.87456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 8 | paired | -0.02009 | -0.01210 |
| 3 | best_party | 8 | paired | -0.02009 | -0.01210 |
| 3 | cost_aware | 8 | paired | -0.02009 | -0.01210 |
| 3 | diversity_selection | 8 | paired | -0.02009 | -0.01210 |
| 3 | dynamic_selection | 8 | paired | -0.12012 | -0.05959 |
| 3 | equal_weights | 8 | paired | -0.52383 | -0.22860 |
| 3 | exhaustive_selection | 8 | paired | -0.02009 | -0.01210 |
| 3 | forward_selection | 8 | paired | -0.02009 | -0.01210 |
| 3 | learned_weights | 8 | paired | -0.01868 | -0.01175 |
| 3 | stacking | 8 | paired | -0.01746 | -0.01153 |
| 3 | threshold | 8 | paired | -0.02009 | -0.01210 |
| 3 | top_k | 8 | paired | -0.02009 | -0.01210 |
| 4 | – | 1 | paired | -0.07455 | -0.04751 |
| 5 | backward_elimination | 2 | paired | -0.06854 | -0.04690 |
| 5 | best_party | 2 | paired | -0.06854 | -0.04690 |
| 5 | cost_aware | 2 | paired | -0.06854 | -0.04690 |
| 5 | diversity_selection | 2 | paired | -0.06854 | -0.04690 |
| 5 | dynamic_selection | 2 | paired | -0.14049 | -0.07883 |
| 5 | equal_weights | 2 | paired | -0.49360 | -0.20425 |
| 5 | exhaustive_selection | 2 | paired | -0.06854 | -0.04690 |
| 5 | forward_selection | 2 | paired | -0.06854 | -0.04690 |
| 5 | learned_weights | 2 | paired | -0.06697 | -0.04652 |
| 5 | stacking | 2 | paired | -0.06094 | -0.04508 |
| 5 | threshold | 2 | paired | -0.06854 | -0.04690 |
| 5 | top_k | 2 | paired | -0.06854 | -0.04690 |
| 6 | – | 2 | paired | -0.06854 | -0.04690 |
| 7 | – | 8 | paired | -0.02009 | -0.01210 |
| 9 | backward_elimination | 1 | paired | -0.07455 | -0.04751 |
| 9 | best_party | 1 | paired | -0.07455 | -0.04751 |
| 9 | cost_aware | 1 | paired | -0.07455 | -0.04751 |
| 9 | diversity_selection | 1 | paired | -0.07455 | -0.04751 |
| 9 | dynamic_selection | 1 | paired | -0.13286 | -0.07168 |
| 9 | equal_weights | 1 | paired | -0.48471 | -0.19054 |
| 9 | exhaustive_selection | 1 | paired | -0.07455 | -0.04751 |
| 9 | forward_selection | 1 | paired | -0.07455 | -0.04751 |
| 9 | learned_weights | 1 | paired | -0.07411 | -0.04731 |
| 9 | stacking | 1 | paired | -0.05934 | -0.04379 |
| 9 | threshold | 1 | paired | -0.07455 | -0.04751 |
| 9 | top_k | 1 | paired | -0.07455 | -0.04751 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.50071 | -0.20779 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04592 | -0.03346 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05326 | -0.03519 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13116 | -0.07003 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05439 | -0.03550 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.3741 | 422.8923 | – | – | – |
| 2 | – | – | 3.0188 | 407.3726 | – | – | – |
| 3 | – | – | 20.0867 | – | backward_elimination 44.3087, best_party 44.0978, cost_aware 45.1988, diversity_selection 48.5874, dynamic_selection 3925.1155, equal_weights 3936.6362, exhaustive_selection 38.0763, forward_selection 39.9884, learned_weights 3900.0534, stacking 3921.3701, threshold 50.8846, top_k 50.2403 | 19738624 | – |
| 4 | – | – | 0.7890 | 222.2444 | – | 15151104 | – |
| 5 | – | – | 11.5482 | – | backward_elimination 174.1162, best_party 166.5305, cost_aware 170.8413, diversity_selection 167.3249, dynamic_selection 3986.9548, equal_weights 3975.3830, exhaustive_selection 166.5778, forward_selection 173.1213, learned_weights 4000.7343, stacking 3980.5541, threshold 166.7654, top_k 167.5176 | 19877888 | – |
| 6 | – | – | 1.0506 | 297.8310 | – | 13361152 | – |
| 7 | – | – | 0.5663 | 87.0714 | – | 15065088 | – |
| 8 | – | – | 3.8691 | 408.1641 | – | – | – |
| 9 | – | – | 16.8230 | – | backward_elimination 135.1669, best_party 136.5674, cost_aware 134.1364, diversity_selection 132.6203, dynamic_selection 3748.3910, equal_weights 3750.1438, exhaustive_selection 156.7536, forward_selection 170.1764, learned_weights 3314.6169, stacking 5273.5453, threshold 187.7662, top_k 199.9670 | 18436096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
