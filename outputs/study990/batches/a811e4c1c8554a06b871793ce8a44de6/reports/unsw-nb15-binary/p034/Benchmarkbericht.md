# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61949 | 0.61960 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.74120 | 0.80736 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61951 | 0.61963 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77436 | 0.82685 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61951 | 0.61963 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77591 | 0.82714 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77864 | 0.82917 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61951 | 0.61963 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77197 | 0.82557 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61949 | 0.61960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61949 | 0.61960 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77002 | 0.82444 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77016 | 0.82373 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77130 | 0.82471 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61952 | 0.61963 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61978 | 0.61989 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61978 | 0.61989 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76912 | 0.82395 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.76960 | 0.82344 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.77095 | 0.82447 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.61984 | 0.61995 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.15024 | +0.20376 |
| 3 | – | 8 | paired | -0.00222 | -0.00220 |
| 4 | – | 2 | paired | +0.11914 | +0.18522 |
| 5 | backward_elimination | 9 | paired | +0.15024 | +0.20376 |
| 5 | best_party | 9 | paired | +0.15024 | +0.20376 |
| 5 | cost_aware | 9 | paired | +0.15024 | +0.20376 |
| 5 | diversity_selection | 9 | paired | -0.00222 | -0.00219 |
| 5 | dynamic_selection | 9 | paired | +0.15262 | +0.20503 |
| 5 | equal_weights | 9 | paired | -0.00222 | -0.00219 |
| 5 | exhaustive_selection | 9 | paired | +0.15024 | +0.20376 |
| 5 | forward_selection | 9 | paired | +0.15024 | +0.20376 |
| 5 | learned_weights | 9 | paired | +0.15418 | +0.20533 |
| 5 | stacking | 9 | paired | +0.15691 | +0.20736 |
| 5 | threshold | 9 | paired | -0.00222 | -0.00219 |
| 5 | top_k | 9 | paired | +0.15024 | +0.20376 |
| 6 | backward_elimination | 8 | paired | -0.00219 | -0.00217 |
| 6 | best_party | 8 | paired | -0.00222 | -0.00220 |
| 6 | cost_aware | 8 | paired | -0.00222 | -0.00220 |
| 6 | diversity_selection | 8 | paired | -0.00219 | -0.00217 |
| 6 | dynamic_selection | 8 | paired | +0.14830 | +0.20264 |
| 6 | equal_weights | 8 | paired | -0.00219 | -0.00217 |
| 6 | exhaustive_selection | 8 | paired | -0.00219 | -0.00217 |
| 6 | forward_selection | 8 | paired | -0.00219 | -0.00217 |
| 6 | learned_weights | 8 | paired | +0.14845 | +0.20193 |
| 6 | stacking | 8 | paired | +0.14959 | +0.20291 |
| 6 | threshold | 8 | paired | -0.00219 | -0.00217 |
| 6 | top_k | 8 | paired | -0.00219 | -0.00217 |
| 7 | backward_elimination | 2 | paired | -0.00222 | -0.00219 |
| 7 | best_party | 2 | paired | -0.00228 | -0.00225 |
| 7 | cost_aware | 2 | paired | -0.00228 | -0.00225 |
| 7 | diversity_selection | 2 | paired | -0.00222 | -0.00219 |
| 7 | dynamic_selection | 2 | paired | +0.14706 | +0.20181 |
| 7 | equal_weights | 2 | paired | -0.00222 | -0.00219 |
| 7 | exhaustive_selection | 2 | paired | -0.00222 | -0.00219 |
| 7 | forward_selection | 2 | paired | -0.00222 | -0.00219 |
| 7 | learned_weights | 2 | paired | +0.14754 | +0.20130 |
| 7 | stacking | 2 | paired | +0.14889 | +0.20233 |
| 7 | threshold | 2 | paired | -0.00222 | -0.00219 |
| 7 | top_k | 2 | paired | -0.00222 | -0.00219 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04861 | +0.06647 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00221 | -0.00218 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04858 | +0.06644 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00221 | -0.00218 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15180 | +0.20420 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04858 | +0.06644 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14933 | +0.20316 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04861 | +0.06647 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04861 | +0.06647 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00221 | -0.00218 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.15006 | +0.20285 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08905 | +0.12893 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04861 | +0.06647 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0397 | 0.6862 | – | 3870720 | – |
| 2 | – | – | 0.8463 | 3.1669 | – | – | – |
| 3 | – | – | 0.0368 | 3.1192 | – | 3080192 | – |
| 4 | – | – | 0.0298 | 0.6355 | – | 2703360 | – |
| 5 | – | – | 0.9347 | – | backward_elimination 0.6037, best_party 0.6422, cost_aware 0.6218, diversity_selection 3.4326, dynamic_selection 3.0783, equal_weights 3.3613, exhaustive_selection 0.6850, forward_selection 0.7171, learned_weights 2.8083, stacking 3.4519, threshold 3.2259, top_k 0.6087 | 27463680 | – |
| 6 | – | – | 0.8978 | – | backward_elimination 3.4344, best_party 2.7461, cost_aware 2.6463, diversity_selection 3.0420, dynamic_selection 3.7563, equal_weights 3.0168, exhaustive_selection 3.0399, forward_selection 3.2441, learned_weights 2.8348, stacking 3.4038, threshold 3.4436, top_k 2.6543 | 26238976 | – |
| 7 | – | – | 0.7080 | – | backward_elimination 3.4500, best_party 2.7167, cost_aware 2.7720, diversity_selection 2.8452, dynamic_selection 3.1125, equal_weights 3.1266, exhaustive_selection 3.4036, forward_selection 2.9841, learned_weights 3.7110, stacking 3.7270, threshold 3.1229, top_k 2.9918 | 24141824 | – |
| 8 | – | – | 0.9855 | 2.9578 | – | – | – |
| 9 | – | – | 0.9722 | 3.0975 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
