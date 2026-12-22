# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28570 | 0.42445 |
| 3 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 4 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46645 | 0.63769 |
| 4 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34520 | 0.52553 |
| 4 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46645 | 0.63769 |
| 4 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46645 | 0.63769 |
| 4 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52772 | 0.69796 |
| 4 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42003 | 0.64657 |
| 4 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46645 | 0.63769 |
| 4 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46645 | 0.63769 |
| 4 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40225 | 0.60302 |
| 4 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64416 | 0.74087 |
| 4 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34520 | 0.52553 |
| 4 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45466 | 0.63373 |
| 5 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 5 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39441 | 0.56141 |
| 5 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 5 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 5 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52096 | 0.69611 |
| 5 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40336 | 0.63559 |
| 5 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 5 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 5 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44428 | 0.63316 |
| 5 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64690 | 0.74257 |
| 5 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39441 | 0.56141 |
| 5 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47332 | 0.67106 |
| 6 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 7 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28200 | 0.44869 |
| 8 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46450 | 0.64375 |
| 8 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33585 | 0.48069 |
| 8 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46586 | 0.64003 |
| 8 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46450 | 0.64375 |
| 8 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51237 | 0.69247 |
| 8 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44064 | 0.64876 |
| 8 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46450 | 0.64375 |
| 8 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46450 | 0.64375 |
| 8 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40897 | 0.59260 |
| 8 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65319 | 0.74911 |
| 8 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43338 | 0.60924 |
| 8 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46450 | 0.64375 |
| 9 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.17739 | 0.45394 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.38515 | -0.33306 |
| 4 | backward_elimination | 3 | paired | -0.20440 | -0.11983 |
| 4 | best_party | 3 | paired | -0.32565 | -0.23198 |
| 4 | cost_aware | 3 | paired | -0.20440 | -0.11983 |
| 4 | diversity_selection | 3 | paired | -0.20440 | -0.11983 |
| 4 | dynamic_selection | 3 | paired | -0.14313 | -0.05955 |
| 4 | equal_weights | 3 | paired | -0.25082 | -0.11094 |
| 4 | exhaustive_selection | 3 | paired | -0.20440 | -0.11983 |
| 4 | forward_selection | 3 | paired | -0.20440 | -0.11983 |
| 4 | learned_weights | 3 | paired | -0.26860 | -0.15449 |
| 4 | stacking | 3 | paired | -0.02669 | -0.01665 |
| 4 | threshold | 3 | paired | -0.32565 | -0.23198 |
| 4 | top_k | 3 | paired | -0.21619 | -0.12379 |
| 5 | backward_elimination | 1 | paired | -0.19097 | -0.08112 |
| 5 | best_party | 1 | paired | -0.26987 | -0.19077 |
| 5 | cost_aware | 1 | paired | -0.19097 | -0.08112 |
| 5 | diversity_selection | 1 | paired | -0.19097 | -0.08112 |
| 5 | dynamic_selection | 1 | paired | -0.14332 | -0.05608 |
| 5 | equal_weights | 1 | paired | -0.26092 | -0.11660 |
| 5 | exhaustive_selection | 1 | paired | -0.19097 | -0.08112 |
| 5 | forward_selection | 1 | paired | -0.19097 | -0.08112 |
| 5 | learned_weights | 1 | paired | -0.22000 | -0.11902 |
| 5 | stacking | 1 | paired | -0.01738 | -0.00962 |
| 5 | threshold | 1 | paired | -0.26987 | -0.19077 |
| 5 | top_k | 1 | paired | -0.19097 | -0.08112 |
| 7 | – | 1 | paired | -0.38228 | -0.30349 |
| 8 | backward_elimination | 6 | paired | -0.19781 | -0.11094 |
| 8 | best_party | 6 | paired | -0.32647 | -0.27400 |
| 8 | cost_aware | 6 | paired | -0.19645 | -0.11466 |
| 8 | diversity_selection | 6 | paired | -0.19781 | -0.11094 |
| 8 | dynamic_selection | 6 | paired | -0.14995 | -0.06222 |
| 8 | equal_weights | 6 | paired | -0.22167 | -0.10593 |
| 8 | exhaustive_selection | 6 | paired | -0.19781 | -0.11094 |
| 8 | forward_selection | 6 | paired | -0.19781 | -0.11094 |
| 8 | learned_weights | 6 | paired | -0.25335 | -0.16209 |
| 8 | stacking | 6 | paired | -0.00913 | -0.00558 |
| 8 | threshold | 6 | paired | -0.22893 | -0.14544 |
| 8 | top_k | 6 | paired | -0.19781 | -0.11094 |
| 9 | – | 6 | paired | -0.48493 | -0.30074 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24732 | -0.14520 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19727 | -0.10520 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.41745 | -0.31243 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01773 | -0.01061 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.27482 | -0.18940 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20166 | -0.10528 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24447 | -0.11116 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14546 | -0.05928 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.30733 | -0.23225 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19773 | -0.10396 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.0340 | 0.0445 | – | – | – |
| 2 | – | – | 0.0049 | 0.0240 | – | – | – |
| 3 | – | – | 12.2214 | 0.0455 | – | – | – |
| 4 | – | – | 7.1864 | – | backward_elimination 0.0430, best_party 0.0154, cost_aware 0.0413, diversity_selection 0.0406, dynamic_selection 0.0780, equal_weights 0.0659, exhaustive_selection 0.0400, forward_selection 0.0447, learned_weights 0.0843, stacking 0.0682, threshold 0.0143, top_k 0.0445 | – | – |
| 5 | – | – | 6.3340 | – | backward_elimination 0.0430, best_party 0.0151, cost_aware 0.0431, diversity_selection 0.0415, dynamic_selection 0.0705, equal_weights 0.0680, exhaustive_selection 0.0402, forward_selection 0.0398, learned_weights 0.0658, stacking 0.0688, threshold 0.0160, top_k 0.0441 | – | – |
| 6 | – | – | 12.1833 | 0.0430 | – | – | – |
| 7 | – | – | 0.0045 | 0.0237 | – | – | – |
| 8 | – | – | 6.5459 | – | backward_elimination 0.0562, best_party 0.0149, cost_aware 0.0403, diversity_selection 0.0743, dynamic_selection 0.0753, equal_weights 0.0726, exhaustive_selection 0.0692, forward_selection 0.0580, learned_weights 0.0874, stacking 0.0777, threshold 0.0284, top_k 0.0539 | – | – |
| 9 | – | – | 0.0045 | 0.0243 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
