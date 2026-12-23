# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41031 | 0.59413 |
| 2 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 3 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47835 | 0.61361 |
| 4 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49935 | 0.65441 |
| 4 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60758 | 0.73570 |
| 4 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61100 | 0.73885 |
| 4 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59547 | 0.72956 |
| 4 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72321 | 0.77844 |
| 4 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 4 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60953 | 0.74119 |
| 5 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52389 | 0.62799 |
| 5 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59225 | 0.69570 |
| 5 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61591 | 0.74240 |
| 5 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 5 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60511 | 0.73085 |
| 5 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72255 | 0.77868 |
| 5 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58480 | 0.70653 |
| 5 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60331 | 0.73675 |
| 6 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48707 | 0.63017 |
| 7 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 8 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62064 | 0.73432 |
| 8 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53073 | 0.64480 |
| 8 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62064 | 0.73432 |
| 8 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61846 | 0.73861 |
| 8 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61638 | 0.74273 |
| 8 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61361 | 0.74192 |
| 8 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62064 | 0.73432 |
| 8 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62064 | 0.73432 |
| 8 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60378 | 0.72729 |
| 8 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.72501 | 0.78281 |
| 8 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58748 | 0.71388 |
| 8 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62064 | 0.73432 |
| 9 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.33568 | -0.20378 |
| 3 | – | 7 | paired | -0.26811 | -0.18544 |
| 4 | backward_elimination | 7 | paired | -0.13692 | -0.05785 |
| 4 | best_party | 7 | paired | -0.24711 | -0.14463 |
| 4 | cost_aware | 7 | paired | -0.13888 | -0.06335 |
| 4 | diversity_selection | 7 | paired | -0.13692 | -0.05785 |
| 4 | dynamic_selection | 7 | paired | -0.13546 | -0.06020 |
| 4 | equal_weights | 7 | paired | -0.13692 | -0.05785 |
| 4 | exhaustive_selection | 7 | paired | -0.13692 | -0.05785 |
| 4 | forward_selection | 7 | paired | -0.13692 | -0.05785 |
| 4 | learned_weights | 7 | paired | -0.15099 | -0.06949 |
| 4 | stacking | 7 | paired | -0.02325 | -0.02060 |
| 4 | threshold | 7 | paired | -0.13692 | -0.05785 |
| 4 | top_k | 7 | paired | -0.13692 | -0.05785 |
| 5 | backward_elimination | 2 | paired | -0.14268 | -0.06117 |
| 5 | best_party | 2 | paired | -0.22210 | -0.16993 |
| 5 | cost_aware | 2 | paired | -0.15374 | -0.10221 |
| 5 | diversity_selection | 2 | paired | -0.14268 | -0.06117 |
| 5 | dynamic_selection | 2 | paired | -0.13008 | -0.05551 |
| 5 | equal_weights | 2 | paired | -0.14268 | -0.06117 |
| 5 | exhaustive_selection | 2 | paired | -0.14268 | -0.06117 |
| 5 | forward_selection | 2 | paired | -0.14268 | -0.06117 |
| 5 | learned_weights | 2 | paired | -0.14088 | -0.06707 |
| 5 | stacking | 2 | paired | -0.02343 | -0.01923 |
| 5 | threshold | 2 | paired | -0.16119 | -0.09139 |
| 5 | top_k | 2 | paired | -0.14268 | -0.06117 |
| 6 | – | 9 | paired | -0.26076 | -0.17009 |
| 8 | backward_elimination | 9 | paired | -0.12718 | -0.06593 |
| 8 | best_party | 9 | paired | -0.21709 | -0.15546 |
| 8 | cost_aware | 9 | paired | -0.12718 | -0.06593 |
| 8 | diversity_selection | 9 | paired | -0.12936 | -0.06165 |
| 8 | dynamic_selection | 9 | paired | -0.13144 | -0.05753 |
| 8 | equal_weights | 9 | paired | -0.13422 | -0.05834 |
| 8 | exhaustive_selection | 9 | paired | -0.12718 | -0.06593 |
| 8 | forward_selection | 9 | paired | -0.12718 | -0.06593 |
| 8 | learned_weights | 9 | paired | -0.14404 | -0.07296 |
| 8 | stacking | 9 | paired | -0.02281 | -0.01745 |
| 8 | threshold | 9 | paired | -0.16034 | -0.08638 |
| 8 | top_k | 9 | paired | -0.12718 | -0.06593 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02317 | -0.01910 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13559 | -0.06165 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13632 | -0.06022 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13233 | -0.05775 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13794 | -0.05912 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.28818 | -0.18644 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14530 | -0.06984 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.22877 | -0.15667 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13993 | -0.07717 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15282 | -0.07854 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0576 | 0.2626 | – | 1212416 | – |
| 2 | – | – | 10.3917 | 0.3372 | – | – | – |
| 3 | – | – | 0.0814 | 0.2609 | – | 1294336 | – |
| 4 | – | – | 26.8689 | – | backward_elimination 2.4702, best_party 0.5823, cost_aware 0.6145, diversity_selection 2.2019, dynamic_selection 1.6336, equal_weights 1.7726, exhaustive_selection 1.1954, forward_selection 1.2323, learned_weights 0.9474, stacking 1.3711, threshold 1.0981, top_k 1.6834 | 11653120 | – |
| 5 | – | – | 28.0053 | – | backward_elimination 1.0589, best_party 0.2878, cost_aware 0.5350, diversity_selection 1.3957, dynamic_selection 1.2264, equal_weights 1.7382, exhaustive_selection 1.9060, forward_selection 1.4886, learned_weights 1.6394, stacking 2.4571, threshold 0.6533, top_k 1.5837 | 10858496 | – |
| 6 | – | – | 0.0743 | 0.2709 | – | 1622016 | – |
| 7 | – | – | 12.6837 | 0.3330 | – | – | – |
| 8 | – | – | 24.1108 | – | backward_elimination 0.6270, best_party 0.4329, cost_aware 0.5064, diversity_selection 0.9359, dynamic_selection 1.0850, equal_weights 1.1358, exhaustive_selection 0.7618, forward_selection 0.6361, learned_weights 1.1401, stacking 1.2770, threshold 0.5109, top_k 0.6189 | 10907648 | – |
| 9 | – | – | 10.8210 | 0.3097 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
