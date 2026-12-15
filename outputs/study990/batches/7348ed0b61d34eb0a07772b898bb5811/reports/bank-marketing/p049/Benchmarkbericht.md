# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63185 | 0.84762 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52252 | 0.88389 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59933 | 0.87758 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59809 | 0.87869 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54852 | 0.88510 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66506 | 0.87515 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65578 | 0.86476 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63607 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63607 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65578 | 0.86476 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52048 | 0.88311 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57692 | 0.87559 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65578 | 0.86476 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65578 | 0.86476 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60448 | 0.87582 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56043 | 0.88179 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63607 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65578 | 0.86476 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63460 | 0.86188 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63460 | 0.86188 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49483 | 0.88134 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57874 | 0.87316 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60676 | 0.87294 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54061 | 0.88300 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63460 | 0.86188 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66184 | 0.86708 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63607 | 0.86896 |
| 9 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63185 | 0.84762 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00228 | +0.02687 |
| 2 | best_party | 6 | paired | -0.03093 | -0.00066 |
| 2 | cost_aware | 6 | paired | +0.00228 | +0.02687 |
| 2 | diversity_selection | 6 | paired | +0.00228 | +0.02687 |
| 2 | dynamic_selection | 6 | paired | -0.14026 | +0.03561 |
| 2 | equal_weights | 6 | paired | -0.06345 | +0.02930 |
| 2 | exhaustive_selection | 6 | paired | +0.00228 | +0.02687 |
| 2 | forward_selection | 6 | paired | +0.00228 | +0.02687 |
| 2 | learned_weights | 6 | paired | -0.06469 | +0.03041 |
| 2 | stacking | 6 | paired | -0.11426 | +0.03682 |
| 2 | threshold | 6 | paired | +0.00228 | +0.02687 |
| 2 | top_k | 6 | paired | +0.00228 | +0.02687 |
| 3 | backward_elimination | 4 | paired | +0.00743 | +0.02687 |
| 3 | best_party | 4 | paired | -0.01228 | +0.03107 |
| 3 | cost_aware | 4 | paired | -0.01228 | +0.03107 |
| 3 | diversity_selection | 4 | paired | +0.00743 | +0.02687 |
| 3 | dynamic_selection | 4 | paired | -0.12787 | +0.04523 |
| 3 | equal_weights | 4 | paired | -0.07143 | +0.03771 |
| 3 | exhaustive_selection | 4 | paired | +0.00743 | +0.02687 |
| 3 | forward_selection | 4 | paired | +0.00743 | +0.02687 |
| 3 | learned_weights | 4 | paired | -0.04387 | +0.03793 |
| 3 | stacking | 4 | paired | -0.08792 | +0.04390 |
| 3 | threshold | 4 | paired | -0.01228 | +0.03107 |
| 3 | top_k | 4 | paired | +0.00743 | +0.02687 |
| 5 | – | 1 | paired | -0.02233 | +0.01758 |
| 7 | backward_elimination | 1 | paired | +0.00491 | +0.02278 |
| 7 | best_party | 1 | paired | -0.02233 | +0.01758 |
| 7 | cost_aware | 1 | paired | +0.00491 | +0.02278 |
| 7 | diversity_selection | 1 | paired | +0.00491 | +0.02278 |
| 7 | dynamic_selection | 1 | paired | -0.16210 | +0.03705 |
| 7 | equal_weights | 1 | paired | -0.07819 | +0.02886 |
| 7 | exhaustive_selection | 1 | paired | +0.00491 | +0.02278 |
| 7 | forward_selection | 1 | paired | +0.00491 | +0.02278 |
| 7 | learned_weights | 1 | paired | -0.05017 | +0.02864 |
| 7 | stacking | 1 | paired | -0.11632 | +0.03870 |
| 7 | threshold | 1 | paired | -0.02233 | +0.01758 |
| 7 | top_k | 1 | paired | +0.00491 | +0.02278 |
| 8 | – | 4 | paired | -0.01228 | +0.03107 |
| 9 | – | 6 | paired | -0.03093 | -0.00066 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00488 | +0.02551 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10616 | +0.03981 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02185 | +0.01600 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.14341 | +0.03929 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00488 | +0.02551 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00488 | +0.02551 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00488 | +0.02551 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01078 | +0.02518 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07102 | +0.03196 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05291 | +0.03233 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02185 | +0.01600 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00488 | +0.02551 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00170 | +0.02691 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3785 | 0.2800 | – | – | – |
| 2 | – | – | 0.5314 | – | backward_elimination 0.4552, best_party 0.1253, cost_aware 0.2024, diversity_selection 0.1939, dynamic_selection 0.3327, equal_weights 0.5455, exhaustive_selection 0.1316, forward_selection 0.0963, learned_weights 0.2660, stacking 0.2159, threshold 0.1203, top_k 0.1387 | 6959104 | – |
| 3 | – | – | 0.2885 | – | backward_elimination 0.1647, best_party 0.0784, cost_aware 0.0887, diversity_selection 0.1818, dynamic_selection 0.2230, equal_weights 0.2513, exhaustive_selection 0.2047, forward_selection 0.1289, learned_weights 0.2588, stacking 0.2091, threshold 0.0990, top_k 0.1694 | 5718016 | – |
| 4 | – | – | 0.2604 | 0.0862 | – | – | – |
| 5 | – | – | 0.0283 | 0.1126 | – | 823296 | – |
| 6 | – | – | 0.3914 | 0.1294 | – | – | – |
| 7 | – | – | 0.3295 | – | backward_elimination 0.1462, best_party 0.0664, cost_aware 0.0887, diversity_selection 0.0854, dynamic_selection 0.2471, equal_weights 0.1403, exhaustive_selection 0.1122, forward_selection 0.1143, learned_weights 0.1126, stacking 0.1219, threshold 0.0701, top_k 0.0846 | 6832128 | – |
| 8 | – | – | 0.0773 | 0.0718 | – | 1015808 | – |
| 9 | – | – | 0.0285 | 0.1623 | – | 548864 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
