# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.43816 | 0.63308 |
| 3 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35337 | 0.59300 |
| 4 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49745 | 0.67687 |
| 5 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 5 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53703 | 0.67881 |
| 5 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53703 | 0.67881 |
| 5 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 5 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.57025 | 0.72180 |
| 5 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 5 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 5 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 5 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54766 | 0.69901 |
| 5 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70494 | 0.77796 |
| 5 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.53703 | 0.67881 |
| 5 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.54987 | 0.71501 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 7 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.46295 | 0.63882 |
| 7 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.58795 | 0.72463 |
| 7 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55131 | 0.71800 |
| 7 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70325 | 0.77190 |
| 7 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 7 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55354 | 0.72043 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |
| 9 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49745 | 0.67687 |
| 9 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.60216 | 0.73287 |
| 9 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |
| 9 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49946 | 0.68059 |
| 9 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.70226 | 0.76802 |
| 9 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49745 | 0.67687 |
| 9 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.55579 | 0.72309 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.14259 | -0.09785 |
| 3 | – | 1 | paired | -0.22180 | -0.13752 |
| 4 | – | 6 | paired | -0.08511 | -0.05656 |
| 5 | backward_elimination | 1 | paired | -0.02529 | -0.01551 |
| 5 | best_party | 1 | paired | -0.03814 | -0.05171 |
| 5 | cost_aware | 1 | paired | -0.03814 | -0.05171 |
| 5 | diversity_selection | 1 | paired | -0.02529 | -0.01551 |
| 5 | dynamic_selection | 1 | paired | -0.00492 | -0.00873 |
| 5 | equal_weights | 1 | paired | -0.02529 | -0.01551 |
| 5 | exhaustive_selection | 1 | paired | -0.02529 | -0.01551 |
| 5 | forward_selection | 1 | paired | -0.02529 | -0.01551 |
| 5 | learned_weights | 1 | paired | -0.02751 | -0.03151 |
| 5 | stacking | 1 | paired | +0.12977 | +0.04743 |
| 5 | threshold | 1 | paired | -0.03814 | -0.05171 |
| 5 | top_k | 1 | paired | -0.02529 | -0.01551 |
| 7 | backward_elimination | 8 | paired | -0.02721 | -0.01050 |
| 7 | best_party | 8 | paired | -0.11779 | -0.09211 |
| 7 | cost_aware | 8 | paired | -0.02721 | -0.01050 |
| 7 | diversity_selection | 8 | paired | -0.02721 | -0.01050 |
| 7 | dynamic_selection | 8 | paired | +0.00721 | -0.00630 |
| 7 | equal_weights | 8 | paired | -0.02721 | -0.01050 |
| 7 | exhaustive_selection | 8 | paired | -0.02721 | -0.01050 |
| 7 | forward_selection | 8 | paired | -0.02721 | -0.01050 |
| 7 | learned_weights | 8 | paired | -0.02943 | -0.01293 |
| 7 | stacking | 8 | paired | +0.12251 | +0.04097 |
| 7 | threshold | 8 | paired | -0.02721 | -0.01050 |
| 7 | top_k | 8 | paired | -0.02721 | -0.01050 |
| 9 | backward_elimination | 6 | paired | -0.02677 | -0.01034 |
| 9 | best_party | 6 | paired | -0.08511 | -0.05656 |
| 9 | cost_aware | 6 | paired | -0.02677 | -0.01034 |
| 9 | diversity_selection | 6 | paired | -0.02677 | -0.01034 |
| 9 | dynamic_selection | 6 | paired | +0.01960 | -0.00057 |
| 9 | equal_weights | 6 | paired | -0.02677 | -0.01034 |
| 9 | exhaustive_selection | 6 | paired | -0.02677 | -0.01034 |
| 9 | forward_selection | 6 | paired | -0.02677 | -0.01034 |
| 9 | learned_weights | 6 | paired | -0.08309 | -0.05284 |
| 9 | stacking | 6 | paired | +0.11971 | +0.03458 |
| 9 | threshold | 6 | paired | -0.08511 | -0.05656 |
| 9 | top_k | 6 | paired | -0.02677 | -0.01034 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08035 | -0.06680 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05015 | -0.03959 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03071 | -0.02419 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00730 | -0.00520 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04668 | -0.03243 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12399 | +0.04099 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.14983 | -0.09731 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02642 | -0.01212 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.3414 | 0.3465 | – | – | – |
| 2 | – | – | 0.2041 | 0.1846 | – | 3448832 | – |
| 3 | – | – | 0.1808 | 0.2120 | – | 2412544 | – |
| 4 | – | – | 0.1728 | 0.2317 | – | 2486272 | – |
| 5 | – | – | 7.3990 | – | backward_elimination 0.4147, best_party 0.2250, cost_aware 0.2398, diversity_selection 0.4023, dynamic_selection 0.4093, equal_weights 0.4263, exhaustive_selection 0.4241, forward_selection 0.4088, learned_weights 0.4015, stacking 0.3886, threshold 0.1898, top_k 0.3918 | 11481088 | – |
| 6 | – | – | 4.9728 | 0.2997 | – | – | – |
| 7 | – | – | 7.8547 | – | backward_elimination 0.3387, best_party 0.1926, cost_aware 0.4022, diversity_selection 0.4345, dynamic_selection 0.4352, equal_weights 0.4086, exhaustive_selection 0.4488, forward_selection 0.3775, learned_weights 0.4041, stacking 0.4023, threshold 0.4077, top_k 0.3927 | 13545472 | – |
| 8 | – | – | 5.6091 | 0.3055 | – | – | – |
| 9 | – | – | 7.0494 | – | backward_elimination 0.3803, best_party 0.2282, cost_aware 0.3442, diversity_selection 0.3924, dynamic_selection 0.5270, equal_weights 0.4686, exhaustive_selection 0.3711, forward_selection 0.3868, learned_weights 0.3823, stacking 0.3758, threshold 0.1836, top_k 0.3581 | 11149312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
