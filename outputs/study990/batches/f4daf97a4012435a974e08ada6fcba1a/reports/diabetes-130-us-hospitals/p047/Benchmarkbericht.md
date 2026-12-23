# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.15604 | 0.16944 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17557 | 0.18464 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.36002 | 0.42308 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.17691 | 0.17792 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20076 | 0.20033 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23772 | 0.54003 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29978 | 0.36563 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.15830 | 0.17014 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19154 | 0.19348 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.29498 | 0.29974 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11473 | 0.14131 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.11679 | 0.14328 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23468 | 0.54326 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21499 | 0.22028 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.20227 | 0.20104 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.28919 | 0.29154 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.10748 | 0.13503 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.19774 | 0.19769 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23474 | 0.54249 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.21646 | 0.22065 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.05661 | -0.04866 |
| 3 | – | 9 | paired | -0.02859 | -0.02330 |
| 4 | backward_elimination | 1 | paired | +0.05558 | +0.12272 |
| 4 | best_party | 1 | paired | +0.05558 | +0.12272 |
| 4 | cost_aware | 1 | paired | +0.05558 | +0.12272 |
| 4 | diversity_selection | 1 | paired | +0.05558 | +0.12272 |
| 4 | dynamic_selection | 1 | paired | +0.11582 | +0.18017 |
| 4 | equal_weights | 1 | paired | -0.06729 | -0.06498 |
| 4 | exhaustive_selection | 1 | paired | +0.05558 | +0.12272 |
| 4 | forward_selection | 1 | paired | +0.05558 | +0.12272 |
| 4 | learned_weights | 1 | paired | -0.04344 | -0.04257 |
| 4 | stacking | 1 | paired | -0.00648 | +0.29712 |
| 4 | threshold | 1 | paired | +0.05558 | +0.12272 |
| 4 | top_k | 1 | paired | +0.05558 | +0.12272 |
| 6 | – | 1 | paired | -0.08590 | -0.07276 |
| 7 | backward_elimination | 5 | paired | +0.00234 | +0.00217 |
| 7 | best_party | 5 | paired | -0.02111 | -0.02463 |
| 7 | cost_aware | 5 | paired | +0.00234 | +0.00217 |
| 7 | diversity_selection | 5 | paired | +0.00234 | +0.00217 |
| 7 | dynamic_selection | 5 | paired | +0.08234 | +0.08163 |
| 7 | equal_weights | 5 | paired | -0.09792 | -0.07680 |
| 7 | exhaustive_selection | 5 | paired | +0.00234 | +0.00217 |
| 7 | forward_selection | 5 | paired | +0.00234 | +0.00217 |
| 7 | learned_weights | 5 | paired | -0.09586 | -0.07482 |
| 7 | stacking | 5 | paired | +0.02203 | +0.32516 |
| 7 | threshold | 5 | paired | +0.00234 | +0.00217 |
| 7 | top_k | 5 | paired | +0.00234 | +0.00217 |
| 8 | backward_elimination | 9 | paired | +0.01230 | +0.01271 |
| 8 | best_party | 9 | paired | -0.00189 | -0.00690 |
| 8 | cost_aware | 9 | paired | +0.01230 | +0.01271 |
| 8 | diversity_selection | 9 | paired | +0.01230 | +0.01271 |
| 8 | dynamic_selection | 9 | paired | +0.08503 | +0.08360 |
| 8 | equal_weights | 9 | paired | -0.09667 | -0.07291 |
| 8 | exhaustive_selection | 9 | paired | +0.01230 | +0.01271 |
| 8 | forward_selection | 9 | paired | +0.01230 | +0.01271 |
| 8 | learned_weights | 9 | paired | -0.00642 | -0.01025 |
| 8 | stacking | 9 | paired | +0.03058 | +0.33455 |
| 8 | threshold | 9 | paired | +0.01230 | +0.01271 |
| 8 | top_k | 9 | paired | +0.01230 | +0.01271 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01538 | +0.31894 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04857 | -0.04255 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08729 | -0.07156 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.09440 | +0.11514 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.01086 | +0.03040 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.02341 | +0.04587 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05703 | -0.04824 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.8781 | 1.9030 | – | – | – |
| 2 | – | – | 0.0763 | 0.6815 | – | 25362432 | – |
| 3 | – | – | 0.0589 | 0.8408 | – | 26783744 | – |
| 4 | – | – | 2.3163 | – | backward_elimination 0.6043, best_party 0.6540, cost_aware 0.6106, diversity_selection 0.6377, dynamic_selection 1.9858, equal_weights 1.9480, exhaustive_selection 0.6896, forward_selection 0.5702, learned_weights 2.0143, stacking 1.8051, threshold 0.5546, top_k 0.5475 | 96399360 | – |
| 5 | – | – | 4.3487 | 1.3602 | – | – | – |
| 6 | – | – | 0.0730 | 0.9763 | – | 25587712 | – |
| 7 | – | – | 1.7960 | – | backward_elimination 1.2832, best_party 0.5755, cost_aware 1.2708, diversity_selection 1.1002, dynamic_selection 1.7491, equal_weights 1.9308, exhaustive_selection 1.3330, forward_selection 1.3471, learned_weights 1.8810, stacking 1.7946, threshold 1.2177, top_k 1.1145 | 92626944 | – |
| 8 | – | – | 1.8500 | – | backward_elimination 1.1223, best_party 0.5626, cost_aware 1.0978, diversity_selection 1.1180, dynamic_selection 1.7756, equal_weights 1.6933, exhaustive_selection 1.1751, forward_selection 1.1957, learned_weights 1.8480, stacking 1.6604, threshold 1.0146, top_k 1.0160 | 94437376 | – |
| 9 | – | – | 4.5387 | 1.0665 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
