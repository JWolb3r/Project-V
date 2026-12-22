# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89188 | 0.99953 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88697 | 0.99951 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 4 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88387 | 0.99949 |
| 5 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80415 | 0.99921 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.82726 | 0.99932 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86275 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86786 | 0.99942 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86275 | 0.99940 |
| 6 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.76902 | 0.99916 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 9 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87106 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01330 | +0.00000 |
| 4 | backward_elimination | 2 | paired | +0.01479 | +0.00009 |
| 4 | best_party | 2 | paired | +0.02450 | +0.00012 |
| 4 | cost_aware | 2 | paired | +0.02450 | +0.00012 |
| 4 | diversity_selection | 2 | paired | +0.01479 | +0.00009 |
| 4 | dynamic_selection | 2 | paired | -0.02141 | -0.00002 |
| 4 | equal_weights | 2 | paired | +0.01479 | +0.00009 |
| 4 | exhaustive_selection | 2 | paired | +0.01479 | +0.00009 |
| 4 | forward_selection | 2 | paired | +0.01479 | +0.00009 |
| 4 | learned_weights | 2 | paired | +0.02280 | +0.00012 |
| 4 | stacking | 2 | paired | +0.01789 | +0.00011 |
| 4 | threshold | 2 | paired | +0.01479 | +0.00009 |
| 4 | top_k | 2 | paired | +0.01479 | +0.00009 |
| 5 | – | 2 | paired | -0.06493 | -0.00019 |
| 6 | backward_elimination | 3 | paired | +0.00198 | +0.00000 |
| 6 | best_party | 3 | paired | +0.00198 | +0.00000 |
| 6 | cost_aware | 3 | paired | +0.00198 | +0.00000 |
| 6 | diversity_selection | 3 | paired | +0.00198 | +0.00000 |
| 6 | dynamic_selection | 3 | paired | -0.04182 | -0.00009 |
| 6 | equal_weights | 3 | paired | -0.00633 | +0.00000 |
| 6 | exhaustive_selection | 3 | paired | +0.00198 | +0.00000 |
| 6 | forward_selection | 3 | paired | +0.00198 | +0.00000 |
| 6 | learned_weights | 3 | paired | +0.01540 | +0.00007 |
| 6 | stacking | 3 | paired | -0.00123 | +0.00002 |
| 6 | threshold | 3 | paired | -0.00633 | +0.00000 |
| 6 | top_k | 3 | paired | +0.00198 | +0.00000 |
| 8 | backward_elimination | 7 | paired | -0.06017 | -0.00014 |
| 8 | best_party | 7 | paired | -0.06017 | -0.00014 |
| 8 | cost_aware | 7 | paired | -0.06017 | -0.00014 |
| 8 | diversity_selection | 7 | paired | -0.06017 | -0.00014 |
| 8 | dynamic_selection | 7 | paired | -0.03011 | -0.00005 |
| 8 | equal_weights | 7 | paired | -0.00788 | +0.00002 |
| 8 | exhaustive_selection | 7 | paired | -0.06017 | -0.00014 |
| 8 | forward_selection | 7 | paired | -0.06017 | -0.00014 |
| 8 | learned_weights | 7 | paired | -0.01330 | +0.00000 |
| 8 | stacking | 7 | paired | -0.10006 | -0.00025 |
| 8 | threshold | 7 | paired | -0.00788 | +0.00002 |
| 8 | top_k | 7 | paired | -0.06017 | -0.00014 |
| 9 | – | 3 | paired | +0.00198 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02542 | -0.00006 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00019 | +0.00004 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03111 | -0.00005 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00830 | +0.00006 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00019 | +0.00004 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02780 | -0.00004 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01123 | -0.00001 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01447 | -0.00002 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01123 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0145 | 0.1321 | – | – | – |
| 2 | – | – | 1.9180 | 0.1363 | – | – | – |
| 3 | – | – | 1.8071 | 0.1326 | – | – | – |
| 4 | – | – | 2.0987 | – | backward_elimination 0.2095, best_party 0.1032, cost_aware 0.0933, diversity_selection 0.1838, dynamic_selection 0.1851, equal_weights 0.1760, exhaustive_selection 0.1781, forward_selection 0.1653, learned_weights 0.1701, stacking 0.1681, threshold 0.1650, top_k 0.1651 | – | – |
| 5 | – | – | 0.0142 | 0.1340 | – | – | – |
| 6 | – | – | 2.0014 | – | backward_elimination 0.0866, best_party 0.0842, cost_aware 0.0846, diversity_selection 0.0859, dynamic_selection 0.1772, equal_weights 0.1748, exhaustive_selection 0.0906, forward_selection 0.0886, learned_weights 0.1823, stacking 0.2151, threshold 0.2243, top_k 0.1142 | – | – |
| 7 | – | – | 2.3082 | 0.1605 | – | – | – |
| 8 | – | – | 2.2602 | – | backward_elimination 0.0916, best_party 0.0889, cost_aware 0.0978, diversity_selection 0.0891, dynamic_selection 0.1781, equal_weights 0.1819, exhaustive_selection 0.0881, forward_selection 0.0882, learned_weights 0.1840, stacking 0.1909, threshold 0.1699, top_k 0.0834 | – | – |
| 9 | – | – | 0.0122 | 0.1224 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
