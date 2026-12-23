# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.75414 | 0.99902 |
| 2 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 4 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82482 | 0.99926 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82482 | 0.99926 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.83596 | 0.99932 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 5 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85757 | 0.99939 |
| 6 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.82461 | 0.99928 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.85184 | 0.99935 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.86205 | 0.99939 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 7 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87195 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.65991 | 0.99844 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89505 | 0.99954 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.87579 | 0.99942 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.11494 | -0.00039 |
| 4 | – | 3 | paired | -0.01330 | +0.00000 |
| 5 | backward_elimination | 3 | paired | -0.01151 | -0.00002 |
| 5 | best_party | 3 | paired | -0.04427 | -0.00014 |
| 5 | cost_aware | 3 | paired | -0.04427 | -0.00014 |
| 5 | diversity_selection | 3 | paired | -0.01151 | -0.00002 |
| 5 | dynamic_selection | 3 | paired | -0.03591 | -0.00007 |
| 5 | equal_weights | 3 | paired | -0.01151 | -0.00002 |
| 5 | exhaustive_selection | 3 | paired | -0.01151 | -0.00002 |
| 5 | forward_selection | 3 | paired | -0.01151 | -0.00002 |
| 5 | learned_weights | 3 | paired | -0.03312 | -0.00009 |
| 5 | stacking | 3 | paired | -0.04783 | -0.00011 |
| 5 | threshold | 3 | paired | -0.01151 | -0.00002 |
| 5 | top_k | 3 | paired | -0.01151 | -0.00002 |
| 7 | backward_elimination | 6 | paired | +0.00287 | +0.00002 |
| 7 | best_party | 6 | paired | +0.00287 | +0.00002 |
| 7 | cost_aware | 6 | paired | +0.00287 | +0.00002 |
| 7 | diversity_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | dynamic_selection | 6 | paired | -0.04448 | -0.00012 |
| 7 | equal_weights | 6 | paired | -0.01724 | -0.00005 |
| 7 | exhaustive_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | forward_selection | 6 | paired | +0.00287 | +0.00002 |
| 7 | learned_weights | 6 | paired | +0.00287 | +0.00002 |
| 7 | stacking | 6 | paired | -0.00703 | -0.00002 |
| 7 | threshold | 6 | paired | +0.00287 | +0.00002 |
| 7 | top_k | 6 | paired | +0.00287 | +0.00002 |
| 8 | – | 2 | paired | -0.20917 | -0.00097 |
| 9 | backward_elimination | 2 | paired | +0.00671 | +0.00002 |
| 9 | best_party | 2 | paired | +0.00671 | +0.00002 |
| 9 | cost_aware | 2 | paired | +0.00671 | +0.00002 |
| 9 | diversity_selection | 2 | paired | +0.00671 | +0.00002 |
| 9 | dynamic_selection | 2 | paired | -0.05108 | -0.00011 |
| 9 | equal_weights | 2 | paired | +0.02597 | +0.00014 |
| 9 | exhaustive_selection | 2 | paired | +0.00671 | +0.00002 |
| 9 | forward_selection | 2 | paired | +0.00671 | +0.00002 |
| 9 | learned_weights | 2 | paired | +0.00671 | +0.00002 |
| 9 | stacking | 2 | paired | +0.00482 | +0.00002 |
| 9 | threshold | 2 | paired | +0.00671 | +0.00002 |
| 9 | top_k | 2 | paired | +0.00671 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01668 | -0.00004 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04382 | -0.00010 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00785 | -0.00002 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11247 | -0.00045 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | -0.00004 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00093 | +0.00002 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01156 | -0.00004 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00064 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0132 | 0.1300 | – | – | – |
| 2 | – | – | 2.0650 | 0.1389 | – | – | – |
| 3 | – | – | 2.0037 | 0.1419 | – | – | – |
| 4 | – | – | 0.0172 | 0.1558 | – | – | – |
| 5 | – | – | 2.2093 | – | backward_elimination 0.1716, best_party 0.0864, cost_aware 0.0843, diversity_selection 0.1599, dynamic_selection 0.1716, equal_weights 0.1633, exhaustive_selection 0.1613, forward_selection 0.1591, learned_weights 0.1603, stacking 0.1647, threshold 0.1676, top_k 0.1667 | – | – |
| 6 | – | – | 1.8017 | 0.1456 | – | – | – |
| 7 | – | – | 2.0773 | – | backward_elimination 0.0807, best_party 0.0852, cost_aware 0.0854, diversity_selection 0.0879, dynamic_selection 0.1646, equal_weights 0.1750, exhaustive_selection 0.0851, forward_selection 0.0822, learned_weights 0.1751, stacking 0.1836, threshold 0.0843, top_k 0.0806 | – | – |
| 8 | – | – | 0.0126 | 0.1307 | – | – | – |
| 9 | – | – | 2.0479 | – | backward_elimination 0.0869, best_party 0.0844, cost_aware 0.0864, diversity_selection 0.0848, dynamic_selection 0.1632, equal_weights 0.1743, exhaustive_selection 0.0997, forward_selection 0.0832, learned_weights 0.1639, stacking 0.1643, threshold 0.0813, top_k 0.0822 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
