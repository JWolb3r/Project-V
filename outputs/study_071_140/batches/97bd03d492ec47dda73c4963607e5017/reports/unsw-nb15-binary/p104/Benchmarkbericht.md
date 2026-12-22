# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77491 | 0.79025 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84088 | 0.85152 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84088 | 0.85152 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86358 | 0.87482 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87730 | 0.88946 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84089 | 0.85152 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86617 | 0.87704 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 4 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85097 | 0.86110 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83887 | 0.84753 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87003 | 0.88056 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86878 | 0.87917 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87003 | 0.88056 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83888 | 0.84753 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87116 | 0.88120 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 5 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86740 | 0.87734 |
| 6 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.82541 | 0.84193 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85894 | 0.87233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81624 | 0.82825 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85894 | 0.87233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85894 | 0.87233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84438 | 0.85622 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85535 | 0.87029 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85894 | 0.87233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85894 | 0.87233 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81814 | 0.82983 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85189 | 0.86299 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84216 | 0.85363 |
| 8 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84216 | 0.85363 |
| 9 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83081 | 0.86457 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.09109 | -0.08494 |
| 4 | backward_elimination | 7 | paired | -0.01488 | -0.01404 |
| 4 | best_party | 7 | paired | -0.02496 | -0.02362 |
| 4 | cost_aware | 7 | paired | -0.02496 | -0.02362 |
| 4 | diversity_selection | 7 | paired | -0.01488 | -0.01404 |
| 4 | dynamic_selection | 7 | paired | -0.00226 | -0.00032 |
| 4 | equal_weights | 7 | paired | +0.01146 | +0.01431 |
| 4 | exhaustive_selection | 7 | paired | -0.01488 | -0.01404 |
| 4 | forward_selection | 7 | paired | -0.01488 | -0.01404 |
| 4 | learned_weights | 7 | paired | -0.02495 | -0.02362 |
| 4 | stacking | 7 | paired | +0.00033 | +0.00190 |
| 4 | threshold | 7 | paired | -0.01488 | -0.01404 |
| 4 | top_k | 7 | paired | -0.01488 | -0.01404 |
| 5 | backward_elimination | 3 | paired | +0.00139 | +0.00214 |
| 5 | best_party | 3 | paired | -0.02714 | -0.02767 |
| 5 | cost_aware | 3 | paired | +0.00139 | +0.00214 |
| 5 | diversity_selection | 3 | paired | +0.00402 | +0.00537 |
| 5 | dynamic_selection | 3 | paired | +0.00277 | +0.00398 |
| 5 | equal_weights | 3 | paired | +0.00402 | +0.00537 |
| 5 | exhaustive_selection | 3 | paired | +0.00139 | +0.00214 |
| 5 | forward_selection | 3 | paired | +0.00139 | +0.00214 |
| 5 | learned_weights | 3 | paired | -0.02713 | -0.02766 |
| 5 | stacking | 3 | paired | +0.00515 | +0.00601 |
| 5 | threshold | 3 | paired | +0.00139 | +0.00214 |
| 5 | top_k | 3 | paired | +0.00139 | +0.00214 |
| 6 | – | 1 | paired | -0.04077 | -0.03347 |
| 8 | backward_elimination | 1 | paired | -0.00724 | -0.00306 |
| 8 | best_party | 1 | paired | -0.04994 | -0.04714 |
| 8 | cost_aware | 1 | paired | -0.00724 | -0.00306 |
| 8 | diversity_selection | 1 | paired | -0.00724 | -0.00306 |
| 8 | dynamic_selection | 1 | paired | -0.02180 | -0.01917 |
| 8 | equal_weights | 1 | paired | -0.01083 | -0.00510 |
| 8 | exhaustive_selection | 1 | paired | -0.00724 | -0.00306 |
| 8 | forward_selection | 1 | paired | -0.00724 | -0.00306 |
| 8 | learned_weights | 1 | paired | -0.04804 | -0.04556 |
| 8 | stacking | 1 | paired | -0.01429 | -0.01240 |
| 8 | threshold | 1 | paired | -0.02402 | -0.02176 |
| 8 | top_k | 1 | paired | -0.02402 | -0.02176 |
| 9 | – | 7 | paired | -0.03503 | -0.01057 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00691 | -0.00498 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05563 | -0.04299 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01250 | -0.01122 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00691 | -0.00498 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03402 | -0.03281 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01027 | -0.00818 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00691 | -0.00498 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01250 | -0.01122 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00155 | +0.00486 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00603 | -0.00391 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00294 | -0.00150 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03338 | -0.03228 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00710 | -0.00517 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9582 | 0.4183 | – | – | – |
| 2 | – | – | 0.0068 | 0.1562 | – | – | – |
| 3 | – | – | 5.8130 | 0.4991 | – | – | – |
| 4 | – | – | 4.6835 | – | backward_elimination 0.4480, best_party 0.3036, cost_aware 0.3232, diversity_selection 0.4874, dynamic_selection 0.6096, equal_weights 0.5602, exhaustive_selection 0.6624, forward_selection 0.5542, learned_weights 0.6855, stacking 0.5103, threshold 0.4465, top_k 0.4139 | – | – |
| 5 | – | – | 5.7507 | – | backward_elimination 0.4221, best_party 0.4237, cost_aware 0.4530, diversity_selection 0.5660, dynamic_selection 0.5519, equal_weights 0.5796, exhaustive_selection 0.4783, forward_selection 0.5503, learned_weights 0.6794, stacking 0.5720, threshold 0.4088, top_k 0.4211 | – | – |
| 6 | – | – | 0.0085 | 0.1337 | – | – | – |
| 7 | – | – | 10.4009 | 0.4073 | – | – | – |
| 8 | – | – | 1.9290 | – | backward_elimination 0.4905, best_party 0.3569, cost_aware 0.4805, diversity_selection 0.4805, dynamic_selection 0.7571, equal_weights 0.6785, exhaustive_selection 0.5299, forward_selection 0.4261, learned_weights 0.6004, stacking 0.5769, threshold 0.4959, top_k 0.4794 | – | – |
| 9 | – | – | 0.0082 | 0.1365 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
