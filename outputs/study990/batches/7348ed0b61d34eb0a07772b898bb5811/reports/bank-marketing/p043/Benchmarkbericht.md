# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65681 | 0.87316 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64227 | 0.85945 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65681 | 0.87316 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65681 | 0.87316 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52384 | 0.88577 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.61296 | 0.87692 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65681 | 0.87316 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65681 | 0.87316 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62331 | 0.87692 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55994 | 0.88533 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64227 | 0.85945 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64552 | 0.85370 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55012 | 0.83523 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.62119 | 0.84353 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50425 | 0.88356 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58304 | 0.87902 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.58657 | 0.87935 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55400 | 0.88378 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 5 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64493 | 0.86597 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55175 | 0.85127 |
| 8 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54786 | 0.80405 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60959 | 0.81223 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51857 | 0.88367 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60101 | 0.87736 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.59743 | 0.87493 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55855 | 0.88522 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.60101 | 0.87736 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65497 | 0.86177 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00012 | +0.02886 |
| 2 | best_party | 1 | paired | -0.01465 | +0.01515 |
| 2 | cost_aware | 1 | paired | -0.00012 | +0.02886 |
| 2 | diversity_selection | 1 | paired | -0.00012 | +0.02886 |
| 2 | dynamic_selection | 1 | paired | -0.13308 | +0.04147 |
| 2 | equal_weights | 1 | paired | -0.04397 | +0.03262 |
| 2 | exhaustive_selection | 1 | paired | -0.00012 | +0.02886 |
| 2 | forward_selection | 1 | paired | -0.00012 | +0.02886 |
| 2 | learned_weights | 1 | paired | -0.03361 | +0.03262 |
| 2 | stacking | 1 | paired | -0.09699 | +0.04103 |
| 2 | threshold | 1 | paired | -0.01465 | +0.01515 |
| 2 | top_k | 1 | paired | -0.01140 | +0.00940 |
| 4 | – | 1 | paired | -0.10681 | -0.00907 |
| 5 | backward_elimination | 3 | paired | -0.00342 | +0.02809 |
| 5 | best_party | 3 | paired | -0.02716 | +0.00564 |
| 5 | cost_aware | 3 | paired | -0.00342 | +0.02809 |
| 5 | diversity_selection | 3 | paired | -0.00342 | +0.02809 |
| 5 | dynamic_selection | 3 | paired | -0.14410 | +0.04567 |
| 5 | equal_weights | 3 | paired | -0.06531 | +0.04114 |
| 5 | exhaustive_selection | 3 | paired | -0.00342 | +0.02809 |
| 5 | forward_selection | 3 | paired | -0.00342 | +0.02809 |
| 5 | learned_weights | 3 | paired | -0.06178 | +0.04147 |
| 5 | stacking | 3 | paired | -0.09435 | +0.04589 |
| 5 | threshold | 3 | paired | -0.00342 | +0.02809 |
| 5 | top_k | 3 | paired | -0.00342 | +0.02809 |
| 7 | – | 3 | paired | -0.09660 | +0.01338 |
| 8 | – | 6 | paired | -0.11492 | -0.04423 |
| 9 | backward_elimination | 6 | paired | -0.00781 | +0.01349 |
| 9 | best_party | 6 | paired | -0.05319 | -0.03605 |
| 9 | cost_aware | 6 | paired | -0.00781 | +0.01349 |
| 9 | diversity_selection | 6 | paired | -0.00781 | +0.01349 |
| 9 | dynamic_selection | 6 | paired | -0.14421 | +0.03539 |
| 9 | equal_weights | 6 | paired | -0.06177 | +0.02908 |
| 9 | exhaustive_selection | 6 | paired | -0.00781 | +0.01349 |
| 9 | forward_selection | 6 | paired | -0.00781 | +0.01349 |
| 9 | learned_weights | 6 | paired | -0.06535 | +0.02665 |
| 9 | stacking | 6 | paired | -0.10423 | +0.03693 |
| 9 | threshold | 6 | paired | -0.06177 | +0.02908 |
| 9 | top_k | 6 | paired | -0.00781 | +0.01349 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09853 | +0.04128 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03167 | -0.00509 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05358 | +0.03358 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00378 | +0.02348 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14047 | +0.04084 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00754 | +0.01699 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00378 | +0.02348 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02661 | +0.02411 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10611 | -0.01331 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00378 | +0.02348 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00378 | +0.02348 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05702 | +0.03428 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00378 | +0.02348 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2486 | 0.0851 | – | – | – |
| 2 | – | – | 0.2542 | – | backward_elimination 0.0948, best_party 0.0553, cost_aware 0.0942, diversity_selection 0.0767, dynamic_selection 0.2016, equal_weights 0.0968, exhaustive_selection 0.1237, forward_selection 0.0787, learned_weights 0.1042, stacking 0.1115, threshold 0.0464, top_k 0.0818 | 6152192 | – |
| 3 | – | – | 0.2627 | 0.1529 | – | – | – |
| 4 | – | – | 0.0258 | 0.0611 | – | 1904640 | – |
| 5 | – | – | 0.2828 | – | backward_elimination 0.0785, best_party 0.0361, cost_aware 0.0776, diversity_selection 0.0774, dynamic_selection 0.1350, equal_weights 0.0928, exhaustive_selection 0.0867, forward_selection 0.0755, learned_weights 0.1136, stacking 0.1094, threshold 0.0701, top_k 0.0718 | 5746688 | – |
| 6 | – | – | 0.2557 | 0.1226 | – | – | – |
| 7 | – | – | 0.0265 | 0.0397 | – | 548864 | – |
| 8 | – | – | 0.0237 | 0.0587 | – | 1224704 | – |
| 9 | – | – | 0.2813 | – | backward_elimination 0.0895, best_party 0.0426, cost_aware 0.0791, diversity_selection 0.1995, dynamic_selection 0.1420, equal_weights 0.1320, exhaustive_selection 0.0984, forward_selection 0.0877, learned_weights 0.1559, stacking 0.1616, threshold 0.1236, top_k 0.1020 | 5894144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
