# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63054 | 0.84552 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.63054 | 0.84552 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.59268 | 0.88068 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64692 | 0.86188 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56279 | 0.88168 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64000 | 0.86487 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.56710 | 0.87991 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64731 | 0.86940 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55450 | 0.88289 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64074 | 0.85558 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64074 | 0.85558 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64074 | 0.85558 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55743 | 0.88400 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65924 | 0.86918 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55338 | 0.88455 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57813 | 0.78315 |
| 9 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64000 | 0.86487 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 2 | best_party | 4 | paired | -0.01781 | +0.00763 |
| 2 | cost_aware | 4 | paired | -0.01781 | +0.00763 |
| 2 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | dynamic_selection | 4 | paired | -0.05567 | +0.04280 |
| 2 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 2 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | learned_weights | 4 | paired | -0.00143 | +0.02400 |
| 2 | stacking | 4 | paired | -0.08556 | +0.04379 |
| 2 | threshold | 4 | paired | +0.00602 | +0.01736 |
| 2 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 3 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 3 | best_party | 1 | paired | -0.01693 | +0.02057 |
| 3 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 3 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | dynamic_selection | 1 | paired | -0.08983 | +0.03561 |
| 3 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 3 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | learned_weights | 1 | paired | -0.00962 | +0.02510 |
| 3 | stacking | 1 | paired | -0.10243 | +0.03859 |
| 3 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 3 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 6 | – | 5 | paired | -0.02204 | +0.00730 |
| 7 | backward_elimination | 5 | paired | +0.00454 | +0.01526 |
| 7 | best_party | 5 | paired | -0.02204 | +0.00730 |
| 7 | cost_aware | 5 | paired | -0.02204 | +0.00730 |
| 7 | diversity_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | dynamic_selection | 5 | paired | -0.10535 | +0.03572 |
| 7 | equal_weights | 5 | paired | +0.00454 | +0.01526 |
| 7 | exhaustive_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | forward_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | learned_weights | 5 | paired | -0.00354 | +0.02090 |
| 7 | stacking | 5 | paired | -0.10940 | +0.03627 |
| 7 | threshold | 5 | paired | +0.00454 | +0.01526 |
| 7 | top_k | 5 | paired | +0.00454 | +0.01526 |
| 8 | – | 4 | paired | -0.07022 | -0.05474 |
| 9 | – | 1 | paired | -0.01693 | +0.02057 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08362 | +0.03804 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00486 | +0.02333 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01892 | +0.01183 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01170 | +0.01003 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09913 | +0.03955 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03639 | -0.00896 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2657 | 0.1048 | – | – | – |
| 2 | – | – | 0.2079 | – | backward_elimination 0.1025, best_party 0.0484, cost_aware 0.0626, diversity_selection 0.0867, dynamic_selection 0.0961, equal_weights 0.1026, exhaustive_selection 0.0879, forward_selection 0.0903, learned_weights 0.0910, stacking 0.0933, threshold 0.0875, top_k 0.1091 | 5906432 | – |
| 3 | – | – | 0.1926 | – | backward_elimination 0.0930, best_party 0.0411, cost_aware 0.0979, diversity_selection 0.1023, dynamic_selection 0.0887, equal_weights 0.0852, exhaustive_selection 0.0859, forward_selection 0.0909, learned_weights 0.0901, stacking 0.0884, threshold 0.0763, top_k 0.0750 | 5459968 | – |
| 4 | – | – | 0.2720 | 0.0834 | – | – | – |
| 5 | – | – | 0.2399 | 0.0768 | – | – | – |
| 6 | – | – | 0.0240 | 0.0499 | – | 40960 | – |
| 7 | – | – | 0.1930 | – | backward_elimination 0.0900, best_party 0.0352, cost_aware 0.0452, diversity_selection 0.0842, dynamic_selection 0.0739, equal_weights 0.0927, exhaustive_selection 0.0918, forward_selection 0.0791, learned_weights 0.1361, stacking 0.1007, threshold 0.1045, top_k 0.1054 | 6365184 | – |
| 8 | – | – | 0.0267 | 0.0708 | – | 884736 | – |
| 9 | – | – | 0.0277 | 0.0720 | – | 102400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
