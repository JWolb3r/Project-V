# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25505 | 0.69172 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.64837 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25283 | 0.64837 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24449 | 0.67570 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22559 | 0.64876 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22850 | 0.66180 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25505 | 0.69172 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25505 | 0.69172 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25535 | 0.67422 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34439 | 0.72106 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25505 | 0.69172 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25505 | 0.69172 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21906 | 0.64341 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20937 | 0.61879 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22710 | 0.65495 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22378 | 0.63912 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22710 | 0.65495 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22710 | 0.65495 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22378 | 0.63912 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.20508 | 0.60025 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.19653 | 0.58572 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22378 | 0.63912 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22378 | 0.63912 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22898 | 0.66127 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29176 | 0.70767 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21642 | 0.64090 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22378 | 0.63912 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24346 | 0.69871 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24671 | 0.70981 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24671 | 0.70981 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24296 | 0.69779 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22317 | 0.65520 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24198 | 0.69489 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24346 | 0.69871 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24346 | 0.69871 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24639 | 0.70882 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32773 | 0.72810 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24301 | 0.69663 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24346 | 0.69871 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.08128 | -0.04524 |
| 2 | best_party | 1 | paired | -0.08350 | -0.08859 |
| 2 | cost_aware | 1 | paired | -0.08350 | -0.08859 |
| 2 | diversity_selection | 1 | paired | -0.09184 | -0.06126 |
| 2 | dynamic_selection | 1 | paired | -0.11074 | -0.08820 |
| 2 | equal_weights | 1 | paired | -0.10783 | -0.07516 |
| 2 | exhaustive_selection | 1 | paired | -0.08128 | -0.04524 |
| 2 | forward_selection | 1 | paired | -0.08128 | -0.04524 |
| 2 | learned_weights | 1 | paired | -0.08098 | -0.06274 |
| 2 | stacking | 1 | paired | +0.00806 | -0.01590 |
| 2 | threshold | 1 | paired | -0.08128 | -0.04524 |
| 2 | top_k | 1 | paired | -0.08128 | -0.04524 |
| 3 | – | 1 | paired | -0.11727 | -0.09354 |
| 4 | – | 9 | paired | -0.03562 | -0.08218 |
| 5 | – | 6 | paired | -0.03881 | -0.06131 |
| 7 | backward_elimination | 6 | paired | -0.04212 | -0.07714 |
| 7 | best_party | 6 | paired | -0.03881 | -0.06131 |
| 7 | cost_aware | 6 | paired | -0.03881 | -0.06131 |
| 7 | diversity_selection | 6 | paired | -0.04212 | -0.07714 |
| 7 | dynamic_selection | 6 | paired | -0.06083 | -0.11601 |
| 7 | equal_weights | 6 | paired | -0.06938 | -0.13054 |
| 7 | exhaustive_selection | 6 | paired | -0.04212 | -0.07714 |
| 7 | forward_selection | 6 | paired | -0.04212 | -0.07714 |
| 7 | learned_weights | 6 | paired | -0.03693 | -0.05500 |
| 7 | stacking | 6 | paired | +0.02585 | -0.00859 |
| 7 | threshold | 6 | paired | -0.04948 | -0.07536 |
| 7 | top_k | 6 | paired | -0.04212 | -0.07714 |
| 8 | backward_elimination | 9 | paired | -0.00153 | -0.00227 |
| 8 | best_party | 9 | paired | +0.00172 | +0.00883 |
| 8 | cost_aware | 9 | paired | +0.00172 | +0.00883 |
| 8 | diversity_selection | 9 | paired | -0.00203 | -0.00319 |
| 8 | dynamic_selection | 9 | paired | -0.02182 | -0.04578 |
| 8 | equal_weights | 9 | paired | -0.00301 | -0.00609 |
| 8 | exhaustive_selection | 9 | paired | -0.00153 | -0.00227 |
| 8 | forward_selection | 9 | paired | -0.00153 | -0.00227 |
| 8 | learned_weights | 9 | paired | +0.00140 | +0.00784 |
| 8 | stacking | 9 | paired | +0.08274 | +0.02712 |
| 8 | threshold | 9 | paired | -0.00198 | -0.00435 |
| 8 | top_k | 9 | paired | -0.00153 | -0.00227 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04533 | -0.04720 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04425 | -0.04165 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06390 | -0.07901 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.04702 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04165 | -0.04155 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03884 | -0.03663 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06007 | -0.07060 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06446 | -0.08333 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04165 | -0.04155 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04165 | -0.04155 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04020 | -0.04702 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04165 | -0.04155 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03888 | +0.00088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 182.0700 | 2.3726 | – | – | – |
| 2 | – | – | 461.6152 | – | backward_elimination 1.1686, best_party 0.8114, cost_aware 0.9270, diversity_selection 1.5743, dynamic_selection 2.4410, equal_weights 2.6151, exhaustive_selection 1.1771, forward_selection 1.1558, learned_weights 2.3644, stacking 2.5883, threshold 1.4789, top_k 1.2833 | 25563136 | – |
| 3 | – | – | 0.0573 | 0.7715 | – | 3444736 | – |
| 4 | – | – | 0.0344 | 0.6669 | – | 3379200 | – |
| 5 | – | – | 0.0244 | 0.6250 | – | 4030464 | – |
| 6 | – | – | 141.5366 | 1.6326 | – | – | – |
| 7 | – | – | 389.6398 | – | backward_elimination 1.1797, best_party 0.4443, cost_aware 0.5316, diversity_selection 1.0938, dynamic_selection 2.4659, equal_weights 2.2774, exhaustive_selection 1.1290, forward_selection 1.1196, learned_weights 2.1528, stacking 2.2671, threshold 0.7649, top_k 1.0986 | 24707072 | – |
| 8 | – | – | 515.2725 | – | backward_elimination 1.6851, best_party 0.3773, cost_aware 0.3737, diversity_selection 2.0338, dynamic_selection 2.4266, equal_weights 2.3076, exhaustive_selection 1.5900, forward_selection 1.5614, learned_weights 2.4452, stacking 2.4056, threshold 1.9695, top_k 1.6417 | 23437312 | – |
| 9 | – | – | 195.5094 | 2.2985 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
