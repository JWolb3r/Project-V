# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25645 | 0.55032 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26422 | 0.55264 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38556 | 0.58722 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 1 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 3 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32888 | 0.57249 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25327 | 0.54610 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26095 | 0.54879 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26385 | 0.54913 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38562 | 0.58735 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26095 | 0.54879 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28512 | 0.55471 |
| 7 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28072 | 0.55226 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24833 | 0.54760 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26257 | 0.55210 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38442 | 0.58773 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 8 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |
| 9 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31642 | 0.56893 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.03323 | +0.01108 |
| 1 | best_party | 2 | paired | +0.03323 | +0.01108 |
| 1 | cost_aware | 2 | paired | +0.03323 | +0.01108 |
| 1 | diversity_selection | 2 | paired | +0.03323 | +0.01108 |
| 1 | dynamic_selection | 2 | paired | -0.03920 | -0.01108 |
| 1 | equal_weights | 2 | paired | -0.03143 | -0.00877 |
| 1 | exhaustive_selection | 2 | paired | +0.03323 | +0.01108 |
| 1 | forward_selection | 2 | paired | +0.03323 | +0.01108 |
| 1 | learned_weights | 2 | paired | +0.03323 | +0.01108 |
| 1 | stacking | 2 | paired | +0.08990 | +0.02581 |
| 1 | threshold | 2 | paired | +0.03323 | +0.01108 |
| 1 | top_k | 2 | paired | +0.03323 | +0.01108 |
| 3 | – | 2 | paired | +0.03323 | +0.01108 |
| 6 | backward_elimination | 5 | paired | -0.02114 | -0.00964 |
| 6 | best_party | 5 | paired | -0.02114 | -0.00964 |
| 6 | cost_aware | 5 | paired | -0.02114 | -0.00964 |
| 6 | diversity_selection | 5 | paired | -0.02114 | -0.00964 |
| 6 | dynamic_selection | 5 | paired | -0.05299 | -0.01825 |
| 6 | equal_weights | 5 | paired | -0.04531 | -0.01556 |
| 6 | exhaustive_selection | 5 | paired | -0.02114 | -0.00964 |
| 6 | forward_selection | 5 | paired | -0.02114 | -0.00964 |
| 6 | learned_weights | 5 | paired | -0.04241 | -0.01522 |
| 6 | stacking | 5 | paired | +0.07936 | +0.02300 |
| 6 | threshold | 5 | paired | -0.04531 | -0.01556 |
| 6 | top_k | 5 | paired | -0.02114 | -0.00964 |
| 7 | – | 5 | paired | -0.02554 | -0.01209 |
| 8 | backward_elimination | 4 | paired | +0.00338 | -0.00109 |
| 8 | best_party | 4 | paired | +0.00338 | -0.00109 |
| 8 | cost_aware | 4 | paired | +0.00338 | -0.00109 |
| 8 | diversity_selection | 4 | paired | +0.00338 | -0.00109 |
| 8 | dynamic_selection | 4 | paired | -0.06471 | -0.02241 |
| 8 | equal_weights | 4 | paired | -0.05047 | -0.01792 |
| 8 | exhaustive_selection | 4 | paired | +0.00338 | -0.00109 |
| 8 | forward_selection | 4 | paired | +0.00338 | -0.00109 |
| 8 | learned_weights | 4 | paired | +0.00338 | -0.00109 |
| 8 | stacking | 4 | paired | +0.07138 | +0.01772 |
| 8 | threshold | 4 | paired | +0.00338 | -0.00109 |
| 8 | top_k | 4 | paired | +0.00338 | -0.00109 |
| 9 | – | 4 | paired | +0.00338 | -0.00109 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04240 | -0.01408 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05230 | -0.01725 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00193 | -0.00174 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00369 | -0.00070 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.08022 | +0.02218 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00290 | -0.00185 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00516 | +0.00012 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.5929 | – | backward_elimination 0.5415, best_party 0.6354, cost_aware 0.5661, diversity_selection 0.5949, dynamic_selection 1.0186, equal_weights 1.0232, exhaustive_selection 0.4935, forward_selection 0.5356, learned_weights 1.0290, stacking 0.9096, threshold 0.4907, top_k 0.4579 | 93421568 | – |
| 2 | – | – | 13.7767 | 0.8086 | – | – | – |
| 3 | – | – | 0.1906 | 0.5804 | – | 26542080 | – |
| 4 | – | – | 14.8539 | 0.8865 | – | – | – |
| 5 | – | – | 18.1383 | 1.0919 | – | – | – |
| 6 | – | – | 15.9611 | – | backward_elimination 0.4205, best_party 0.5441, cost_aware 0.4675, diversity_selection 0.4246, dynamic_selection 0.8647, equal_weights 0.8476, exhaustive_selection 0.3775, forward_selection 0.3863, learned_weights 0.8049, stacking 0.9177, threshold 0.8238, top_k 0.3815 | 98013184 | – |
| 7 | – | – | 0.1462 | 0.8122 | – | 26435584 | – |
| 8 | – | – | 15.4177 | – | backward_elimination 0.4170, best_party 0.4160, cost_aware 0.4893, diversity_selection 0.4257, dynamic_selection 0.8503, equal_weights 0.8719, exhaustive_selection 0.4256, forward_selection 0.4274, learned_weights 0.8409, stacking 0.8601, threshold 0.4130, top_k 0.4173 | 90730496 | – |
| 9 | – | – | 0.2002 | 0.7935 | – | 24145920 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
