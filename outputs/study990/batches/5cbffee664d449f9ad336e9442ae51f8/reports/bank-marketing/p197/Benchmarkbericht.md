# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | knn | 456 | central | identity / 1 | 0.61483 | 0.88488 |
| 2 | bank-marketing | knn | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52837 | 0.88676 |
| 2 | bank-marketing | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56363 | 0.88853 |
| 2 | bank-marketing | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 2 | bank-marketing | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56363 | 0.88853 |
| 2 | bank-marketing | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58418 | 0.88920 |
| 2 | bank-marketing | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56363 | 0.88853 |
| 2 | bank-marketing | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60833 | 0.88643 |
| 3 | bank-marketing | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55978 | 0.88864 |
| 3 | bank-marketing | knn | 42 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 3 | bank-marketing | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 3 | bank-marketing | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 3 | bank-marketing | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52066 | 0.88676 |
| 3 | bank-marketing | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55978 | 0.88864 |
| 3 | bank-marketing | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 3 | bank-marketing | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 3 | bank-marketing | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55690 | 0.88842 |
| 3 | bank-marketing | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57408 | 0.88820 |
| 3 | bank-marketing | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55978 | 0.88864 |
| 3 | bank-marketing | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 4 | bank-marketing | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59335 | 0.88179 |
| 5 | bank-marketing | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.54587 | 0.87206 |
| 6 | bank-marketing | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52074 | 0.88687 |
| 6 | bank-marketing | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56655 | 0.88953 |
| 6 | bank-marketing | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 6 | bank-marketing | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57899 | 0.88997 |
| 6 | bank-marketing | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58808 | 0.89008 |
| 6 | bank-marketing | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58190 | 0.89041 |
| 6 | bank-marketing | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61827 | 0.88190 |
| 7 | bank-marketing | knn | 123 | central | identity / 1 | 0.62639 | 0.88709 |
| 8 | bank-marketing | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.56838 | 0.88002 |
| 9 | bank-marketing | knn | 42 | central | identity / 1 | 0.61391 | 0.88654 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00651 | +0.00155 |
| 2 | best_party | 1 | paired | -0.00651 | +0.00155 |
| 2 | cost_aware | 1 | paired | -0.00651 | +0.00155 |
| 2 | diversity_selection | 1 | paired | -0.00651 | +0.00155 |
| 2 | dynamic_selection | 1 | paired | -0.08646 | +0.00188 |
| 2 | equal_weights | 1 | paired | -0.05120 | +0.00365 |
| 2 | exhaustive_selection | 1 | paired | -0.00651 | +0.00155 |
| 2 | forward_selection | 1 | paired | -0.00651 | +0.00155 |
| 2 | learned_weights | 1 | paired | -0.05120 | +0.00365 |
| 2 | stacking | 1 | paired | -0.03065 | +0.00431 |
| 2 | threshold | 1 | paired | -0.05120 | +0.00365 |
| 2 | top_k | 1 | paired | -0.00651 | +0.00155 |
| 3 | backward_elimination | 9 | paired | -0.05413 | +0.00210 |
| 3 | best_party | 9 | paired | -0.02056 | -0.00476 |
| 3 | cost_aware | 9 | paired | -0.02056 | -0.00476 |
| 3 | diversity_selection | 9 | paired | -0.02056 | -0.00476 |
| 3 | dynamic_selection | 9 | paired | -0.09325 | +0.00022 |
| 3 | equal_weights | 9 | paired | -0.05413 | +0.00210 |
| 3 | exhaustive_selection | 9 | paired | -0.02056 | -0.00476 |
| 3 | forward_selection | 9 | paired | -0.02056 | -0.00476 |
| 3 | learned_weights | 9 | paired | -0.05701 | +0.00188 |
| 3 | stacking | 9 | paired | -0.03983 | +0.00166 |
| 3 | threshold | 9 | paired | -0.05413 | +0.00210 |
| 3 | top_k | 9 | paired | -0.02056 | -0.00476 |
| 4 | – | 9 | paired | -0.02056 | -0.00476 |
| 5 | – | 7 | paired | -0.08053 | -0.01504 |
| 6 | backward_elimination | 7 | paired | -0.00812 | -0.00520 |
| 6 | best_party | 7 | paired | -0.00812 | -0.00520 |
| 6 | cost_aware | 7 | paired | -0.00812 | -0.00520 |
| 6 | diversity_selection | 7 | paired | -0.00812 | -0.00520 |
| 6 | dynamic_selection | 7 | paired | -0.10565 | -0.00022 |
| 6 | equal_weights | 7 | paired | -0.05984 | +0.00243 |
| 6 | exhaustive_selection | 7 | paired | -0.00812 | -0.00520 |
| 6 | forward_selection | 7 | paired | -0.00812 | -0.00520 |
| 6 | learned_weights | 7 | paired | -0.04740 | +0.00288 |
| 6 | stacking | 7 | paired | -0.03831 | +0.00299 |
| 6 | threshold | 7 | paired | -0.04450 | +0.00332 |
| 6 | top_k | 7 | paired | -0.00812 | -0.00520 |
| 8 | – | 1 | paired | -0.04646 | -0.00487 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04994 | +0.00302 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05187 | +0.00280 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05506 | +0.00273 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.02292 | -0.00052 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04918 | -0.00822 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03627 | +0.00299 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.09512 | +0.00063 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01173 | -0.00280 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1793 | 1.4073 | – | – | – |
| 2 | – | – | 0.2219 | – | backward_elimination 0.9523, best_party 0.8936, cost_aware 0.9595, diversity_selection 0.8836, dynamic_selection 2.6251, equal_weights 2.5322, exhaustive_selection 0.7669, forward_selection 0.9845, learned_weights 2.7110, stacking 2.7369, threshold 2.8407, top_k 0.8826 | 6414336 | – |
| 3 | – | – | 0.2039 | – | backward_elimination 2.6559, best_party 0.9462, cost_aware 0.8862, diversity_selection 0.8353, dynamic_selection 2.5006, equal_weights 2.1697, exhaustive_selection 0.7521, forward_selection 0.7686, learned_weights 2.5328, stacking 2.4812, threshold 3.0170, top_k 1.0953 | 6324224 | – |
| 4 | – | – | 0.0222 | 0.8483 | – | 479232 | – |
| 5 | – | – | 0.0343 | 1.1384 | – | 417792 | – |
| 6 | – | – | 0.2697 | – | backward_elimination 1.0866, best_party 0.8689, cost_aware 1.1042, diversity_selection 1.0497, dynamic_selection 2.3534, equal_weights 2.5602, exhaustive_selection 0.6976, forward_selection 0.7036, learned_weights 2.1189, stacking 2.1020, threshold 1.5804, top_k 0.7453 | 5214208 | – |
| 7 | – | – | 0.1286 | 1.4539 | – | – | – |
| 8 | – | – | 0.0280 | 0.9899 | – | 937984 | – |
| 9 | – | – | 0.1454 | 1.2146 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
