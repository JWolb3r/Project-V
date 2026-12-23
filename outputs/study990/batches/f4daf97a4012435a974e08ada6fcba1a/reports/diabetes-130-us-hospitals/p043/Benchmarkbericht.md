# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15324 | 0.16646 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13814 | 0.15350 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33492 | 0.34742 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.11864 | 0.14061 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27248 | 0.27388 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27875 | 0.28251 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.18494 | 0.18513 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28785 | 0.29026 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.10242 | 0.13084 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.17684 | 0.17902 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23501 | 0.54254 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.20841 | 0.21203 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.14337 | 0.15873 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29781 | 0.29810 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35314 | 0.37772 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15903 | 0.16422 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29132 | 0.29106 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23936 | 0.53895 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30855 | 0.31831 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.05092 | -0.04148 |
| 3 | – | 1 | paired | -0.10605 | -0.08940 |
| 5 | backward_elimination | 4 | paired | +0.06611 | +0.06441 |
| 5 | best_party | 4 | paired | +0.06611 | +0.06441 |
| 5 | cost_aware | 4 | paired | +0.06611 | +0.06441 |
| 5 | diversity_selection | 4 | paired | +0.06611 | +0.06441 |
| 5 | dynamic_selection | 4 | paired | +0.12227 | +0.12931 |
| 5 | equal_weights | 4 | paired | -0.09401 | -0.07749 |
| 5 | exhaustive_selection | 4 | paired | +0.06611 | +0.06441 |
| 5 | forward_selection | 4 | paired | +0.06611 | +0.06441 |
| 5 | learned_weights | 4 | paired | +0.05983 | +0.05577 |
| 5 | stacking | 4 | paired | +0.02203 | +0.32516 |
| 5 | threshold | 4 | paired | +0.06611 | +0.06441 |
| 5 | top_k | 4 | paired | +0.06611 | +0.06441 |
| 6 | backward_elimination | 9 | paired | +0.00425 | +0.00409 |
| 6 | best_party | 9 | paired | -0.01922 | -0.02281 |
| 6 | cost_aware | 9 | paired | +0.00425 | +0.00409 |
| 6 | diversity_selection | 9 | paired | +0.00425 | +0.00409 |
| 6 | dynamic_selection | 9 | paired | +0.08369 | +0.08232 |
| 6 | equal_weights | 9 | paired | -0.10174 | -0.07710 |
| 6 | exhaustive_selection | 9 | paired | +0.00425 | +0.00409 |
| 6 | forward_selection | 9 | paired | +0.00425 | +0.00409 |
| 6 | learned_weights | 9 | paired | -0.02732 | -0.02892 |
| 6 | stacking | 9 | paired | +0.03085 | +0.33460 |
| 6 | threshold | 9 | paired | +0.00425 | +0.00409 |
| 6 | top_k | 9 | paired | +0.00425 | +0.00409 |
| 7 | – | 4 | paired | -0.06927 | -0.05938 |
| 8 | backward_elimination | 1 | paired | +0.06436 | +0.07541 |
| 8 | best_party | 1 | paired | +0.06436 | +0.07541 |
| 8 | cost_aware | 1 | paired | +0.06436 | +0.07541 |
| 8 | diversity_selection | 1 | paired | +0.05361 | +0.05520 |
| 8 | dynamic_selection | 1 | paired | +0.10894 | +0.13481 |
| 8 | equal_weights | 1 | paired | -0.08517 | -0.07868 |
| 8 | exhaustive_selection | 1 | paired | +0.06436 | +0.07541 |
| 8 | forward_selection | 1 | paired | +0.06436 | +0.07541 |
| 8 | learned_weights | 1 | paired | +0.04712 | +0.04815 |
| 8 | stacking | 1 | paired | -0.00484 | +0.29605 |
| 8 | threshold | 1 | paired | +0.06436 | +0.07541 |
| 8 | top_k | 1 | paired | +0.06436 | +0.07541 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03708 | +0.03900 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.10497 | +0.11548 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01602 | +0.31860 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02654 | +0.02500 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04797 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09364 | -0.07776 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07541 | -0.06342 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04132 | +0.04123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.7317 | 1.8167 | – | – | – |
| 2 | – | – | 0.0457 | 0.6708 | – | 30318592 | – |
| 3 | – | – | 0.0474 | 0.5420 | – | 29757440 | – |
| 4 | – | – | 4.7016 | 1.0684 | – | – | – |
| 5 | – | – | 1.8542 | – | backward_elimination 0.5824, best_party 0.5091, cost_aware 0.6607, diversity_selection 0.5306, dynamic_selection 1.5870, equal_weights 1.6680, exhaustive_selection 0.5607, forward_selection 0.5405, learned_weights 1.7402, stacking 1.6016, threshold 0.5335, top_k 0.5365 | 93286400 | – |
| 6 | – | – | 1.5916 | – | backward_elimination 1.1966, best_party 0.6544, cost_aware 1.1252, diversity_selection 1.1233, dynamic_selection 1.8346, equal_weights 1.8926, exhaustive_selection 1.2516, forward_selection 1.0554, learned_weights 1.6887, stacking 1.5825, threshold 1.1396, top_k 1.1802 | 94846976 | – |
| 7 | – | – | 0.0490 | 0.7026 | – | 29990912 | – |
| 8 | – | – | 2.3632 | – | backward_elimination 0.5259, best_party 0.4862, cost_aware 0.4754, diversity_selection 0.9959, dynamic_selection 1.5719, equal_weights 1.7004, exhaustive_selection 0.4724, forward_selection 0.4760, learned_weights 1.6244, stacking 1.7040, threshold 0.5406, top_k 0.5094 | 98238464 | – |
| 9 | – | – | 4.4345 | 1.2066 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
