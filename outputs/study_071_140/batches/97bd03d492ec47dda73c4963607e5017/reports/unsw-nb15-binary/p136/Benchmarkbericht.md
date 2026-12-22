# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89384 | 0.90187 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89705 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89705 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89384 | 0.90187 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89475 | 0.90336 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89587 | 0.90445 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89384 | 0.90187 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89384 | 0.90187 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88869 | 0.89705 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89515 | 0.90336 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89587 | 0.90445 |
| 1 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89384 | 0.90187 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89308 | 0.90108 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88656 | 0.89756 |
| 6 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 7 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89876 | 0.90921 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90440 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89308 | 0.90108 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89308 | 0.90108 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90440 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89702 | 0.90516 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89753 | 0.90565 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90440 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90440 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89308 | 0.90108 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89986 | 0.90780 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89753 | 0.90565 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90440 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89846 | 0.90649 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88966 | 0.89798 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88966 | 0.89798 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89846 | 0.90649 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89959 | 0.90804 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89937 | 0.90767 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89846 | 0.90649 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89846 | 0.90649 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88967 | 0.89799 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.90071 | 0.90890 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89937 | 0.90767 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89846 | 0.90649 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00303 | +0.00290 |
| 1 | best_party | 2 | paired | -0.00213 | -0.00192 |
| 1 | cost_aware | 2 | paired | -0.00213 | -0.00192 |
| 1 | diversity_selection | 2 | paired | +0.00303 | +0.00290 |
| 1 | dynamic_selection | 2 | paired | +0.00393 | +0.00440 |
| 1 | equal_weights | 2 | paired | +0.00505 | +0.00549 |
| 1 | exhaustive_selection | 2 | paired | +0.00303 | +0.00290 |
| 1 | forward_selection | 2 | paired | +0.00303 | +0.00290 |
| 1 | learned_weights | 2 | paired | -0.00213 | -0.00192 |
| 1 | stacking | 2 | paired | +0.00433 | +0.00440 |
| 1 | threshold | 2 | paired | +0.00505 | +0.00549 |
| 1 | top_k | 2 | paired | +0.00303 | +0.00290 |
| 3 | – | 6 | paired | +0.00314 | +0.00292 |
| 5 | – | 4 | paired | -0.00372 | -0.00094 |
| 7 | – | 2 | paired | +0.00795 | +0.01025 |
| 8 | backward_elimination | 6 | paired | +0.00659 | +0.00624 |
| 8 | best_party | 6 | paired | +0.00314 | +0.00292 |
| 8 | cost_aware | 6 | paired | +0.00314 | +0.00292 |
| 8 | diversity_selection | 6 | paired | +0.00659 | +0.00624 |
| 8 | dynamic_selection | 6 | paired | +0.00708 | +0.00700 |
| 8 | equal_weights | 6 | paired | +0.00758 | +0.00749 |
| 8 | exhaustive_selection | 6 | paired | +0.00659 | +0.00624 |
| 8 | forward_selection | 6 | paired | +0.00659 | +0.00624 |
| 8 | learned_weights | 6 | paired | +0.00314 | +0.00292 |
| 8 | stacking | 6 | paired | +0.00992 | +0.00963 |
| 8 | threshold | 6 | paired | +0.00758 | +0.00749 |
| 8 | top_k | 6 | paired | +0.00659 | +0.00624 |
| 9 | backward_elimination | 4 | paired | +0.00818 | +0.00800 |
| 9 | best_party | 4 | paired | -0.00063 | -0.00052 |
| 9 | cost_aware | 4 | paired | -0.00063 | -0.00052 |
| 9 | diversity_selection | 4 | paired | +0.00818 | +0.00800 |
| 9 | dynamic_selection | 4 | paired | +0.00930 | +0.00955 |
| 9 | equal_weights | 4 | paired | +0.00908 | +0.00917 |
| 9 | exhaustive_selection | 4 | paired | +0.00818 | +0.00800 |
| 9 | forward_selection | 4 | paired | +0.00818 | +0.00800 |
| 9 | learned_weights | 4 | paired | -0.00061 | -0.00051 |
| 9 | stacking | 4 | paired | +0.01042 | +0.01040 |
| 9 | threshold | 4 | paired | +0.00908 | +0.00917 |
| 9 | top_k | 4 | paired | +0.00818 | +0.00800 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00593 | +0.00571 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00593 | +0.00571 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00593 | +0.00571 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00245 | +0.00408 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00822 | +0.00814 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00013 | +0.00016 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00013 | +0.00017 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00677 | +0.00698 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00724 | +0.00738 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00593 | +0.00571 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00593 | +0.00571 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00724 | +0.00738 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00013 | +0.00016 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.3475 | – | backward_elimination 0.7127, best_party 0.4432, cost_aware 0.3910, diversity_selection 0.6383, dynamic_selection 0.9536, equal_weights 0.9210, exhaustive_selection 0.6619, forward_selection 0.6407, learned_weights 0.9120, stacking 0.9129, threshold 0.8960, top_k 0.6257 | – | – |
| 2 | – | – | 2.3066 | 0.5443 | – | – | – |
| 3 | – | – | 0.0091 | 0.4555 | – | – | – |
| 4 | – | – | 2.4085 | 0.5514 | – | – | – |
| 5 | – | – | 0.0156 | 0.3100 | – | – | – |
| 6 | – | – | 2.3859 | 0.5497 | – | – | – |
| 7 | – | – | 0.0088 | 0.3248 | – | – | – |
| 8 | – | – | 2.4136 | – | backward_elimination 0.6376, best_party 0.3765, cost_aware 0.3809, diversity_selection 0.6110, dynamic_selection 0.9094, equal_weights 0.9429, exhaustive_selection 0.6633, forward_selection 0.6174, learned_weights 0.8849, stacking 0.8829, threshold 0.9114, top_k 0.7001 | – | – |
| 9 | – | – | 2.3635 | – | backward_elimination 0.6712, best_party 0.3826, cost_aware 0.3720, diversity_selection 0.6486, dynamic_selection 0.8917, equal_weights 0.8908, exhaustive_selection 0.6462, forward_selection 0.6363, learned_weights 0.8749, stacking 0.8762, threshold 0.9055, top_k 0.6333 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
