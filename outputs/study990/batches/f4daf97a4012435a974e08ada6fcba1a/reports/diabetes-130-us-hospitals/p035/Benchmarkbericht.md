# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.17214 | 0.17996 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18991 | 0.19619 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18991 | 0.19619 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18991 | 0.19619 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26046 | 0.26341 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18933 | 0.19718 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.21190 | 0.22052 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19682 | 0.20139 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19682 | 0.20139 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.25533 | 0.25622 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19591 | 0.20075 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19682 | 0.20139 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20558 | 0.21262 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23351 | 0.22925 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23351 | 0.22925 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29775 | 0.30079 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23066 | 0.22685 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24540 | 0.53988 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23351 | 0.22925 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24610 | 0.24755 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23351 | 0.22925 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.03202 | -0.02798 |
| 3 | – | 4 | paired | -0.02274 | -0.02191 |
| 5 | backward_elimination | 4 | paired | -0.00075 | +0.00242 |
| 5 | best_party | 4 | paired | -0.02274 | -0.02191 |
| 5 | cost_aware | 4 | paired | -0.02274 | -0.02191 |
| 5 | diversity_selection | 4 | paired | -0.00075 | +0.00242 |
| 5 | dynamic_selection | 4 | paired | +0.04781 | +0.04531 |
| 5 | equal_weights | 4 | paired | -0.00075 | +0.00242 |
| 5 | exhaustive_selection | 4 | paired | -0.00075 | +0.00242 |
| 5 | forward_selection | 4 | paired | -0.00075 | +0.00242 |
| 5 | learned_weights | 4 | paired | -0.02332 | -0.02093 |
| 5 | stacking | 4 | paired | +0.02203 | +0.32516 |
| 5 | threshold | 4 | paired | -0.00075 | +0.00242 |
| 5 | top_k | 4 | paired | -0.00075 | +0.00242 |
| 6 | backward_elimination | 7 | paired | +0.00142 | +0.00468 |
| 6 | best_party | 7 | paired | -0.00734 | -0.00655 |
| 6 | cost_aware | 7 | paired | -0.00734 | -0.00655 |
| 6 | diversity_selection | 7 | paired | +0.00142 | +0.00468 |
| 6 | dynamic_selection | 7 | paired | +0.05117 | +0.04828 |
| 6 | equal_weights | 7 | paired | +0.00142 | +0.00468 |
| 6 | exhaustive_selection | 7 | paired | +0.00142 | +0.00468 |
| 6 | forward_selection | 7 | paired | +0.00142 | +0.00468 |
| 6 | learned_weights | 7 | paired | -0.00825 | -0.00719 |
| 6 | stacking | 7 | paired | +0.03032 | +0.33460 |
| 6 | threshold | 7 | paired | -0.00734 | -0.00655 |
| 6 | top_k | 7 | paired | +0.00142 | +0.00468 |
| 8 | backward_elimination | 1 | paired | +0.00190 | +0.00465 |
| 8 | best_party | 1 | paired | -0.01068 | -0.01365 |
| 8 | cost_aware | 1 | paired | -0.01068 | -0.01365 |
| 8 | diversity_selection | 1 | paired | +0.00190 | +0.00465 |
| 8 | dynamic_selection | 1 | paired | +0.05355 | +0.05789 |
| 8 | equal_weights | 1 | paired | +0.00190 | +0.00465 |
| 8 | exhaustive_selection | 1 | paired | +0.00190 | +0.00465 |
| 8 | forward_selection | 1 | paired | +0.00190 | +0.00465 |
| 8 | learned_weights | 1 | paired | -0.01353 | -0.01605 |
| 8 | stacking | 1 | paired | +0.00120 | +0.29698 |
| 8 | threshold | 1 | paired | -0.01068 | -0.01365 |
| 8 | top_k | 1 | paired | +0.00190 | +0.00465 |
| 9 | – | 1 | paired | -0.01068 | -0.01365 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05084 | +0.05049 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.01404 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02181 | -0.02118 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01503 | -0.01472 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.01404 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00626 | -0.00593 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.00392 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01785 | +0.31891 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5309 | 1.8875 | – | – | – |
| 2 | – | – | 0.0462 | 0.9147 | – | 31055872 | – |
| 3 | – | – | 0.0431 | 0.7360 | – | 30359552 | – |
| 4 | – | – | 5.3770 | 1.2377 | – | – | – |
| 5 | – | – | 1.5133 | – | backward_elimination 1.4393, best_party 0.7542, cost_aware 0.8399, diversity_selection 1.5606, dynamic_selection 1.5655, equal_weights 1.5235, exhaustive_selection 1.4891, forward_selection 1.5747, learned_weights 1.6796, stacking 1.7269, threshold 1.8138, top_k 1.7496 | 94662656 | – |
| 6 | – | – | 1.5828 | – | backward_elimination 1.3968, best_party 0.7309, cost_aware 0.6692, diversity_selection 1.4577, dynamic_selection 1.7817, equal_weights 1.7138, exhaustive_selection 1.6889, forward_selection 1.8616, learned_weights 1.6858, stacking 1.6899, threshold 0.7601, top_k 1.4656 | 93937664 | – |
| 7 | – | – | 4.5767 | 1.2456 | – | – | – |
| 8 | – | – | 1.9487 | – | backward_elimination 1.8387, best_party 0.6808, cost_aware 0.7451, diversity_selection 1.6019, dynamic_selection 1.5492, equal_weights 1.5284, exhaustive_selection 1.4875, forward_selection 1.3940, learned_weights 1.5261, stacking 1.6156, threshold 0.8017, top_k 1.4502 | 97689600 | – |
| 9 | – | – | 0.0576 | 0.8546 | – | 29978624 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
