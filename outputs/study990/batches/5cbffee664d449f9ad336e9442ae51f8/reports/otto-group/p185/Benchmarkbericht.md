# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64177 | 0.72487 |
| 1 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64215 | 0.75186 |
| 1 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67631 | 0.76067 |
| 1 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69700 | 0.76770 |
| 1 | otto-group | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 1 | otto-group | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67015 | 0.75889 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60319 | 0.70612 |
| 4 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 5 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.63222 | 0.71542 |
| 5 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64989 | 0.75307 |
| 5 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68471 | 0.76366 |
| 5 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.70401 | 0.77036 |
| 5 | otto-group | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 5 | otto-group | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67937 | 0.76236 |
| 6 | otto-group | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59623 | 0.69950 |
| 7 | otto-group | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64177 | 0.72487 |
| 8 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64180 | 0.71275 |
| 8 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.64411 | 0.74685 |
| 8 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68061 | 0.75824 |
| 8 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69711 | 0.76600 |
| 8 | otto-group | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 8 | otto-group | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67378 | 0.75654 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.03670 | -0.00840 |
| 1 | best_party | 2 | paired | -0.06508 | -0.04242 |
| 1 | cost_aware | 2 | paired | -0.03670 | -0.00840 |
| 1 | diversity_selection | 2 | paired | -0.03670 | -0.00840 |
| 1 | dynamic_selection | 2 | paired | -0.06470 | -0.01543 |
| 1 | equal_weights | 2 | paired | -0.03670 | -0.00840 |
| 1 | exhaustive_selection | 2 | paired | -0.03670 | -0.00840 |
| 1 | forward_selection | 2 | paired | -0.03670 | -0.00840 |
| 1 | learned_weights | 2 | paired | -0.03054 | -0.00663 |
| 1 | stacking | 2 | paired | -0.00984 | +0.00040 |
| 1 | threshold | 2 | paired | -0.03670 | -0.00840 |
| 1 | top_k | 2 | paired | -0.03670 | -0.00840 |
| 3 | – | 4 | paired | -0.10494 | -0.06141 |
| 5 | backward_elimination | 4 | paired | -0.02876 | -0.00517 |
| 5 | best_party | 4 | paired | -0.07591 | -0.05212 |
| 5 | cost_aware | 4 | paired | -0.02876 | -0.00517 |
| 5 | diversity_selection | 4 | paired | -0.02876 | -0.00517 |
| 5 | dynamic_selection | 4 | paired | -0.05824 | -0.01446 |
| 5 | equal_weights | 4 | paired | -0.02876 | -0.00517 |
| 5 | exhaustive_selection | 4 | paired | -0.02876 | -0.00517 |
| 5 | forward_selection | 4 | paired | -0.02876 | -0.00517 |
| 5 | learned_weights | 4 | paired | -0.02341 | -0.00388 |
| 5 | stacking | 4 | paired | -0.00411 | +0.00283 |
| 5 | threshold | 4 | paired | -0.02876 | -0.00517 |
| 5 | top_k | 4 | paired | -0.02876 | -0.00517 |
| 6 | – | 9 | paired | -0.11132 | -0.06803 |
| 7 | – | 2 | paired | -0.06508 | -0.04242 |
| 8 | backward_elimination | 9 | paired | -0.03377 | -0.01099 |
| 8 | best_party | 9 | paired | -0.06575 | -0.05478 |
| 8 | cost_aware | 9 | paired | -0.03377 | -0.01099 |
| 8 | diversity_selection | 9 | paired | -0.03377 | -0.01099 |
| 8 | dynamic_selection | 9 | paired | -0.06344 | -0.02069 |
| 8 | equal_weights | 9 | paired | -0.03377 | -0.01099 |
| 8 | exhaustive_selection | 9 | paired | -0.03377 | -0.01099 |
| 8 | forward_selection | 9 | paired | -0.03377 | -0.01099 |
| 8 | learned_weights | 9 | paired | -0.02694 | -0.00929 |
| 8 | stacking | 9 | paired | -0.01045 | -0.00154 |
| 8 | threshold | 9 | paired | -0.03377 | -0.01099 |
| 8 | top_k | 9 | paired | -0.03377 | -0.01099 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02697 | -0.00660 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09378 | -0.05729 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06213 | -0.01686 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00813 | +0.00057 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03308 | -0.00819 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06891 | -0.04977 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5858 | – | backward_elimination 6.1813, best_party 3.8051, cost_aware 7.5398, diversity_selection 6.5603, dynamic_selection 7.5349, equal_weights 5.2559, exhaustive_selection 5.1548, forward_selection 5.2731, learned_weights 5.1060, stacking 5.5060, threshold 7.5176, top_k 6.0621 | 10805248 | – |
| 2 | – | – | 0.4218 | 5.6044 | – | – | – |
| 3 | – | – | 0.1128 | 4.2463 | – | 1544192 | – |
| 4 | – | – | 0.4378 | 3.9950 | – | – | – |
| 5 | – | – | 0.6277 | – | backward_elimination 7.0516, best_party 3.7603, cost_aware 7.5188, diversity_selection 5.1426, dynamic_selection 6.5990, equal_weights 7.5090, exhaustive_selection 7.3619, forward_selection 6.7900, learned_weights 5.9349, stacking 7.6010, threshold 7.0925, top_k 6.4354 | 11116544 | – |
| 6 | – | – | 0.1049 | 3.3862 | – | 1585152 | – |
| 7 | – | – | 0.1299 | 3.2017 | – | 1740800 | – |
| 8 | – | – | 0.5371 | – | backward_elimination 7.5202, best_party 3.9255, cost_aware 7.2206, diversity_selection 7.5138, dynamic_selection 6.2753, equal_weights 6.2701, exhaustive_selection 5.0251, forward_selection 7.4715, learned_weights 7.8701, stacking 6.5570, threshold 6.0478, top_k 5.8666 | 12480512 | – |
| 9 | – | – | 0.3284 | 5.7626 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
