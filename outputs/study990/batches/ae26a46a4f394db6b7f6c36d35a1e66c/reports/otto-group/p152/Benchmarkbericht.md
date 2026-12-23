# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42197 | 0.64019 |
| 2 | otto-group | neural_network | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 2 | otto-group | neural_network | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42197 | 0.64019 |
| 2 | otto-group | neural_network | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42197 | 0.64019 |
| 2 | otto-group | neural_network | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 2 | otto-group | neural_network | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.43351 | 0.67485 |
| 2 | otto-group | neural_network | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 2 | otto-group | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 2 | otto-group | neural_network | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 2 | otto-group | neural_network | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.43660 | 0.67550 |
| 2 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.52052 | 0.69845 |
| 2 | otto-group | neural_network | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.42197 | 0.64019 |
| 2 | otto-group | neural_network | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.44317 | 0.68423 |
| 3 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 4 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 5 | otto-group | neural_network | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 6 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 7 | otto-group | neural_network | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54830 | 0.72035 |
| 7 | otto-group | neural_network | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53634 | 0.71218 |
| 7 | otto-group | neural_network | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54830 | 0.72035 |
| 7 | otto-group | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55315 | 0.71202 |
| 7 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60998 | 0.73473 |
| 7 | otto-group | neural_network | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 7 | otto-group | neural_network | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55187 | 0.69990 |
| 8 | otto-group | neural_network | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54564 | 0.69255 |
| 9 | otto-group | neural_network | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54564 | 0.69255 |
| 9 | otto-group | neural_network | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54338 | 0.72043 |
| 9 | otto-group | neural_network | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |
| 9 | otto-group | neural_network | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58370 | 0.73085 |
| 9 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64706 | 0.75048 |
| 9 | otto-group | neural_network | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54564 | 0.69255 |
| 9 | otto-group | neural_network | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59340 | 0.74014 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.37604 | +0.37969 |
| 2 | backward_elimination | 6 | paired | +0.39725 | +0.42372 |
| 2 | best_party | 6 | paired | +0.37604 | +0.37969 |
| 2 | cost_aware | 6 | paired | +0.37604 | +0.37969 |
| 2 | diversity_selection | 6 | paired | +0.39725 | +0.42372 |
| 2 | dynamic_selection | 6 | paired | +0.38758 | +0.41435 |
| 2 | equal_weights | 6 | paired | +0.39725 | +0.42372 |
| 2 | exhaustive_selection | 6 | paired | +0.39725 | +0.42372 |
| 2 | forward_selection | 6 | paired | +0.39725 | +0.42372 |
| 2 | learned_weights | 6 | paired | +0.39067 | +0.41500 |
| 2 | stacking | 6 | paired | +0.47459 | +0.43794 |
| 2 | threshold | 6 | paired | +0.37604 | +0.37969 |
| 2 | top_k | 6 | paired | +0.39725 | +0.42372 |
| 5 | – | 4 | paired | +0.03324 | -0.00856 |
| 7 | backward_elimination | 4 | paired | +0.03324 | -0.00856 |
| 7 | best_party | 4 | paired | +0.03324 | -0.00856 |
| 7 | cost_aware | 4 | paired | +0.03324 | -0.00856 |
| 7 | diversity_selection | 4 | paired | +0.02966 | +0.01188 |
| 7 | dynamic_selection | 4 | paired | +0.01771 | +0.00372 |
| 7 | equal_weights | 4 | paired | +0.02966 | +0.01188 |
| 7 | exhaustive_selection | 4 | paired | +0.03324 | -0.00856 |
| 7 | forward_selection | 4 | paired | +0.03324 | -0.00856 |
| 7 | learned_weights | 4 | paired | +0.03451 | +0.00356 |
| 7 | stacking | 4 | paired | +0.09134 | +0.02626 |
| 7 | threshold | 4 | paired | +0.03324 | -0.00856 |
| 7 | top_k | 4 | paired | +0.03324 | -0.00856 |
| 8 | – | 3 | paired | +0.08010 | +0.00978 |
| 9 | backward_elimination | 3 | paired | +0.12786 | +0.05737 |
| 9 | best_party | 3 | paired | +0.08010 | +0.00978 |
| 9 | cost_aware | 3 | paired | +0.12786 | +0.05737 |
| 9 | diversity_selection | 3 | paired | +0.12786 | +0.05737 |
| 9 | dynamic_selection | 3 | paired | +0.07784 | +0.03765 |
| 9 | equal_weights | 3 | paired | +0.12786 | +0.05737 |
| 9 | exhaustive_selection | 3 | paired | +0.12786 | +0.05737 |
| 9 | forward_selection | 3 | paired | +0.12786 | +0.05737 |
| 9 | learned_weights | 3 | paired | +0.11816 | +0.04808 |
| 9 | stacking | 3 | paired | +0.18152 | +0.06771 |
| 9 | threshold | 3 | paired | +0.08010 | +0.00978 |
| 9 | top_k | 3 | paired | +0.12786 | +0.05737 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18111 | +0.15554 |
| neural_network | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17904 | +0.14283 |
| neural_network | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18492 | +0.16432 |
| neural_network | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18611 | +0.15751 |
| neural_network | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18611 | +0.15751 |
| neural_network | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16313 | +0.12697 |
| neural_network | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18492 | +0.16432 |
| neural_network | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.24915 | +0.17731 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16104 | +0.15191 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18611 | +0.15751 |
| neural_network | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16313 | +0.12697 |
| neural_network | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.18611 | +0.15751 |
| neural_network | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16313 | +0.12697 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0467 | 0.1165 | – | 1466368 | – |
| 2 | – | – | 122.5796 | – | backward_elimination 0.2104, best_party 0.0570, cost_aware 0.0573, diversity_selection 0.1540, dynamic_selection 0.1384, equal_weights 0.1744, exhaustive_selection 0.1675, forward_selection 0.1662, learned_weights 0.1690, stacking 0.3213, threshold 0.1517, top_k 0.2580 | 10911744 | – |
| 3 | – | – | 91.2920 | 0.4042 | – | – | – |
| 4 | – | – | 74.4946 | 0.1252 | – | – | – |
| 5 | – | – | 0.0349 | 0.1555 | – | 1351680 | – |
| 6 | – | – | 1.9971 | 0.1701 | – | – | – |
| 7 | – | – | 121.9058 | – | backward_elimination 0.0978, best_party 0.0870, cost_aware 0.0874, diversity_selection 0.1688, dynamic_selection 0.1881, equal_weights 0.1975, exhaustive_selection 0.0891, forward_selection 0.0909, learned_weights 0.1743, stacking 0.1788, threshold 0.0908, top_k 0.0840 | 10833920 | – |
| 8 | – | – | 0.0649 | 0.1645 | – | 1236992 | – |
| 9 | – | – | 140.2682 | – | backward_elimination 0.1816, best_party 0.1851, cost_aware 0.1742, diversity_selection 0.1781, dynamic_selection 0.1789, equal_weights 0.1734, exhaustive_selection 0.1733, forward_selection 0.1728, learned_weights 0.1736, stacking 0.1773, threshold 0.0888, top_k 0.1785 | 12083200 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
