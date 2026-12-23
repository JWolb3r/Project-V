# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48528 | 0.76433 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48528 | 0.76433 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38546 | 0.74528 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38783 | 0.74379 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43213 | 0.76156 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 1 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41736 | 0.74993 |
| 2 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41576 | 0.74859 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40959 | 0.75109 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38482 | 0.74588 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.43009 | 0.75893 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 3 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |
| 4 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 5 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.35141 | 0.72649 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42166 | 0.75506 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.41431 | 0.74897 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42166 | 0.75506 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.38786 | 0.74592 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.44391 | 0.76421 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42166 | 0.75506 |
| 7 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48717 | 0.76371 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.48205 | 0.76668 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.10316 | -0.01097 |
| 1 | best_party | 2 | paired | -0.03524 | +0.00343 |
| 1 | cost_aware | 2 | paired | -0.03524 | +0.00343 |
| 1 | diversity_selection | 2 | paired | -0.10316 | -0.01097 |
| 1 | dynamic_selection | 2 | paired | -0.13506 | -0.01562 |
| 1 | equal_weights | 2 | paired | -0.10316 | -0.01097 |
| 1 | exhaustive_selection | 2 | paired | -0.10316 | -0.01097 |
| 1 | forward_selection | 2 | paired | -0.10316 | -0.01097 |
| 1 | learned_weights | 2 | paired | -0.13269 | -0.01711 |
| 1 | stacking | 2 | paired | -0.08839 | +0.00066 |
| 1 | threshold | 2 | paired | -0.10316 | -0.01097 |
| 1 | top_k | 2 | paired | -0.10316 | -0.01097 |
| 3 | backward_elimination | 8 | paired | -0.03312 | +0.00462 |
| 3 | best_party | 8 | paired | -0.03312 | +0.00462 |
| 3 | cost_aware | 8 | paired | -0.03312 | +0.00462 |
| 3 | diversity_selection | 8 | paired | -0.03312 | +0.00462 |
| 3 | dynamic_selection | 8 | paired | -0.09941 | -0.01348 |
| 3 | equal_weights | 8 | paired | -0.10558 | -0.01098 |
| 3 | exhaustive_selection | 8 | paired | -0.03312 | +0.00462 |
| 3 | forward_selection | 8 | paired | -0.03312 | +0.00462 |
| 3 | learned_weights | 8 | paired | -0.13036 | -0.01618 |
| 3 | stacking | 8 | paired | -0.08508 | -0.00313 |
| 3 | threshold | 8 | paired | -0.03312 | +0.00462 |
| 3 | top_k | 8 | paired | -0.03312 | +0.00462 |
| 4 | – | 6 | paired | -0.03418 | +0.00245 |
| 5 | – | 2 | paired | -0.16911 | -0.03441 |
| 7 | backward_elimination | 6 | paired | -0.03418 | +0.00245 |
| 7 | best_party | 6 | paired | -0.03418 | +0.00245 |
| 7 | cost_aware | 6 | paired | -0.03418 | +0.00245 |
| 7 | diversity_selection | 6 | paired | -0.09970 | -0.00620 |
| 7 | dynamic_selection | 6 | paired | -0.10704 | -0.01229 |
| 7 | equal_weights | 6 | paired | -0.09970 | -0.00620 |
| 7 | exhaustive_selection | 6 | paired | -0.03418 | +0.00245 |
| 7 | forward_selection | 6 | paired | -0.03418 | +0.00245 |
| 7 | learned_weights | 6 | paired | -0.13350 | -0.01534 |
| 7 | stacking | 6 | paired | -0.07745 | +0.00295 |
| 7 | threshold | 6 | paired | -0.09970 | -0.00620 |
| 7 | top_k | 6 | paired | -0.03418 | +0.00245 |
| 9 | – | 8 | paired | -0.03312 | +0.00462 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10281 | -0.00938 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05682 | -0.00130 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08364 | +0.00016 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05682 | -0.00130 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03418 | +0.00350 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07866 | -0.00418 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07866 | -0.00418 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05682 | -0.00130 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11384 | -0.01379 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13218 | -0.01621 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03418 | +0.00350 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05682 | -0.00130 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07880 | -0.00911 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.4939 | – | backward_elimination 3.7662, best_party 1.7398, cost_aware 1.6909, diversity_selection 3.5163, dynamic_selection 3.5953, equal_weights 3.5428, exhaustive_selection 3.4691, forward_selection 3.3914, learned_weights 3.4346, stacking 3.3965, threshold 3.2791, top_k 3.2943 | – | – |
| 2 | – | – | 18.5792 | 1.8842 | – | – | – |
| 3 | – | – | 18.7693 | – | backward_elimination 1.6832, best_party 1.5825, cost_aware 1.6156, diversity_selection 1.5647, dynamic_selection 3.4561, equal_weights 3.3890, exhaustive_selection 1.5871, forward_selection 1.5804, learned_weights 3.4871, stacking 3.5625, threshold 1.6817, top_k 1.6649 | – | – |
| 4 | – | – | 0.0206 | 1.7052 | – | – | – |
| 5 | – | – | 0.0234 | 2.1100 | – | – | – |
| 6 | – | – | 19.4366 | 1.9289 | – | – | – |
| 7 | – | – | 20.4241 | – | backward_elimination 1.6383, best_party 1.6209, cost_aware 1.6615, diversity_selection 3.5951, dynamic_selection 3.6171, equal_weights 3.6207, exhaustive_selection 1.7064, forward_selection 1.6466, learned_weights 3.5221, stacking 3.4991, threshold 3.5635, top_k 1.6889 | – | – |
| 8 | – | – | 18.2861 | 1.8778 | – | – | – |
| 9 | – | – | 0.0207 | 1.6039 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
