# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61697 | 0.81853 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56880 | 0.88046 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66586 | 0.86255 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56534 | 0.88245 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59284 | 0.84795 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61569 | 0.82716 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.57560 | 0.87980 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.63986 | 0.86387 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56808 | 0.88278 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 7 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61569 | 0.82716 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64641 | 0.85138 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.57861 | 0.88057 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66314 | 0.86188 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56260 | 0.88345 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61697 | 0.81853 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00454 | +0.01526 |
| 2 | best_party | 4 | paired | -0.04581 | -0.02975 |
| 2 | cost_aware | 4 | paired | +0.00454 | +0.01526 |
| 2 | diversity_selection | 4 | paired | +0.00454 | +0.01526 |
| 2 | dynamic_selection | 4 | paired | -0.09398 | +0.03218 |
| 2 | equal_weights | 4 | paired | +0.00454 | +0.01526 |
| 2 | exhaustive_selection | 4 | paired | +0.00454 | +0.01526 |
| 2 | forward_selection | 4 | paired | +0.00454 | +0.01526 |
| 2 | learned_weights | 4 | paired | +0.00308 | +0.01427 |
| 2 | stacking | 4 | paired | -0.09744 | +0.03417 |
| 2 | threshold | 4 | paired | +0.00454 | +0.01526 |
| 2 | top_k | 4 | paired | +0.00454 | +0.01526 |
| 5 | – | 1 | paired | -0.06409 | +0.00365 |
| 6 | backward_elimination | 3 | paired | +0.00602 | +0.01736 |
| 6 | best_party | 3 | paired | -0.03266 | -0.01073 |
| 6 | cost_aware | 3 | paired | +0.00602 | +0.01736 |
| 6 | diversity_selection | 3 | paired | +0.00602 | +0.01736 |
| 6 | dynamic_selection | 3 | paired | -0.07275 | +0.04191 |
| 6 | equal_weights | 3 | paired | +0.00602 | +0.01736 |
| 6 | exhaustive_selection | 3 | paired | +0.00602 | +0.01736 |
| 6 | forward_selection | 3 | paired | +0.00602 | +0.01736 |
| 6 | learned_weights | 3 | paired | -0.00849 | +0.02599 |
| 6 | stacking | 3 | paired | -0.08027 | +0.04490 |
| 6 | threshold | 3 | paired | +0.00602 | +0.01736 |
| 6 | top_k | 3 | paired | +0.00602 | +0.01736 |
| 7 | – | 3 | paired | -0.03266 | -0.01073 |
| 8 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 8 | best_party | 1 | paired | -0.01052 | +0.00708 |
| 8 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 8 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | dynamic_selection | 1 | paired | -0.07832 | +0.03627 |
| 8 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 8 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | learned_weights | 1 | paired | +0.00621 | +0.01758 |
| 8 | stacking | 1 | paired | -0.09433 | +0.03915 |
| 8 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 8 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 9 | – | 4 | paired | -0.04581 | -0.02975 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00027 | +0.01928 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04752 | -0.01227 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08168 | +0.03679 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02966 | -0.01113 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09068 | +0.03940 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2650 | 0.0871 | – | – | – |
| 2 | – | – | 0.1871 | – | backward_elimination 0.0988, best_party 0.0615, cost_aware 0.1136, diversity_selection 0.1019, dynamic_selection 0.1016, equal_weights 0.1314, exhaustive_selection 0.1400, forward_selection 0.1149, learned_weights 0.0888, stacking 0.1209, threshold 0.1077, top_k 0.1656 | 5410816 | – |
| 3 | – | – | 0.2551 | 0.1029 | – | – | – |
| 4 | – | – | 0.2597 | 0.0874 | – | – | – |
| 5 | – | – | 0.0263 | 0.0849 | – | 1372160 | – |
| 6 | – | – | 0.2016 | – | backward_elimination 0.1608, best_party 0.0838, cost_aware 0.1433, diversity_selection 0.1667, dynamic_selection 0.1181, equal_weights 0.0898, exhaustive_selection 0.1091, forward_selection 0.0999, learned_weights 0.1172, stacking 0.1086, threshold 0.1123, top_k 0.1083 | 6320128 | – |
| 7 | – | – | 0.0233 | 0.0823 | – | 1540096 | – |
| 8 | – | – | 0.1894 | – | backward_elimination 0.1118, best_party 0.0593, cost_aware 0.1292, diversity_selection 0.1116, dynamic_selection 0.1147, equal_weights 0.1397, exhaustive_selection 0.1149, forward_selection 0.1087, learned_weights 0.1146, stacking 0.1048, threshold 0.1147, top_k 0.0976 | 6967296 | – |
| 9 | – | – | 0.0304 | 0.0863 | – | 159744 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
