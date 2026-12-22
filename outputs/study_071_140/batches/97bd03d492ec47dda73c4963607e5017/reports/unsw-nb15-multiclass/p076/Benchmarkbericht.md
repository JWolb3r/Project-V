# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40104 | 0.73724 |
| 2 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38507 | 0.72734 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39416 | 0.73763 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41398 | 0.74141 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42743 | 0.76516 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40379 | 0.73978 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40364 | 0.74086 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33912 | 0.71096 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35918 | 0.73204 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.43815 | 0.75880 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41128 | 0.74463 |
| 5 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 6 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39851 | 0.74320 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36378 | 0.72922 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37541 | 0.73548 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39578 | 0.73527 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.42175 | 0.75711 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.39431 | 0.73799 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40199 | 0.73868 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.01072 | -0.00836 |
| 2 | – | 8 | paired | +0.01758 | -0.00288 |
| 3 | backward_elimination | 8 | paired | +0.01758 | -0.00288 |
| 3 | best_party | 8 | paired | +0.01758 | -0.00288 |
| 3 | cost_aware | 8 | paired | +0.01758 | -0.00288 |
| 3 | diversity_selection | 8 | paired | +0.01758 | -0.00288 |
| 3 | dynamic_selection | 8 | paired | -0.00098 | -0.01641 |
| 3 | equal_weights | 8 | paired | +0.00810 | -0.00612 |
| 3 | exhaustive_selection | 8 | paired | +0.01758 | -0.00288 |
| 3 | forward_selection | 8 | paired | +0.01758 | -0.00288 |
| 3 | learned_weights | 8 | paired | +0.02793 | -0.00233 |
| 3 | stacking | 8 | paired | +0.04138 | +0.02142 |
| 3 | threshold | 8 | paired | +0.01773 | -0.00397 |
| 3 | top_k | 8 | paired | +0.01758 | -0.00288 |
| 4 | backward_elimination | 6 | paired | +0.03584 | -0.00009 |
| 4 | best_party | 6 | paired | +0.03584 | -0.00009 |
| 4 | cost_aware | 6 | paired | +0.03584 | -0.00009 |
| 4 | diversity_selection | 6 | paired | +0.03584 | -0.00009 |
| 4 | dynamic_selection | 6 | paired | -0.03631 | -0.03376 |
| 4 | equal_weights | 6 | paired | -0.01625 | -0.01268 |
| 4 | exhaustive_selection | 6 | paired | +0.03584 | -0.00009 |
| 4 | forward_selection | 6 | paired | +0.03584 | -0.00009 |
| 4 | learned_weights | 6 | paired | +0.03584 | -0.00009 |
| 4 | stacking | 6 | paired | +0.06271 | +0.01408 |
| 4 | threshold | 6 | paired | +0.03584 | -0.00009 |
| 4 | top_k | 6 | paired | +0.03584 | -0.00009 |
| 7 | – | 6 | paired | +0.02308 | -0.00152 |
| 9 | backward_elimination | 5 | paired | +0.01167 | -0.00692 |
| 9 | best_party | 5 | paired | +0.01167 | -0.00692 |
| 9 | cost_aware | 5 | paired | +0.01167 | -0.00692 |
| 9 | diversity_selection | 5 | paired | +0.01167 | -0.00692 |
| 9 | dynamic_selection | 5 | paired | -0.02654 | -0.01638 |
| 9 | equal_weights | 5 | paired | -0.01492 | -0.01012 |
| 9 | exhaustive_selection | 5 | paired | +0.01167 | -0.00692 |
| 9 | forward_selection | 5 | paired | +0.01167 | -0.00692 |
| 9 | learned_weights | 5 | paired | +0.00545 | -0.01033 |
| 9 | stacking | 5 | paired | +0.03143 | +0.01151 |
| 9 | threshold | 5 | paired | +0.00399 | -0.00761 |
| 9 | top_k | 5 | paired | +0.01167 | -0.00692 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02128 | -0.02218 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04517 | +0.01567 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01919 | -0.00389 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00769 | -0.00964 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02308 | -0.00425 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01713 | -0.00425 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02170 | -0.00329 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0624 | 0.9942 | – | – | – |
| 2 | – | – | 0.0418 | 1.0226 | – | – | – |
| 3 | – | – | 12.8942 | – | backward_elimination 1.1720, best_party 1.0046, cost_aware 0.9837, diversity_selection 0.9478, dynamic_selection 2.8687, equal_weights 2.8185, exhaustive_selection 0.9599, forward_selection 0.9411, learned_weights 2.7589, stacking 2.7061, threshold 1.8947, top_k 0.9325 | – | – |
| 4 | – | – | 12.8384 | – | backward_elimination 0.9006, best_party 0.8883, cost_aware 0.8762, diversity_selection 0.8545, dynamic_selection 2.8340, equal_weights 2.8700, exhaustive_selection 0.8639, forward_selection 0.8614, learned_weights 2.9715, stacking 2.9545, threshold 0.8519, top_k 0.8637 | – | – |
| 5 | – | – | 5.4527 | 1.1399 | – | – | – |
| 6 | – | – | 5.4861 | 1.1232 | – | – | – |
| 7 | – | – | 0.0380 | 1.0770 | – | – | – |
| 8 | – | – | 5.3825 | 1.1446 | – | – | – |
| 9 | – | – | 12.5860 | – | backward_elimination 0.9828, best_party 0.9853, cost_aware 0.9186, diversity_selection 0.9129, dynamic_selection 2.9056, equal_weights 2.8733, exhaustive_selection 1.0572, forward_selection 0.9704, learned_weights 2.8307, stacking 2.8793, threshold 1.8941, top_k 0.9633 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
