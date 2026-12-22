# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46765 | 0.63676 |
| 2 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.62142 | 0.76314 |
| 2 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63394 | 0.76691 |
| 2 | forest-cover-type | xgboost | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58148 | 0.75419 |
| 2 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63116 | 0.75430 |
| 2 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.71531 | 0.77789 |
| 2 | forest-cover-type | xgboost | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 2 | forest-cover-type | xgboost | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.63080 | 0.75399 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58965 | 0.74291 |
| 4 | forest-cover-type | xgboost | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58745 | 0.73457 |
| 4 | forest-cover-type | xgboost | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58745 | 0.73457 |
| 4 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58965 | 0.74291 |
| 4 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.59015 | 0.74801 |
| 4 | forest-cover-type | xgboost | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.52626 | 0.73153 |
| 4 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58965 | 0.74291 |
| 4 | forest-cover-type | xgboost | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58965 | 0.74291 |
| 4 | forest-cover-type | xgboost | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58745 | 0.73457 |
| 4 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69561 | 0.76220 |
| 4 | forest-cover-type | xgboost | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58745 | 0.73457 |
| 4 | forest-cover-type | xgboost | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.58965 | 0.74291 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.42278 | 0.62004 |
| 7 | forest-cover-type | xgboost | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56165 | 0.73022 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57917 | 0.75076 |
| 9 | forest-cover-type | xgboost | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56165 | 0.73022 |
| 9 | forest-cover-type | xgboost | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56165 | 0.73022 |
| 9 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57917 | 0.75076 |
| 9 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60532 | 0.75909 |
| 9 | forest-cover-type | xgboost | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.54833 | 0.74301 |
| 9 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57917 | 0.75076 |
| 9 | forest-cover-type | xgboost | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57917 | 0.75076 |
| 9 | forest-cover-type | xgboost | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56194 | 0.73119 |
| 9 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69650 | 0.77183 |
| 9 | forest-cover-type | xgboost | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.56165 | 0.73022 |
| 9 | forest-cover-type | xgboost | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.57917 | 0.75076 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.28020 | -0.17597 |
| 2 | backward_elimination | 3 | paired | -0.11706 | -0.05874 |
| 2 | best_party | 3 | paired | -0.11706 | -0.05874 |
| 2 | cost_aware | 3 | paired | -0.11706 | -0.05874 |
| 2 | diversity_selection | 3 | paired | -0.12643 | -0.04959 |
| 2 | dynamic_selection | 3 | paired | -0.11392 | -0.04582 |
| 2 | equal_weights | 3 | paired | -0.16638 | -0.05854 |
| 2 | exhaustive_selection | 3 | paired | -0.11706 | -0.05874 |
| 2 | forward_selection | 3 | paired | -0.11706 | -0.05874 |
| 2 | learned_weights | 3 | paired | -0.11669 | -0.05843 |
| 2 | stacking | 3 | paired | -0.03254 | -0.03484 |
| 2 | threshold | 3 | paired | -0.11706 | -0.05874 |
| 2 | top_k | 3 | paired | -0.11706 | -0.05874 |
| 4 | backward_elimination | 5 | paired | -0.16292 | -0.06551 |
| 4 | best_party | 5 | paired | -0.16512 | -0.07385 |
| 4 | cost_aware | 5 | paired | -0.16512 | -0.07385 |
| 4 | diversity_selection | 5 | paired | -0.16292 | -0.06551 |
| 4 | dynamic_selection | 5 | paired | -0.16241 | -0.06041 |
| 4 | equal_weights | 5 | paired | -0.22631 | -0.07689 |
| 4 | exhaustive_selection | 5 | paired | -0.16292 | -0.06551 |
| 4 | forward_selection | 5 | paired | -0.16292 | -0.06551 |
| 4 | learned_weights | 5 | paired | -0.16512 | -0.07385 |
| 4 | stacking | 5 | paired | -0.05696 | -0.04622 |
| 4 | threshold | 5 | paired | -0.16512 | -0.07385 |
| 4 | top_k | 5 | paired | -0.16292 | -0.06551 |
| 6 | – | 5 | paired | -0.32979 | -0.18839 |
| 7 | – | 8 | paired | -0.18919 | -0.08086 |
| 9 | backward_elimination | 8 | paired | -0.17167 | -0.06032 |
| 9 | best_party | 8 | paired | -0.18919 | -0.08086 |
| 9 | cost_aware | 8 | paired | -0.18919 | -0.08086 |
| 9 | diversity_selection | 8 | paired | -0.17167 | -0.06032 |
| 9 | dynamic_selection | 8 | paired | -0.14551 | -0.05200 |
| 9 | equal_weights | 8 | paired | -0.20251 | -0.06807 |
| 9 | exhaustive_selection | 8 | paired | -0.17167 | -0.06032 |
| 9 | forward_selection | 8 | paired | -0.17167 | -0.06032 |
| 9 | learned_weights | 8 | paired | -0.18889 | -0.07989 |
| 9 | stacking | 8 | paired | -0.05433 | -0.03925 |
| 9 | threshold | 8 | paired | -0.18919 | -0.08086 |
| 9 | top_k | 8 | paired | -0.17167 | -0.06032 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26639 | -0.14840 |
| xgboost | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15690 | -0.07073 |
| xgboost | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04794 | -0.04011 |
| xgboost | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15712 | -0.07115 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15055 | -0.06152 |
| xgboost | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19840 | -0.06784 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14062 | -0.05274 |
| xgboost | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15367 | -0.05848 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0470 | 0.6871 | – | – | – |
| 2 | – | – | 23.7603 | – | backward_elimination 0.5324, best_party 0.5204, cost_aware 0.5164, diversity_selection 0.9953, dynamic_selection 1.4993, equal_weights 1.4725, exhaustive_selection 0.5201, forward_selection 0.5127, learned_weights 1.4766, stacking 1.5057, threshold 0.5203, top_k 0.5075 | – | – |
| 3 | – | – | 15.4750 | 0.7373 | – | – | – |
| 4 | – | – | 24.0223 | – | backward_elimination 1.0144, best_party 0.5047, cost_aware 0.5006, diversity_selection 0.9911, dynamic_selection 1.5698, equal_weights 1.4775, exhaustive_selection 1.0436, forward_selection 1.0442, learned_weights 1.5508, stacking 1.5790, threshold 0.5300, top_k 1.0463 | – | – |
| 5 | – | – | 15.5034 | 0.7155 | – | – | – |
| 6 | – | – | 0.0476 | 0.7114 | – | – | – |
| 7 | – | – | 0.0373 | 0.5909 | – | – | – |
| 8 | – | – | 15.7357 | 0.6221 | – | – | – |
| 9 | – | – | 18.8030 | – | backward_elimination 0.9997, best_party 0.5140, cost_aware 0.5147, diversity_selection 0.9824, dynamic_selection 1.5507, equal_weights 1.5433, exhaustive_selection 1.0178, forward_selection 1.0249, learned_weights 1.5454, stacking 1.5442, threshold 0.5281, top_k 1.0198 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
