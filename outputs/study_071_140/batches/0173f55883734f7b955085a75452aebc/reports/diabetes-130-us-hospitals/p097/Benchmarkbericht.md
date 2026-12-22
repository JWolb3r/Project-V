# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.31285 | 0.55441 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.28913 | 0.55740 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32189 | 0.56797 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32878 | 0.57027 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39245 | 0.58465 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32189 | 0.56797 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35132 | 0.57541 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32707 | 0.56049 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29409 | 0.56058 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33031 | 0.57021 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33539 | 0.57208 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.38539 | 0.57983 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33031 | 0.57021 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.35177 | 0.57080 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32263 | 0.55983 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.29221 | 0.56022 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32796 | 0.57180 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.33721 | 0.57387 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.39191 | 0.58397 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32796 | 0.57180 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.34598 | 0.56944 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.05367 | -0.02579 |
| 2 | backward_elimination | 7 | paired | -0.01521 | -0.00480 |
| 2 | best_party | 7 | paired | -0.01521 | -0.00480 |
| 2 | cost_aware | 7 | paired | -0.01521 | -0.00480 |
| 2 | diversity_selection | 7 | paired | -0.01521 | -0.00480 |
| 2 | dynamic_selection | 7 | paired | -0.07739 | -0.02280 |
| 2 | equal_weights | 7 | paired | -0.04463 | -0.01223 |
| 2 | exhaustive_selection | 7 | paired | -0.01521 | -0.00480 |
| 2 | forward_selection | 7 | paired | -0.01521 | -0.00480 |
| 2 | learned_weights | 7 | paired | -0.03774 | -0.00993 |
| 2 | stacking | 7 | paired | +0.02593 | +0.00445 |
| 2 | threshold | 7 | paired | -0.04463 | -0.01223 |
| 2 | top_k | 7 | paired | -0.01521 | -0.00480 |
| 3 | – | 5 | paired | -0.03999 | -0.01708 |
| 4 | backward_elimination | 5 | paired | -0.01529 | -0.00676 |
| 4 | best_party | 5 | paired | -0.01529 | -0.00676 |
| 4 | cost_aware | 5 | paired | -0.01529 | -0.00676 |
| 4 | diversity_selection | 5 | paired | -0.01529 | -0.00676 |
| 4 | dynamic_selection | 5 | paired | -0.07297 | -0.01698 |
| 4 | equal_weights | 5 | paired | -0.03676 | -0.00735 |
| 4 | exhaustive_selection | 5 | paired | -0.01529 | -0.00676 |
| 4 | forward_selection | 5 | paired | -0.01529 | -0.00676 |
| 4 | learned_weights | 5 | paired | -0.03167 | -0.00548 |
| 4 | stacking | 5 | paired | +0.01833 | +0.00227 |
| 4 | threshold | 5 | paired | -0.03676 | -0.00735 |
| 4 | top_k | 5 | paired | -0.01529 | -0.00676 |
| 6 | – | 8 | paired | -0.04028 | -0.02158 |
| 9 | backward_elimination | 8 | paired | -0.01693 | -0.01197 |
| 9 | best_party | 8 | paired | -0.01693 | -0.01197 |
| 9 | cost_aware | 8 | paired | -0.01693 | -0.01197 |
| 9 | diversity_selection | 8 | paired | -0.01693 | -0.01197 |
| 9 | dynamic_selection | 8 | paired | -0.07070 | -0.02118 |
| 9 | equal_weights | 8 | paired | -0.03495 | -0.00961 |
| 9 | exhaustive_selection | 8 | paired | -0.01693 | -0.01197 |
| 9 | forward_selection | 8 | paired | -0.01693 | -0.01197 |
| 9 | learned_weights | 8 | paired | -0.02570 | -0.00754 |
| 9 | stacking | 8 | paired | +0.02900 | +0.00256 |
| 9 | threshold | 8 | paired | -0.03495 | -0.00961 |
| 9 | top_k | 8 | paired | -0.01693 | -0.01197 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03878 | -0.00973 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03170 | -0.00765 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.07368 | -0.02032 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02442 | +0.00310 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03878 | -0.00973 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01581 | -0.00784 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.04465 | -0.02148 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0208 | 0.3188 | – | – | – |
| 2 | – | – | 20.1385 | – | backward_elimination 0.1762, best_party 0.1554, cost_aware 0.1575, diversity_selection 0.1643, dynamic_selection 0.3253, equal_weights 0.3032, exhaustive_selection 0.1527, forward_selection 0.1539, learned_weights 0.3012, stacking 0.3208, threshold 0.3039, top_k 0.1614 | – | – |
| 3 | – | – | 0.0163 | 0.2188 | – | – | – |
| 4 | – | – | 13.1921 | – | backward_elimination 0.1597, best_party 0.1580, cost_aware 0.1527, diversity_selection 0.1567, dynamic_selection 0.2890, equal_weights 0.3270, exhaustive_selection 0.1982, forward_selection 0.1766, learned_weights 0.3408, stacking 0.3328, threshold 0.3456, top_k 0.1690 | – | – |
| 5 | – | – | 20.5158 | 0.4172 | – | – | – |
| 6 | – | – | 0.0130 | 0.1659 | – | – | – |
| 7 | – | – | 22.1751 | 0.3148 | – | – | – |
| 8 | – | – | 14.2576 | 0.2007 | – | – | – |
| 9 | – | – | 10.7693 | – | backward_elimination 0.1633, best_party 0.1574, cost_aware 0.1626, diversity_selection 0.1582, dynamic_selection 0.3301, equal_weights 0.3457, exhaustive_selection 0.1577, forward_selection 0.1627, learned_weights 0.3278, stacking 0.3266, threshold 0.3289, top_k 0.1632 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
