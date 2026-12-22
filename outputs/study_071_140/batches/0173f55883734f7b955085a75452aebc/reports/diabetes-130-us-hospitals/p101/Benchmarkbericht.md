# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29827 | 0.55109 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28258 | 0.55830 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29504 | 0.56333 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31705 | 0.56850 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.39254 | 0.58436 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31179 | 0.56481 |
| 2 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31230 | 0.55456 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33707 | 0.56904 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28377 | 0.55676 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28856 | 0.55715 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31814 | 0.56533 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.38842 | 0.58059 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33573 | 0.56733 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27910 | 0.55743 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29247 | 0.56103 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30671 | 0.56448 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37830 | 0.57909 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31087 | 0.56527 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32834 | 0.56542 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.06825 | -0.02912 |
| 2 | backward_elimination | 6 | paired | -0.02584 | -0.01237 |
| 2 | best_party | 6 | paired | -0.02584 | -0.01237 |
| 2 | cost_aware | 6 | paired | -0.02584 | -0.01237 |
| 2 | diversity_selection | 6 | paired | -0.02584 | -0.01237 |
| 2 | dynamic_selection | 6 | paired | -0.08033 | -0.02310 |
| 2 | equal_weights | 6 | paired | -0.06787 | -0.01808 |
| 2 | exhaustive_selection | 6 | paired | -0.02584 | -0.01237 |
| 2 | forward_selection | 6 | paired | -0.02584 | -0.01237 |
| 2 | learned_weights | 6 | paired | -0.04586 | -0.01291 |
| 2 | stacking | 6 | paired | +0.02963 | +0.00296 |
| 2 | threshold | 6 | paired | -0.05112 | -0.01660 |
| 2 | top_k | 6 | paired | -0.02584 | -0.01237 |
| 5 | – | 3 | paired | -0.05476 | -0.02300 |
| 7 | – | 6 | paired | -0.02584 | -0.01237 |
| 8 | backward_elimination | 4 | paired | -0.03079 | -0.01287 |
| 8 | best_party | 4 | paired | -0.03079 | -0.01287 |
| 8 | cost_aware | 4 | paired | -0.03079 | -0.01287 |
| 8 | diversity_selection | 4 | paired | -0.03079 | -0.01287 |
| 8 | dynamic_selection | 4 | paired | -0.08275 | -0.02344 |
| 8 | equal_weights | 4 | paired | -0.07797 | -0.02305 |
| 8 | exhaustive_selection | 4 | paired | -0.03079 | -0.01287 |
| 8 | forward_selection | 4 | paired | -0.03079 | -0.01287 |
| 8 | learned_weights | 4 | paired | -0.04838 | -0.01488 |
| 8 | stacking | 4 | paired | +0.02190 | +0.00039 |
| 8 | threshold | 4 | paired | -0.03079 | -0.01287 |
| 8 | top_k | 4 | paired | -0.03079 | -0.01287 |
| 9 | backward_elimination | 3 | paired | -0.03872 | -0.01214 |
| 9 | best_party | 3 | paired | -0.03872 | -0.01214 |
| 9 | cost_aware | 3 | paired | -0.03872 | -0.01214 |
| 9 | diversity_selection | 3 | paired | -0.03872 | -0.01214 |
| 9 | dynamic_selection | 3 | paired | -0.08796 | -0.02014 |
| 9 | equal_weights | 3 | paired | -0.07459 | -0.01653 |
| 9 | exhaustive_selection | 3 | paired | -0.03872 | -0.01214 |
| 9 | forward_selection | 3 | paired | -0.03872 | -0.01214 |
| 9 | learned_weights | 3 | paired | -0.06035 | -0.01308 |
| 9 | stacking | 3 | paired | +0.01124 | +0.00153 |
| 9 | threshold | 3 | paired | -0.05619 | -0.01229 |
| 9 | top_k | 3 | paired | -0.03872 | -0.01214 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05153 | -0.01362 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04603 | -0.01392 |
| linear_svm | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08368 | -0.02223 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.01246 |
| linear_svm | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02092 | +0.00163 |
| linear_svm | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04962 | -0.02149 |
| linear_svm | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07347 | -0.01922 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0137 | 0.1817 | – | – | – |
| 2 | – | – | 12.0687 | – | backward_elimination 0.1385, best_party 0.1261, cost_aware 0.1266, diversity_selection 0.1256, dynamic_selection 0.3998, equal_weights 0.4210, exhaustive_selection 0.1415, forward_selection 0.1417, learned_weights 0.4791, stacking 0.4450, threshold 0.2951, top_k 0.1424 | – | – |
| 3 | – | – | 16.1944 | 0.2945 | – | – | – |
| 4 | – | – | 15.8620 | 0.2265 | – | – | – |
| 5 | – | – | 0.0146 | 0.1646 | – | – | – |
| 6 | – | – | 16.7354 | 0.2579 | – | – | – |
| 7 | – | – | 0.0131 | 0.1680 | – | – | – |
| 8 | – | – | 12.7869 | – | backward_elimination 0.1621, best_party 0.1568, cost_aware 0.1566, diversity_selection 0.1556, dynamic_selection 0.4712, equal_weights 0.4580, exhaustive_selection 0.1571, forward_selection 0.1394, learned_weights 0.4303, stacking 0.4266, threshold 0.1357, top_k 0.1383 | – | – |
| 9 | – | – | 13.1712 | – | backward_elimination 0.1433, best_party 0.1461, cost_aware 0.1587, diversity_selection 0.1607, dynamic_selection 0.4244, equal_weights 0.4313, exhaustive_selection 0.1885, forward_selection 0.1605, learned_weights 0.4525, stacking 0.4343, threshold 0.2983, top_k 0.1584 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
