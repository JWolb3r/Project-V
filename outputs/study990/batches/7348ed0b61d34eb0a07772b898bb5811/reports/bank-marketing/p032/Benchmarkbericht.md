# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60367 | 0.79664 |
| 3 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60544 | 0.80449 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61710 | 0.86078 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58079 | 0.87946 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61556 | 0.86608 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56105 | 0.88245 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 4 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 5 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61967 | 0.84419 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57766 | 0.88411 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.65444 | 0.85580 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55844 | 0.88510 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59432 | 0.81245 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63280 | 0.87670 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58468 | 0.88322 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62939 | 0.87482 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55953 | 0.88488 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.05911 | -0.05164 |
| 3 | – | 5 | paired | -0.04291 | -0.03340 |
| 4 | backward_elimination | 5 | paired | +0.00602 | +0.01736 |
| 4 | best_party | 5 | paired | -0.03125 | +0.02289 |
| 4 | cost_aware | 5 | paired | +0.00602 | +0.01736 |
| 4 | diversity_selection | 5 | paired | +0.00602 | +0.01736 |
| 4 | dynamic_selection | 5 | paired | -0.06756 | +0.04158 |
| 4 | equal_weights | 5 | paired | +0.00602 | +0.01736 |
| 4 | exhaustive_selection | 5 | paired | +0.00602 | +0.01736 |
| 4 | forward_selection | 5 | paired | +0.00602 | +0.01736 |
| 4 | learned_weights | 5 | paired | -0.03279 | +0.02820 |
| 4 | stacking | 5 | paired | -0.08730 | +0.04456 |
| 4 | threshold | 5 | paired | +0.00602 | +0.01736 |
| 4 | top_k | 5 | paired | +0.00602 | +0.01736 |
| 7 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 7 | best_party | 1 | paired | -0.03726 | -0.00011 |
| 7 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 7 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | dynamic_selection | 1 | paired | -0.07926 | +0.03981 |
| 7 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 7 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 7 | learned_weights | 1 | paired | -0.00249 | +0.01150 |
| 7 | stacking | 1 | paired | -0.09848 | +0.04081 |
| 7 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 7 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 8 | – | 1 | paired | -0.06261 | -0.03185 |
| 9 | backward_elimination | 6 | paired | +0.00454 | +0.01526 |
| 9 | best_party | 6 | paired | -0.02998 | +0.02842 |
| 9 | cost_aware | 6 | paired | +0.00454 | +0.01526 |
| 9 | diversity_selection | 6 | paired | +0.00454 | +0.01526 |
| 9 | dynamic_selection | 6 | paired | -0.07810 | +0.03494 |
| 9 | equal_weights | 6 | paired | +0.00454 | +0.01526 |
| 9 | exhaustive_selection | 6 | paired | +0.00454 | +0.01526 |
| 9 | forward_selection | 6 | paired | +0.00454 | +0.01526 |
| 9 | learned_weights | 6 | paired | -0.03339 | +0.02654 |
| 9 | stacking | 6 | paired | -0.10325 | +0.03660 |
| 9 | threshold | 6 | paired | +0.00454 | +0.01526 |
| 9 | top_k | 6 | paired | +0.00454 | +0.01526 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09635 | +0.04066 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02289 | +0.02208 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05488 | -0.03896 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03283 | +0.01707 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07497 | +0.03878 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2065 | 0.1433 | – | – | – |
| 2 | – | – | 0.0263 | 0.0665 | – | 36864 | – |
| 3 | – | – | 0.0233 | 0.0613 | – | 102400 | – |
| 4 | – | – | 0.2388 | – | backward_elimination 0.0751, best_party 0.0543, cost_aware 0.0598, diversity_selection 0.0759, dynamic_selection 0.0757, equal_weights 0.0610, exhaustive_selection 0.0849, forward_selection 0.0842, learned_weights 0.0813, stacking 0.0745, threshold 0.0877, top_k 0.0849 | 5804032 | – |
| 5 | – | – | 0.3220 | 0.1025 | – | – | – |
| 6 | – | – | 0.2694 | 0.0811 | – | – | – |
| 7 | – | – | 0.1985 | – | backward_elimination 0.0858, best_party 0.0482, cost_aware 0.0845, diversity_selection 0.1113, dynamic_selection 0.0814, equal_weights 0.0804, exhaustive_selection 0.0883, forward_selection 0.0747, learned_weights 0.1077, stacking 0.0708, threshold 0.0885, top_k 0.0868 | 6299648 | – |
| 8 | – | – | 0.0279 | 0.0899 | – | 942080 | – |
| 9 | – | – | 0.2118 | – | backward_elimination 0.0802, best_party 0.0643, cost_aware 0.0791, diversity_selection 0.0863, dynamic_selection 0.0825, equal_weights 0.0773, exhaustive_selection 0.0826, forward_selection 0.0824, learned_weights 0.0799, stacking 0.0948, threshold 0.0832, top_k 0.0805 | 5398528 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
