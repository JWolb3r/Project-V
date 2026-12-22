# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35751 | 0.58339 |
| 3 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41307 | 0.54468 |
| 3 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51350 | 0.65393 |
| 3 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54584 | 0.70758 |
| 3 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 3 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48662 | 0.68681 |
| 3 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65166 | 0.74895 |
| 3 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41307 | 0.54468 |
| 3 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52632 | 0.70103 |
| 4 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 4 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44431 | 0.55398 |
| 4 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52724 | 0.66136 |
| 4 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 4 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.55002 | 0.70936 |
| 4 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 4 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 4 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 4 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50554 | 0.69352 |
| 4 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.65575 | 0.74661 |
| 4 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44431 | 0.55398 |
| 4 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53959 | 0.71130 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33221 | 0.56973 |
| 7 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53560 | 0.71210 |
| 7 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46658 | 0.58953 |
| 7 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54013 | 0.68714 |
| 7 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54013 | 0.68714 |
| 7 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54766 | 0.71218 |
| 7 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53560 | 0.71210 |
| 7 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53560 | 0.71210 |
| 7 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53560 | 0.71210 |
| 7 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52224 | 0.69085 |
| 7 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64811 | 0.74814 |
| 7 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46658 | 0.58953 |
| 7 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53560 | 0.71210 |
| 8 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32821 | 0.56432 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.30677 | -0.16879 |
| 3 | backward_elimination | 9 | paired | -0.13600 | -0.05365 |
| 3 | best_party | 9 | paired | -0.24925 | -0.21000 |
| 3 | cost_aware | 9 | paired | -0.14882 | -0.10076 |
| 3 | diversity_selection | 9 | paired | -0.13600 | -0.05365 |
| 3 | dynamic_selection | 9 | paired | -0.11648 | -0.04711 |
| 3 | equal_weights | 9 | paired | -0.13600 | -0.05365 |
| 3 | exhaustive_selection | 9 | paired | -0.13600 | -0.05365 |
| 3 | forward_selection | 9 | paired | -0.13600 | -0.05365 |
| 3 | learned_weights | 9 | paired | -0.17570 | -0.06787 |
| 3 | stacking | 9 | paired | -0.01066 | -0.00574 |
| 3 | threshold | 9 | paired | -0.24925 | -0.21000 |
| 3 | top_k | 9 | paired | -0.13600 | -0.05365 |
| 4 | backward_elimination | 1 | paired | -0.12469 | -0.04089 |
| 4 | best_party | 1 | paired | -0.21997 | -0.19821 |
| 4 | cost_aware | 1 | paired | -0.13704 | -0.09082 |
| 4 | diversity_selection | 1 | paired | -0.12469 | -0.04089 |
| 4 | dynamic_selection | 1 | paired | -0.11426 | -0.04282 |
| 4 | equal_weights | 1 | paired | -0.12469 | -0.04089 |
| 4 | exhaustive_selection | 1 | paired | -0.12469 | -0.04089 |
| 4 | forward_selection | 1 | paired | -0.12469 | -0.04089 |
| 4 | learned_weights | 1 | paired | -0.15874 | -0.05866 |
| 4 | stacking | 1 | paired | -0.00853 | -0.00558 |
| 4 | threshold | 1 | paired | -0.21997 | -0.19821 |
| 4 | top_k | 1 | paired | -0.12469 | -0.04089 |
| 6 | – | 9 | paired | -0.33011 | -0.18495 |
| 7 | backward_elimination | 5 | paired | -0.13525 | -0.04541 |
| 7 | best_party | 5 | paired | -0.20427 | -0.16799 |
| 7 | cost_aware | 5 | paired | -0.13072 | -0.07038 |
| 7 | diversity_selection | 5 | paired | -0.13072 | -0.07038 |
| 7 | dynamic_selection | 5 | paired | -0.12319 | -0.04533 |
| 7 | equal_weights | 5 | paired | -0.13525 | -0.04541 |
| 7 | exhaustive_selection | 5 | paired | -0.13525 | -0.04541 |
| 7 | forward_selection | 5 | paired | -0.13525 | -0.04541 |
| 7 | learned_weights | 5 | paired | -0.14862 | -0.06666 |
| 7 | stacking | 5 | paired | -0.02274 | -0.00937 |
| 7 | threshold | 5 | paired | -0.20427 | -0.16799 |
| 7 | top_k | 5 | paired | -0.13525 | -0.04541 |
| 8 | – | 5 | paired | -0.34264 | -0.19320 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.22450 | -0.19207 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11798 | -0.04509 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13047 | -0.05497 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16102 | -0.06440 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13886 | -0.08732 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.22450 | -0.19207 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13198 | -0.04665 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01397 | -0.00690 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.32651 | -0.18232 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0627 | 0.0416 | – | – | – |
| 2 | – | – | 0.0055 | 0.0257 | – | – | – |
| 3 | – | – | 9.0931 | – | backward_elimination 0.0557, best_party 0.0188, cost_aware 0.0383, diversity_selection 0.0675, dynamic_selection 0.0721, equal_weights 0.1120, exhaustive_selection 0.0655, forward_selection 0.0701, learned_weights 0.0655, stacking 0.0616, threshold 0.0235, top_k 0.0558 | – | – |
| 4 | – | – | 8.1573 | – | backward_elimination 0.0602, best_party 0.0190, cost_aware 0.0360, diversity_selection 0.0672, dynamic_selection 0.0878, equal_weights 0.0924, exhaustive_selection 0.0903, forward_selection 0.0978, learned_weights 0.0810, stacking 0.0760, threshold 0.0479, top_k 0.1122 | – | – |
| 5 | – | – | 18.9315 | 0.0569 | – | – | – |
| 6 | – | – | 0.0058 | 0.0272 | – | – | – |
| 7 | – | – | 7.9455 | – | backward_elimination 0.1238, best_party 0.0425, cost_aware 0.0540, diversity_selection 0.0429, dynamic_selection 0.0721, equal_weights 0.0615, exhaustive_selection 0.0821, forward_selection 0.0653, learned_weights 0.0619, stacking 0.0608, threshold 0.0214, top_k 0.0552 | – | – |
| 8 | – | – | 0.0058 | 0.0315 | – | – | – |
| 9 | – | – | 13.5173 | 0.0426 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
