# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35414 | 0.38682 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.15953 | 0.16495 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.18557 | 0.18663 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23774 | 0.53944 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.27765 | 0.32531 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.15247 | 0.16513 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20506 | 0.21322 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.29006 | 0.29638 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11654 | 0.14298 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20391 | 0.20502 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17469 | 0.18277 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20221 | 0.20622 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19928 | 0.19942 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19928 | 0.19942 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20221 | 0.20622 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28618 | 0.28962 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11105 | 0.13735 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20221 | 0.20622 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20221 | 0.20622 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19025 | 0.19292 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.23908 | 0.54131 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.19928 | 0.19942 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20158 | 0.20814 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20643 | 0.20690 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.03345 | +0.08240 |
| 2 | best_party | 1 | paired | +0.03345 | +0.08240 |
| 2 | cost_aware | 1 | paired | +0.03345 | +0.08240 |
| 2 | diversity_selection | 1 | paired | +0.03345 | +0.08240 |
| 2 | dynamic_selection | 1 | paired | +0.10995 | +0.14391 |
| 2 | equal_weights | 1 | paired | -0.08467 | -0.07795 |
| 2 | exhaustive_selection | 1 | paired | +0.03345 | +0.08240 |
| 2 | forward_selection | 1 | paired | +0.03345 | +0.08240 |
| 2 | learned_weights | 1 | paired | -0.05863 | -0.05627 |
| 2 | stacking | 1 | paired | -0.00646 | +0.29654 |
| 2 | threshold | 1 | paired | +0.03345 | +0.08240 |
| 2 | top_k | 1 | paired | +0.03345 | +0.08240 |
| 3 | – | 9 | paired | -0.05169 | -0.04281 |
| 4 | backward_elimination | 5 | paired | -0.00622 | -0.01120 |
| 4 | best_party | 5 | paired | -0.00622 | -0.01120 |
| 4 | cost_aware | 5 | paired | -0.00622 | -0.01120 |
| 4 | diversity_selection | 5 | paired | -0.00758 | -0.00489 |
| 4 | dynamic_selection | 5 | paired | +0.07741 | +0.07828 |
| 4 | equal_weights | 5 | paired | -0.09611 | -0.07512 |
| 4 | exhaustive_selection | 5 | paired | -0.00622 | -0.01120 |
| 4 | forward_selection | 5 | paired | -0.00622 | -0.01120 |
| 4 | learned_weights | 5 | paired | -0.00874 | -0.01308 |
| 4 | stacking | 5 | paired | +0.02203 | +0.32516 |
| 4 | threshold | 5 | paired | -0.00622 | -0.01120 |
| 4 | top_k | 5 | paired | -0.00622 | -0.01120 |
| 6 | – | 1 | paired | -0.06951 | -0.06014 |
| 7 | backward_elimination | 9 | paired | -0.00195 | -0.00172 |
| 7 | best_party | 9 | paired | -0.00487 | -0.00852 |
| 7 | cost_aware | 9 | paired | -0.00487 | -0.00852 |
| 7 | diversity_selection | 9 | paired | -0.00195 | -0.00172 |
| 7 | dynamic_selection | 9 | paired | +0.08202 | +0.08168 |
| 7 | equal_weights | 9 | paired | -0.09311 | -0.07059 |
| 7 | exhaustive_selection | 9 | paired | -0.00195 | -0.00172 |
| 7 | forward_selection | 9 | paired | -0.00195 | -0.00172 |
| 7 | learned_weights | 9 | paired | -0.01391 | -0.01503 |
| 7 | stacking | 9 | paired | +0.03492 | +0.33337 |
| 7 | threshold | 9 | paired | -0.00487 | -0.00852 |
| 7 | top_k | 9 | paired | -0.00258 | +0.00020 |
| 8 | – | 5 | paired | -0.00622 | -0.01120 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09129 | -0.07455 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00745 | +0.02089 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00745 | +0.02089 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01683 | +0.31835 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00822 | +0.02380 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04247 | -0.03805 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08979 | +0.10129 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00843 | +0.02316 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00797 | +0.02526 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00745 | +0.02089 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00843 | +0.02316 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02709 | -0.02813 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00843 | +0.02316 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.8759 | 1.8617 | – | – | – |
| 2 | – | – | 1.9739 | – | backward_elimination 0.5933, best_party 0.5917, cost_aware 0.5539, diversity_selection 0.6536, dynamic_selection 1.7918, equal_weights 1.8436, exhaustive_selection 0.6543, forward_selection 0.6373, learned_weights 2.0075, stacking 2.0906, threshold 0.6147, top_k 0.7089 | 98578432 | – |
| 3 | – | – | 0.0418 | 0.5785 | – | 15056896 | – |
| 4 | – | – | 1.6783 | – | backward_elimination 0.6914, best_party 0.5917, cost_aware 0.6494, diversity_selection 1.1613, dynamic_selection 1.8544, equal_weights 1.6926, exhaustive_selection 0.6480, forward_selection 0.6607, learned_weights 1.7722, stacking 1.7756, threshold 0.5531, top_k 0.5684 | 93544448 | – |
| 5 | – | – | 5.0070 | 1.3366 | – | – | – |
| 6 | – | – | 0.0341 | 0.6250 | – | 11694080 | – |
| 7 | – | – | 1.7903 | – | backward_elimination 1.3975, best_party 0.7102, cost_aware 0.6867, diversity_selection 1.3343, dynamic_selection 1.7272, equal_weights 1.8087, exhaustive_selection 1.1482, forward_selection 1.1601, learned_weights 1.7762, stacking 1.8080, threshold 0.6554, top_k 1.2548 | 97095680 | – |
| 8 | – | – | 0.0368 | 0.7170 | – | 12374016 | – |
| 9 | – | – | 4.4637 | 1.1661 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
