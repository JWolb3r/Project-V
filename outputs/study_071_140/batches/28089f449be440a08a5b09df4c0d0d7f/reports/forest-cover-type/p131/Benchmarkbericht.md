# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46765 | 0.63676 |
| 2 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 3 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58965 | 0.74291 |
| 3 | forest-cover-type | xgboost | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58745 | 0.73457 |
| 3 | forest-cover-type | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58745 | 0.73457 |
| 3 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58965 | 0.74291 |
| 3 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59015 | 0.74801 |
| 3 | forest-cover-type | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52626 | 0.73153 |
| 3 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58965 | 0.74291 |
| 3 | forest-cover-type | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58965 | 0.74291 |
| 3 | forest-cover-type | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58745 | 0.73457 |
| 3 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69561 | 0.76220 |
| 3 | forest-cover-type | xgboost | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58745 | 0.73457 |
| 3 | forest-cover-type | xgboost | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58965 | 0.74291 |
| 4 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 5 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57917 | 0.75076 |
| 5 | forest-cover-type | xgboost | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56165 | 0.73022 |
| 5 | forest-cover-type | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56165 | 0.73022 |
| 5 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57917 | 0.75076 |
| 5 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60532 | 0.75909 |
| 5 | forest-cover-type | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54833 | 0.74301 |
| 5 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57917 | 0.75076 |
| 5 | forest-cover-type | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57917 | 0.75076 |
| 5 | forest-cover-type | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56194 | 0.73119 |
| 5 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69650 | 0.77183 |
| 5 | forest-cover-type | xgboost | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56165 | 0.73022 |
| 5 | forest-cover-type | xgboost | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57917 | 0.75076 |
| 6 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62142 | 0.76314 |
| 6 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63394 | 0.76691 |
| 6 | forest-cover-type | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58148 | 0.75419 |
| 6 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63116 | 0.75430 |
| 6 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71531 | 0.77789 |
| 6 | forest-cover-type | xgboost | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 6 | forest-cover-type | xgboost | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63080 | 0.75399 |
| 7 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 8 | forest-cover-type | xgboost | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.42278 | 0.62004 |
| 9 | forest-cover-type | xgboost | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56165 | 0.73022 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.28020 | -0.17597 |
| 3 | backward_elimination | 4 | paired | -0.16292 | -0.06551 |
| 3 | best_party | 4 | paired | -0.16512 | -0.07385 |
| 3 | cost_aware | 4 | paired | -0.16512 | -0.07385 |
| 3 | diversity_selection | 4 | paired | -0.16292 | -0.06551 |
| 3 | dynamic_selection | 4 | paired | -0.16241 | -0.06041 |
| 3 | equal_weights | 4 | paired | -0.22631 | -0.07689 |
| 3 | exhaustive_selection | 4 | paired | -0.16292 | -0.06551 |
| 3 | forward_selection | 4 | paired | -0.16292 | -0.06551 |
| 3 | learned_weights | 4 | paired | -0.16512 | -0.07385 |
| 3 | stacking | 4 | paired | -0.05696 | -0.04622 |
| 3 | threshold | 4 | paired | -0.16512 | -0.07385 |
| 3 | top_k | 4 | paired | -0.16292 | -0.06551 |
| 5 | backward_elimination | 7 | paired | -0.17167 | -0.06032 |
| 5 | best_party | 7 | paired | -0.18919 | -0.08086 |
| 5 | cost_aware | 7 | paired | -0.18919 | -0.08086 |
| 5 | diversity_selection | 7 | paired | -0.17167 | -0.06032 |
| 5 | dynamic_selection | 7 | paired | -0.14551 | -0.05200 |
| 5 | equal_weights | 7 | paired | -0.20251 | -0.06807 |
| 5 | exhaustive_selection | 7 | paired | -0.17167 | -0.06032 |
| 5 | forward_selection | 7 | paired | -0.17167 | -0.06032 |
| 5 | learned_weights | 7 | paired | -0.18889 | -0.07989 |
| 5 | stacking | 7 | paired | -0.05433 | -0.03925 |
| 5 | threshold | 7 | paired | -0.18919 | -0.08086 |
| 5 | top_k | 7 | paired | -0.17167 | -0.06032 |
| 6 | backward_elimination | 2 | paired | -0.11706 | -0.05874 |
| 6 | best_party | 2 | paired | -0.11706 | -0.05874 |
| 6 | cost_aware | 2 | paired | -0.11706 | -0.05874 |
| 6 | diversity_selection | 2 | paired | -0.12643 | -0.04959 |
| 6 | dynamic_selection | 2 | paired | -0.11392 | -0.04582 |
| 6 | equal_weights | 2 | paired | -0.16638 | -0.05854 |
| 6 | exhaustive_selection | 2 | paired | -0.11706 | -0.05874 |
| 6 | forward_selection | 2 | paired | -0.11706 | -0.05874 |
| 6 | learned_weights | 2 | paired | -0.11669 | -0.05843 |
| 6 | stacking | 2 | paired | -0.03254 | -0.03484 |
| 6 | threshold | 2 | paired | -0.11706 | -0.05874 |
| 6 | top_k | 2 | paired | -0.11706 | -0.05874 |
| 8 | – | 4 | paired | -0.32979 | -0.18839 |
| 9 | – | 7 | paired | -0.18919 | -0.08086 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15367 | -0.05848 |
| xgboost | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.14062 | -0.05274 |
| xgboost | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.26639 | -0.14840 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19840 | -0.06784 |
| xgboost | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04794 | -0.04011 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15690 | -0.07073 |
| xgboost | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0358 | 0.6609 | – | – | – |
| 2 | – | – | 16.4335 | 0.7745 | – | – | – |
| 3 | – | – | 23.2215 | – | backward_elimination 1.0658, best_party 0.5252, cost_aware 0.5260, diversity_selection 1.0422, dynamic_selection 1.5795, equal_weights 1.5448, exhaustive_selection 1.0076, forward_selection 0.9989, learned_weights 1.4796, stacking 1.5116, threshold 0.5113, top_k 1.0147 | – | – |
| 4 | – | – | 15.3370 | 0.7313 | – | – | – |
| 5 | – | – | 22.4431 | – | backward_elimination 0.9898, best_party 0.5048, cost_aware 0.5107, diversity_selection 0.9874, dynamic_selection 1.5051, equal_weights 1.4610, exhaustive_selection 0.9920, forward_selection 0.9697, learned_weights 1.4677, stacking 1.4662, threshold 0.5087, top_k 0.9902 | – | – |
| 6 | – | – | 22.3262 | – | backward_elimination 0.5231, best_party 0.5106, cost_aware 0.5090, diversity_selection 1.0155, dynamic_selection 1.4870, equal_weights 1.4737, exhaustive_selection 0.5155, forward_selection 0.5164, learned_weights 1.4906, stacking 1.4799, threshold 0.5061, top_k 0.5098 | – | – |
| 7 | – | – | 16.5781 | 0.7976 | – | – | – |
| 8 | – | – | 0.0404 | 0.6544 | – | – | – |
| 9 | – | – | 0.0417 | 0.5865 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
