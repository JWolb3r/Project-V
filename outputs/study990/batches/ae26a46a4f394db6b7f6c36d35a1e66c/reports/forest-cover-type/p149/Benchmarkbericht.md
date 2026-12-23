# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61775 | 0.77512 |
| 1 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30174 | 0.68391 |
| 1 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73850 | 0.79778 |
| 1 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 1 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 2 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 3 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 4 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69233 | 0.78557 |
| 5 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 6 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60486 | 0.76355 |
| 6 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30362 | 0.67145 |
| 6 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72132 | 0.78600 |
| 6 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 6 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65957 | 0.75911 |
| 7 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 8 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 9 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58722 | 0.75625 |
| 9 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30688 | 0.67392 |
| 9 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71412 | 0.78441 |
| 9 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |
| 9 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64169 | 0.75810 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.05851 | -0.02551 |
| 1 | best_party | 8 | paired | -0.05851 | -0.02551 |
| 1 | cost_aware | 8 | paired | -0.05851 | -0.02551 |
| 1 | diversity_selection | 8 | paired | -0.05851 | -0.02551 |
| 1 | dynamic_selection | 8 | paired | -0.13309 | -0.03596 |
| 1 | equal_weights | 8 | paired | -0.44909 | -0.12717 |
| 1 | exhaustive_selection | 8 | paired | -0.05851 | -0.02551 |
| 1 | forward_selection | 8 | paired | -0.05851 | -0.02551 |
| 1 | learned_weights | 8 | paired | -0.05851 | -0.02551 |
| 1 | stacking | 8 | paired | -0.01233 | -0.01330 |
| 1 | threshold | 8 | paired | -0.05851 | -0.02551 |
| 1 | top_k | 8 | paired | -0.05851 | -0.02551 |
| 2 | – | 5 | paired | -0.09300 | -0.04931 |
| 4 | – | 8 | paired | -0.05851 | -0.02551 |
| 6 | backward_elimination | 5 | paired | -0.09300 | -0.04931 |
| 6 | best_party | 5 | paired | -0.09300 | -0.04931 |
| 6 | cost_aware | 5 | paired | -0.09300 | -0.04931 |
| 6 | diversity_selection | 5 | paired | -0.09300 | -0.04931 |
| 6 | dynamic_selection | 5 | paired | -0.14771 | -0.04487 |
| 6 | equal_weights | 5 | paired | -0.44895 | -0.13698 |
| 6 | exhaustive_selection | 5 | paired | -0.09300 | -0.04931 |
| 6 | forward_selection | 5 | paired | -0.09300 | -0.04931 |
| 6 | learned_weights | 5 | paired | -0.09300 | -0.04931 |
| 6 | stacking | 5 | paired | -0.03125 | -0.02243 |
| 6 | threshold | 5 | paired | -0.09300 | -0.04931 |
| 6 | top_k | 5 | paired | -0.09300 | -0.04931 |
| 7 | – | 3 | paired | -0.10616 | -0.05463 |
| 9 | backward_elimination | 3 | paired | -0.10616 | -0.05463 |
| 9 | best_party | 3 | paired | -0.10616 | -0.05463 |
| 9 | cost_aware | 3 | paired | -0.10616 | -0.05463 |
| 9 | diversity_selection | 3 | paired | -0.10616 | -0.05463 |
| 9 | dynamic_selection | 3 | paired | -0.16064 | -0.05648 |
| 9 | equal_weights | 3 | paired | -0.44097 | -0.13881 |
| 9 | exhaustive_selection | 3 | paired | -0.10616 | -0.05463 |
| 9 | forward_selection | 3 | paired | -0.10616 | -0.05463 |
| 9 | learned_weights | 3 | paired | -0.10616 | -0.05463 |
| 9 | stacking | 3 | paired | -0.03373 | -0.02832 |
| 9 | threshold | 3 | paired | -0.10616 | -0.05463 |
| 9 | top_k | 3 | paired | -0.10616 | -0.05463 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02577 | -0.02135 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.44634 | -0.13432 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14715 | -0.04577 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08589 | -0.04315 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 103.9287 | – | backward_elimination 1.4574, best_party 1.4922, cost_aware 1.3517, diversity_selection 1.5720, dynamic_selection 7.0384, equal_weights 6.6220, exhaustive_selection 1.4694, forward_selection 1.5071, learned_weights 6.9679, stacking 6.7295, threshold 1.3290, top_k 1.4296 | 19410944 | – |
| 2 | – | – | 0.1927 | 1.7435 | – | 13180928 | – |
| 3 | – | – | 46.9076 | 2.2480 | – | – | – |
| 4 | – | – | 0.1682 | 1.4302 | – | 16023552 | – |
| 5 | – | – | 45.9119 | 2.3550 | – | – | – |
| 6 | – | – | 129.4437 | – | backward_elimination 1.4708, best_party 1.5226, cost_aware 1.2838, diversity_selection 1.4637, dynamic_selection 7.1619, equal_weights 7.4407, exhaustive_selection 1.6867, forward_selection 1.3308, learned_weights 7.2422, stacking 6.4638, threshold 1.4055, top_k 1.5616 | 18239488 | – |
| 7 | – | – | 0.1852 | 1.9608 | – | 15261696 | – |
| 8 | – | – | 44.8415 | 2.5261 | – | – | – |
| 9 | – | – | 124.7397 | – | backward_elimination 1.4193, best_party 1.3774, cost_aware 1.3606, diversity_selection 1.3577, dynamic_selection 6.8158, equal_weights 6.2328, exhaustive_selection 1.2566, forward_selection 1.2444, learned_weights 6.2357, stacking 7.0334, threshold 1.3734, top_k 1.5583 | 19386368 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
