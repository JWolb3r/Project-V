# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74528 | 0.75242 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65413 | 0.70235 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73137 | 0.73919 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73137 | 0.73919 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74123 | 0.75515 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.66941 | 0.67015 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74528 | 0.75242 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73137 | 0.73919 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75890 | 0.78183 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75853 | 0.77884 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65413 | 0.70235 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.75654 | 0.77792 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68922 | 0.69079 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63581 | 0.63677 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63581 | 0.63677 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63581 | 0.63677 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.70739 | 0.71118 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64454 | 0.64457 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.68922 | 0.69079 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63581 | 0.63677 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.71248 | 0.72003 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73958 | 0.74644 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.63581 | 0.63677 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69835 | 0.70069 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73435 | 0.80536 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47571 | 0.69454 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.55848 | 0.55967 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 8 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76498 | 0.77914 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.72441 | 0.76132 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73268 | 0.75297 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73268 | 0.75297 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74482 | 0.75829 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69655 | 0.69818 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.76498 | 0.77914 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.73268 | 0.75297 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.74834 | 0.76917 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.78884 | 0.80098 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.56642 | 0.56842 |
| 9 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.69587 | 0.69698 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | +0.12355 | +0.13060 |
| 2 | best_party | 8 | paired | +0.03240 | +0.08053 |
| 2 | cost_aware | 8 | paired | +0.10964 | +0.11737 |
| 2 | diversity_selection | 8 | paired | +0.10964 | +0.11737 |
| 2 | dynamic_selection | 8 | paired | +0.11950 | +0.13333 |
| 2 | equal_weights | 8 | paired | +0.04767 | +0.04833 |
| 2 | exhaustive_selection | 8 | paired | +0.12355 | +0.13060 |
| 2 | forward_selection | 8 | paired | +0.10964 | +0.11737 |
| 2 | learned_weights | 8 | paired | +0.13717 | +0.16001 |
| 2 | stacking | 8 | paired | +0.13680 | +0.15702 |
| 2 | threshold | 8 | paired | +0.03240 | +0.08053 |
| 2 | top_k | 8 | paired | +0.13481 | +0.15611 |
| 3 | backward_elimination | 1 | paired | +0.06716 | +0.06865 |
| 3 | best_party | 1 | paired | +0.01375 | +0.01463 |
| 3 | cost_aware | 1 | paired | +0.01375 | +0.01463 |
| 3 | diversity_selection | 1 | paired | +0.01375 | +0.01463 |
| 3 | dynamic_selection | 1 | paired | +0.08533 | +0.08904 |
| 3 | equal_weights | 1 | paired | +0.02248 | +0.02242 |
| 3 | exhaustive_selection | 1 | paired | +0.06716 | +0.06865 |
| 3 | forward_selection | 1 | paired | +0.01375 | +0.01463 |
| 3 | learned_weights | 1 | paired | +0.09042 | +0.09788 |
| 3 | stacking | 1 | paired | +0.11752 | +0.12430 |
| 3 | threshold | 1 | paired | +0.01375 | +0.01463 |
| 3 | top_k | 1 | paired | +0.07629 | +0.07855 |
| 4 | – | 8 | paired | +0.11262 | +0.18354 |
| 5 | – | 7 | paired | -0.14600 | +0.07274 |
| 6 | – | 1 | paired | -0.06358 | -0.06247 |
| 9 | backward_elimination | 7 | paired | +0.14327 | +0.15734 |
| 9 | best_party | 7 | paired | +0.10270 | +0.13952 |
| 9 | cost_aware | 7 | paired | +0.11097 | +0.13117 |
| 9 | diversity_selection | 7 | paired | +0.11097 | +0.13117 |
| 9 | dynamic_selection | 7 | paired | +0.12310 | +0.13649 |
| 9 | equal_weights | 7 | paired | +0.07483 | +0.07638 |
| 9 | exhaustive_selection | 7 | paired | +0.14327 | +0.15734 |
| 9 | forward_selection | 7 | paired | +0.11097 | +0.13117 |
| 9 | learned_weights | 7 | paired | +0.12662 | +0.14737 |
| 9 | stacking | 7 | paired | +0.16713 | +0.17918 |
| 9 | threshold | 7 | paired | -0.05529 | -0.05338 |
| 9 | top_k | 7 | paired | +0.07416 | +0.07518 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07812 | +0.08772 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10931 | +0.11962 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00305 | +0.01393 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11133 | +0.11887 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04833 | +0.04905 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07812 | +0.08772 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03232 | +0.06460 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11133 | +0.11887 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09508 | +0.10328 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04962 | +0.07823 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14048 | +0.15350 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07812 | +0.08772 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11807 | +0.13509 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0625 | 2.7542 | – | – | – |
| 2 | – | – | 1.3393 | – | backward_elimination 2.6026, best_party 0.4962, cost_aware 1.0524, diversity_selection 0.7913, dynamic_selection 3.8789, equal_weights 4.5301, exhaustive_selection 1.9187, forward_selection 0.7909, learned_weights 3.5013, stacking 3.7405, threshold 0.5664, top_k 2.7807 | 25833472 | – |
| 3 | – | – | 1.4367 | – | backward_elimination 3.2447, best_party 0.3750, cost_aware 0.4998, diversity_selection 0.4136, dynamic_selection 4.4805, equal_weights 3.8459, exhaustive_selection 2.8931, forward_selection 0.4216, learned_weights 3.9469, stacking 3.9522, threshold 0.4229, top_k 3.2953 | 24674304 | – |
| 4 | – | – | 0.0662 | 0.5296 | – | 4939776 | – |
| 5 | – | – | 0.0512 | 0.5438 | – | 2330624 | – |
| 6 | – | – | 0.0513 | 0.5342 | – | 3170304 | – |
| 7 | – | – | 1.0364 | 3.3337 | – | – | – |
| 8 | – | – | 0.8672 | 3.0200 | – | – | – |
| 9 | – | – | 1.5014 | – | backward_elimination 1.9121, best_party 0.3470, cost_aware 0.9366, diversity_selection 1.0087, dynamic_selection 5.4889, equal_weights 3.8737, exhaustive_selection 1.7110, forward_selection 0.6913, learned_weights 3.4480, stacking 3.7557, threshold 0.9481, top_k 3.0713 | 24543232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
