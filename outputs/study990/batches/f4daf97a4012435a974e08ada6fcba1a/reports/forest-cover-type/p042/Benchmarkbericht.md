# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11772 | 0.09322 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11772 | 0.09322 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13349 | 0.17194 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.09417 | 0.08451 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11975 | 0.09763 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.31139 | 0.61399 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 1 | forest-cover-type | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12481 | 0.09291 |
| 2 | forest-cover-type | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.06807 | 0.05229 |
| 3 | forest-cover-type | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.08737 | 0.11027 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13735 | 0.10563 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12365 | 0.06446 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12365 | 0.06446 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13735 | 0.10563 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13933 | 0.19042 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11116 | 0.09818 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13735 | 0.10563 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13735 | 0.10563 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12351 | 0.06496 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.33472 | 0.61881 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12365 | 0.06446 |
| 4 | forest-cover-type | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.13735 | 0.10563 |
| 5 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 6 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14559 | 0.10469 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14483 | 0.16988 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.07946 | 0.08058 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14441 | 0.10483 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.34247 | 0.61384 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14559 | 0.10469 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.17673 | 0.16184 |
| 8 | forest-cover-type | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14559 | 0.10469 |
| 9 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.00429 | +0.00327 |
| 1 | best_party | 9 | paired | -0.01137 | +0.00358 |
| 1 | cost_aware | 9 | paired | -0.01137 | +0.00358 |
| 1 | diversity_selection | 9 | paired | -0.00429 | +0.00327 |
| 1 | dynamic_selection | 9 | paired | +0.00440 | +0.08230 |
| 1 | equal_weights | 9 | paired | -0.03493 | -0.00514 |
| 1 | exhaustive_selection | 9 | paired | -0.00429 | +0.00327 |
| 1 | forward_selection | 9 | paired | -0.00429 | +0.00327 |
| 1 | learned_weights | 9 | paired | -0.00934 | +0.00799 |
| 1 | stacking | 9 | paired | +0.18229 | +0.52434 |
| 1 | threshold | 9 | paired | -0.00429 | +0.00327 |
| 1 | top_k | 9 | paired | -0.00429 | +0.00327 |
| 2 | – | 9 | paired | -0.06103 | -0.03736 |
| 3 | – | 5 | paired | -0.03743 | +0.02344 |
| 4 | backward_elimination | 5 | paired | +0.01255 | +0.01879 |
| 4 | best_party | 5 | paired | -0.00115 | -0.02237 |
| 4 | cost_aware | 5 | paired | -0.00115 | -0.02237 |
| 4 | diversity_selection | 5 | paired | +0.01255 | +0.01879 |
| 4 | dynamic_selection | 5 | paired | +0.01453 | +0.10359 |
| 4 | equal_weights | 5 | paired | -0.01364 | +0.01135 |
| 4 | exhaustive_selection | 5 | paired | +0.01255 | +0.01879 |
| 4 | forward_selection | 5 | paired | +0.01255 | +0.01879 |
| 4 | learned_weights | 5 | paired | -0.00129 | -0.02188 |
| 4 | stacking | 5 | paired | +0.20992 | +0.53197 |
| 4 | threshold | 5 | paired | -0.00115 | -0.02237 |
| 4 | top_k | 5 | paired | +0.01255 | +0.01879 |
| 7 | backward_elimination | 6 | paired | +0.04842 | +0.07304 |
| 7 | best_party | 6 | paired | +0.01728 | +0.01589 |
| 7 | cost_aware | 6 | paired | +0.04842 | +0.07304 |
| 7 | diversity_selection | 6 | paired | +0.04842 | +0.07304 |
| 7 | dynamic_selection | 6 | paired | +0.01651 | +0.08109 |
| 7 | equal_weights | 6 | paired | -0.04886 | -0.00821 |
| 7 | exhaustive_selection | 6 | paired | +0.04842 | +0.07304 |
| 7 | forward_selection | 6 | paired | +0.04842 | +0.07304 |
| 7 | learned_weights | 6 | paired | +0.01610 | +0.01604 |
| 7 | stacking | 6 | paired | +0.21416 | +0.52505 |
| 7 | threshold | 6 | paired | +0.01728 | +0.01589 |
| 7 | top_k | 6 | paired | +0.04842 | +0.07304 |
| 8 | – | 6 | paired | +0.01728 | +0.01589 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00158 | -0.00096 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01889 | +0.03170 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03248 | -0.00067 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01889 | +0.03170 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00395 | -0.00107 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.20212 | +0.52712 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01181 | +0.08899 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01196 | +0.01809 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00182 | +0.00072 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01889 | +0.03170 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01889 | +0.03170 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02706 | +0.00066 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01889 | +0.03170 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5737 | – | backward_elimination 2.2311, best_party 1.0703, cost_aware 2.9201, diversity_selection 2.9067, dynamic_selection 2.9475, equal_weights 3.9847, exhaustive_selection 1.9329, forward_selection 1.6634, learned_weights 2.7942, stacking 3.3701, threshold 2.0229, top_k 1.9530 | 19132416 | – |
| 2 | – | – | 0.2019 | 0.9280 | – | 13373440 | – |
| 3 | – | – | 0.1933 | 0.8558 | – | 13795328 | – |
| 4 | – | – | 2.9484 | – | backward_elimination 2.1006, best_party 1.0529, cost_aware 0.8751, diversity_selection 2.1657, dynamic_selection 3.2733, equal_weights 2.5127, exhaustive_selection 1.9446, forward_selection 1.7495, learned_weights 3.2633, stacking 2.6711, threshold 1.5139, top_k 1.7546 | 24526848 | – |
| 5 | – | – | 2.8106 | 1.4431 | – | – | – |
| 6 | – | – | 2.8299 | 1.5585 | – | – | – |
| 7 | – | – | 2.6560 | – | backward_elimination 1.9672, best_party 0.9711, cost_aware 1.9577, diversity_selection 2.0306, dynamic_selection 3.0491, equal_weights 2.1247, exhaustive_selection 1.9438, forward_selection 2.2687, learned_weights 2.8216, stacking 3.9853, threshold 1.3930, top_k 2.1855 | 19976192 | – |
| 8 | – | – | 0.2040 | 1.0804 | – | 13373440 | – |
| 9 | – | – | 2.6873 | 1.4671 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
