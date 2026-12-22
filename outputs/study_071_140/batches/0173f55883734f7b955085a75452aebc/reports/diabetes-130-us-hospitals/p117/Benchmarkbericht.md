# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28192 | 0.54894 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25070 | 0.54864 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25554 | 0.55061 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30678 | 0.56429 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37904 | 0.58126 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33085 | 0.56730 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25016 | 0.54835 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24829 | 0.54712 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30230 | 0.56456 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.37925 | 0.58185 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32348 | 0.56742 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24462 | 0.54340 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24975 | 0.54541 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30784 | 0.56239 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.38894 | 0.58612 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31797 | 0.56278 |
| 9 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29067 | 0.54507 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.08099 | -0.03246 |
| 3 | – | 1 | paired | -0.03621 | -0.01027 |
| 4 | backward_elimination | 1 | paired | -0.03621 | -0.01027 |
| 4 | best_party | 1 | paired | -0.03621 | -0.01027 |
| 4 | cost_aware | 1 | paired | -0.03621 | -0.01027 |
| 4 | diversity_selection | 1 | paired | -0.03621 | -0.01027 |
| 4 | dynamic_selection | 1 | paired | -0.11636 | -0.02892 |
| 4 | equal_weights | 1 | paired | -0.11152 | -0.02695 |
| 4 | exhaustive_selection | 1 | paired | -0.03621 | -0.01027 |
| 4 | forward_selection | 1 | paired | -0.03621 | -0.01027 |
| 4 | learned_weights | 1 | paired | -0.06028 | -0.01328 |
| 4 | stacking | 1 | paired | +0.01198 | +0.00370 |
| 4 | threshold | 1 | paired | -0.03621 | -0.01027 |
| 4 | top_k | 1 | paired | -0.03621 | -0.01027 |
| 6 | backward_elimination | 7 | paired | -0.03943 | -0.01399 |
| 6 | best_party | 7 | paired | -0.03943 | -0.01399 |
| 6 | cost_aware | 7 | paired | -0.03943 | -0.01399 |
| 6 | diversity_selection | 7 | paired | -0.03943 | -0.01399 |
| 6 | dynamic_selection | 7 | paired | -0.11275 | -0.03306 |
| 6 | equal_weights | 7 | paired | -0.11462 | -0.03429 |
| 6 | exhaustive_selection | 7 | paired | -0.03943 | -0.01399 |
| 6 | forward_selection | 7 | paired | -0.03943 | -0.01399 |
| 6 | learned_weights | 7 | paired | -0.06061 | -0.01685 |
| 6 | stacking | 7 | paired | +0.01634 | +0.00044 |
| 6 | threshold | 7 | paired | -0.03943 | -0.01399 |
| 6 | top_k | 7 | paired | -0.03943 | -0.01399 |
| 8 | backward_elimination | 5 | paired | -0.04856 | -0.01742 |
| 8 | best_party | 5 | paired | -0.04856 | -0.01742 |
| 8 | cost_aware | 5 | paired | -0.04856 | -0.01742 |
| 8 | diversity_selection | 5 | paired | -0.04856 | -0.01742 |
| 8 | dynamic_selection | 5 | paired | -0.12191 | -0.03680 |
| 8 | equal_weights | 5 | paired | -0.11677 | -0.03479 |
| 8 | exhaustive_selection | 5 | paired | -0.04856 | -0.01742 |
| 8 | forward_selection | 5 | paired | -0.04856 | -0.01742 |
| 8 | learned_weights | 5 | paired | -0.05868 | -0.01781 |
| 8 | stacking | 5 | paired | +0.02241 | +0.00592 |
| 8 | threshold | 5 | paired | -0.04856 | -0.01742 |
| 8 | top_k | 5 | paired | -0.04856 | -0.01742 |
| 9 | – | 5 | paired | -0.07585 | -0.03513 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11430 | -0.03201 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01691 | +0.00336 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05986 | -0.01598 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11701 | -0.03293 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06435 | -0.02595 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04140 | -0.01389 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 25.0006 | 0.3206 | – | – | – |
| 2 | – | – | 0.0139 | 0.1791 | – | – | – |
| 3 | – | – | 0.0183 | 0.2508 | – | – | – |
| 4 | – | – | 15.5004 | – | backward_elimination 0.1679, best_party 0.1556, cost_aware 0.1601, diversity_selection 0.1594, dynamic_selection 0.7797, equal_weights 0.7704, exhaustive_selection 0.1564, forward_selection 0.1554, learned_weights 0.7599, stacking 0.7662, threshold 0.1521, top_k 0.1563 | – | – |
| 5 | – | – | 25.1555 | 0.2863 | – | – | – |
| 6 | – | – | 14.4644 | – | backward_elimination 0.1595, best_party 0.1599, cost_aware 0.1590, diversity_selection 0.1539, dynamic_selection 0.7237, equal_weights 0.6514, exhaustive_selection 0.1404, forward_selection 0.1404, learned_weights 0.6414, stacking 0.7334, threshold 0.1554, top_k 0.1524 | – | – |
| 7 | – | – | 23.7605 | 0.3324 | – | – | – |
| 8 | – | – | 14.7263 | – | backward_elimination 0.1813, best_party 0.1733, cost_aware 0.1546, diversity_selection 0.1611, dynamic_selection 0.7577, equal_weights 0.7619, exhaustive_selection 0.1637, forward_selection 0.1616, learned_weights 0.7334, stacking 0.7484, threshold 0.1593, top_k 0.1669 | – | – |
| 9 | – | – | 0.0214 | 0.2513 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
