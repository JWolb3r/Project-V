# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 2 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41307 | 0.54468 |
| 2 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51350 | 0.65393 |
| 2 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 2 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54584 | 0.70758 |
| 2 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 2 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 2 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 2 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48662 | 0.68681 |
| 2 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65166 | 0.74895 |
| 2 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.41307 | 0.54468 |
| 2 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35751 | 0.58339 |
| 4 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53560 | 0.71210 |
| 4 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46658 | 0.58953 |
| 4 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54013 | 0.68714 |
| 4 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54013 | 0.68714 |
| 4 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54766 | 0.71218 |
| 4 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53560 | 0.71210 |
| 4 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53560 | 0.71210 |
| 4 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53560 | 0.71210 |
| 4 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52224 | 0.69085 |
| 4 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.64811 | 0.74814 |
| 4 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.46658 | 0.58953 |
| 4 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53560 | 0.71210 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44431 | 0.55398 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52724 | 0.66136 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.55002 | 0.70936 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.50554 | 0.69352 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.65575 | 0.74661 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.44431 | 0.55398 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53959 | 0.71130 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.33221 | 0.56973 |
| 8 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.32821 | 0.56432 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.13600 | -0.05365 |
| 2 | best_party | 9 | paired | -0.24925 | -0.21000 |
| 2 | cost_aware | 9 | paired | -0.14882 | -0.10076 |
| 2 | diversity_selection | 9 | paired | -0.13600 | -0.05365 |
| 2 | dynamic_selection | 9 | paired | -0.11648 | -0.04711 |
| 2 | equal_weights | 9 | paired | -0.13600 | -0.05365 |
| 2 | exhaustive_selection | 9 | paired | -0.13600 | -0.05365 |
| 2 | forward_selection | 9 | paired | -0.13600 | -0.05365 |
| 2 | learned_weights | 9 | paired | -0.17570 | -0.06787 |
| 2 | stacking | 9 | paired | -0.01066 | -0.00574 |
| 2 | threshold | 9 | paired | -0.24925 | -0.21000 |
| 2 | top_k | 9 | paired | -0.13600 | -0.05365 |
| 3 | – | 1 | paired | -0.30677 | -0.16879 |
| 4 | backward_elimination | 6 | paired | -0.13525 | -0.04541 |
| 4 | best_party | 6 | paired | -0.20427 | -0.16799 |
| 4 | cost_aware | 6 | paired | -0.13072 | -0.07038 |
| 4 | diversity_selection | 6 | paired | -0.13072 | -0.07038 |
| 4 | dynamic_selection | 6 | paired | -0.12319 | -0.04533 |
| 4 | equal_weights | 6 | paired | -0.13525 | -0.04541 |
| 4 | exhaustive_selection | 6 | paired | -0.13525 | -0.04541 |
| 4 | forward_selection | 6 | paired | -0.13525 | -0.04541 |
| 4 | learned_weights | 6 | paired | -0.14862 | -0.06666 |
| 4 | stacking | 6 | paired | -0.02274 | -0.00937 |
| 4 | threshold | 6 | paired | -0.20427 | -0.16799 |
| 4 | top_k | 6 | paired | -0.13525 | -0.04541 |
| 5 | backward_elimination | 1 | paired | -0.12469 | -0.04089 |
| 5 | best_party | 1 | paired | -0.21997 | -0.19821 |
| 5 | cost_aware | 1 | paired | -0.13704 | -0.09082 |
| 5 | diversity_selection | 1 | paired | -0.12469 | -0.04089 |
| 5 | dynamic_selection | 1 | paired | -0.11426 | -0.04282 |
| 5 | equal_weights | 1 | paired | -0.12469 | -0.04089 |
| 5 | exhaustive_selection | 1 | paired | -0.12469 | -0.04089 |
| 5 | forward_selection | 1 | paired | -0.12469 | -0.04089 |
| 5 | learned_weights | 1 | paired | -0.15874 | -0.05866 |
| 5 | stacking | 1 | paired | -0.00853 | -0.00558 |
| 5 | threshold | 1 | paired | -0.21997 | -0.19821 |
| 5 | top_k | 1 | paired | -0.12469 | -0.04089 |
| 7 | – | 9 | paired | -0.33011 | -0.18495 |
| 8 | – | 6 | paired | -0.34264 | -0.19320 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13886 | -0.08732 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.32651 | -0.18232 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13047 | -0.05497 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16102 | -0.06440 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22450 | -0.19207 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11798 | -0.04509 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22450 | -0.19207 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01397 | -0.00690 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0578 | 0.0415 | – | – | – |
| 2 | – | – | 9.1239 | – | backward_elimination 0.0634, best_party 0.0211, cost_aware 0.0396, diversity_selection 0.0555, dynamic_selection 0.0739, equal_weights 0.0526, exhaustive_selection 0.0678, forward_selection 0.0764, learned_weights 0.0906, stacking 0.0928, threshold 0.0320, top_k 0.0855 | – | – |
| 3 | – | – | 0.0055 | 0.0314 | – | – | – |
| 4 | – | – | 8.1368 | – | backward_elimination 0.0781, best_party 0.0377, cost_aware 0.0576, diversity_selection 0.0573, dynamic_selection 0.0984, equal_weights 0.1258, exhaustive_selection 0.0811, forward_selection 0.0655, learned_weights 0.0867, stacking 0.0621, threshold 0.0261, top_k 0.0617 | – | – |
| 5 | – | – | 8.1531 | – | backward_elimination 0.0633, best_party 0.0208, cost_aware 0.0428, diversity_selection 0.0541, dynamic_selection 0.0557, equal_weights 0.0572, exhaustive_selection 0.0617, forward_selection 0.0615, learned_weights 0.1608, stacking 0.0748, threshold 0.0262, top_k 0.0658 | – | – |
| 6 | – | – | 18.8420 | 0.0445 | – | – | – |
| 7 | – | – | 0.0081 | 0.0376 | – | – | – |
| 8 | – | – | 0.0072 | 0.0344 | – | – | – |
| 9 | – | – | 13.4456 | 0.0467 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
