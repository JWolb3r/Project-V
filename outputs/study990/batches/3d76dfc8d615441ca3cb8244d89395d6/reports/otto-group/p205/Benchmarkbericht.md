# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46551 | 0.59066 |
| 2 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 3 | otto-group | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39901 | 0.53943 |
| 4 | otto-group | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47010 | 0.56561 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50789 | 0.60084 |
| 6 | otto-group | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60332 | 0.71340 |
| 6 | otto-group | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56523 | 0.71800 |
| 6 | otto-group | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60001 | 0.72689 |
| 6 | otto-group | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60814 | 0.72487 |
| 6 | otto-group | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60932 | 0.73037 |
| 6 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67734 | 0.75598 |
| 6 | otto-group | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57920 | 0.68924 |
| 6 | otto-group | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60001 | 0.72689 |
| 7 | otto-group | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 7 | otto-group | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48961 | 0.58751 |
| 7 | otto-group | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57866 | 0.69942 |
| 7 | otto-group | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 7 | otto-group | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56363 | 0.71671 |
| 7 | otto-group | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 7 | otto-group | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 7 | otto-group | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 7 | otto-group | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60170 | 0.72390 |
| 7 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67443 | 0.75089 |
| 7 | otto-group | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57866 | 0.69942 |
| 7 | otto-group | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59971 | 0.72568 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47010 | 0.56561 |
| 9 | otto-group | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59285 | 0.71307 |
| 9 | otto-group | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56172 | 0.71477 |
| 9 | otto-group | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59945 | 0.72406 |
| 9 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66951 | 0.74814 |
| 9 | otto-group | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |
| 9 | otto-group | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60154 | 0.72713 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.24133 | -0.17663 |
| 3 | – | 5 | paired | -0.30912 | -0.22810 |
| 4 | – | 8 | paired | -0.23745 | -0.20192 |
| 6 | backward_elimination | 2 | paired | -0.09870 | -0.04242 |
| 6 | best_party | 2 | paired | -0.19895 | -0.16645 |
| 6 | cost_aware | 2 | paired | -0.10352 | -0.05389 |
| 6 | diversity_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | dynamic_selection | 2 | paired | -0.14162 | -0.04929 |
| 6 | equal_weights | 2 | paired | -0.10683 | -0.04040 |
| 6 | exhaustive_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | forward_selection | 2 | paired | -0.09870 | -0.04242 |
| 6 | learned_weights | 2 | paired | -0.09753 | -0.03693 |
| 6 | stacking | 2 | paired | -0.02950 | -0.01131 |
| 6 | threshold | 2 | paired | -0.12765 | -0.07805 |
| 6 | top_k | 2 | paired | -0.10683 | -0.04040 |
| 7 | backward_elimination | 5 | paired | -0.10842 | -0.04186 |
| 7 | best_party | 5 | paired | -0.21852 | -0.18003 |
| 7 | cost_aware | 5 | paired | -0.12947 | -0.06812 |
| 7 | diversity_selection | 5 | paired | -0.10842 | -0.04186 |
| 7 | dynamic_selection | 5 | paired | -0.14450 | -0.05082 |
| 7 | equal_weights | 5 | paired | -0.10842 | -0.04186 |
| 7 | exhaustive_selection | 5 | paired | -0.10842 | -0.04186 |
| 7 | forward_selection | 5 | paired | -0.10842 | -0.04186 |
| 7 | learned_weights | 5 | paired | -0.10643 | -0.04363 |
| 7 | stacking | 5 | paired | -0.03370 | -0.01665 |
| 7 | threshold | 5 | paired | -0.12947 | -0.06812 |
| 7 | top_k | 5 | paired | -0.10842 | -0.04186 |
| 9 | backward_elimination | 8 | paired | -0.10601 | -0.04040 |
| 9 | best_party | 8 | paired | -0.23745 | -0.20192 |
| 9 | cost_aware | 8 | paired | -0.11470 | -0.05446 |
| 9 | diversity_selection | 8 | paired | -0.10601 | -0.04040 |
| 9 | dynamic_selection | 8 | paired | -0.14583 | -0.05276 |
| 9 | equal_weights | 8 | paired | -0.10601 | -0.04040 |
| 9 | exhaustive_selection | 8 | paired | -0.10601 | -0.04040 |
| 9 | forward_selection | 8 | paired | -0.10601 | -0.04040 |
| 9 | learned_weights | 8 | paired | -0.10810 | -0.04347 |
| 9 | stacking | 8 | paired | -0.03804 | -0.01939 |
| 9 | threshold | 8 | paired | -0.10601 | -0.04040 |
| 9 | top_k | 8 | paired | -0.10601 | -0.04040 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14398 | -0.05096 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21831 | -0.18280 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10709 | -0.04089 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12104 | -0.06219 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26263 | -0.20222 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03375 | -0.01578 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10709 | -0.04089 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11590 | -0.05882 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10402 | -0.04134 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10438 | -0.04156 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1268 | 3.0873 | – | 1228800 | – |
| 2 | – | – | 0.4107 | 6.5657 | – | – | – |
| 3 | – | – | 0.0822 | 2.9378 | – | 1630208 | – |
| 4 | – | – | 0.0585 | 3.8331 | – | 1486848 | – |
| 5 | – | – | 0.4494 | 3.8502 | – | – | – |
| 6 | – | – | 1.2995 | – | backward_elimination 11.8736, best_party 2.2202, cost_aware 8.0197, diversity_selection 11.6528, dynamic_selection 16.0307, equal_weights 14.6641, exhaustive_selection 13.0825, forward_selection 12.7213, learned_weights 12.4340, stacking 14.8664, threshold 4.8646, top_k 13.9974 | 10915840 | – |
| 7 | – | – | 1.0360 | – | backward_elimination 14.8313, best_party 3.4280, cost_aware 7.5842, diversity_selection 14.5777, dynamic_selection 12.2428, equal_weights 11.8429, exhaustive_selection 15.9666, forward_selection 13.4892, learned_weights 12.8433, stacking 15.6583, threshold 9.8365, top_k 9.9485 | 10993664 | – |
| 8 | – | – | 0.4146 | 3.8318 | – | – | – |
| 9 | – | – | 1.0839 | – | backward_elimination 13.4124, best_party 3.4422, cost_aware 7.6273, diversity_selection 13.9537, dynamic_selection 11.6672, equal_weights 12.9741, exhaustive_selection 13.8042, forward_selection 15.0249, learned_weights 11.7520, stacking 9.6731, threshold 13.5006, top_k 14.2408 | 11509760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
