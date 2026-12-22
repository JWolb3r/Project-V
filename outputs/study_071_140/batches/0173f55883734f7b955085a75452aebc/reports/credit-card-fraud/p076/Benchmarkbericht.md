# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84467 | 0.99937 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85883 | 0.99942 |
| 2 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89832 | 0.99954 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80256 | 0.99925 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83317 | 0.99933 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86349 | 0.99942 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87176 | 0.99946 |
| 4 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 5 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.85184 | 0.99935 |
| 6 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82768 | 0.99926 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83897 | 0.99935 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84195 | 0.99937 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89358 | 0.99953 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00676 | -0.00002 |
| 2 | best_party | 8 | paired | -0.00676 | -0.00002 |
| 2 | cost_aware | 8 | paired | -0.00676 | -0.00002 |
| 2 | diversity_selection | 8 | paired | -0.00676 | -0.00002 |
| 2 | dynamic_selection | 8 | paired | -0.04993 | -0.00016 |
| 2 | equal_weights | 8 | paired | -0.04721 | -0.00016 |
| 2 | exhaustive_selection | 8 | paired | -0.00676 | -0.00002 |
| 2 | forward_selection | 8 | paired | -0.00676 | -0.00002 |
| 2 | learned_weights | 8 | paired | -0.04721 | -0.00016 |
| 2 | stacking | 8 | paired | -0.02012 | -0.00007 |
| 2 | threshold | 8 | paired | -0.03305 | -0.00011 |
| 2 | top_k | 8 | paired | -0.00676 | -0.00002 |
| 3 | – | 1 | paired | -0.00314 | -0.00002 |
| 4 | backward_elimination | 9 | paired | -0.02281 | -0.00012 |
| 4 | best_party | 9 | paired | -0.02281 | -0.00012 |
| 4 | cost_aware | 9 | paired | -0.02281 | -0.00012 |
| 4 | diversity_selection | 9 | paired | -0.02281 | -0.00012 |
| 4 | dynamic_selection | 9 | paired | -0.09415 | -0.00030 |
| 4 | equal_weights | 9 | paired | -0.06354 | -0.00021 |
| 4 | exhaustive_selection | 9 | paired | -0.02281 | -0.00012 |
| 4 | forward_selection | 9 | paired | -0.02281 | -0.00012 |
| 4 | learned_weights | 9 | paired | -0.03322 | -0.00012 |
| 4 | stacking | 9 | paired | -0.03019 | -0.00011 |
| 4 | threshold | 9 | paired | -0.02495 | -0.00009 |
| 4 | top_k | 9 | paired | -0.02281 | -0.00012 |
| 5 | – | 9 | paired | -0.04487 | -0.00019 |
| 6 | – | 8 | paired | -0.06420 | -0.00026 |
| 7 | backward_elimination | 1 | paired | -0.03494 | -0.00012 |
| 7 | best_party | 1 | paired | -0.00314 | -0.00002 |
| 7 | cost_aware | 1 | paired | -0.00314 | -0.00002 |
| 7 | diversity_selection | 1 | paired | -0.03494 | -0.00012 |
| 7 | dynamic_selection | 1 | paired | -0.06250 | -0.00021 |
| 7 | equal_weights | 1 | paired | -0.05952 | -0.00019 |
| 7 | exhaustive_selection | 1 | paired | -0.03494 | -0.00012 |
| 7 | forward_selection | 1 | paired | -0.03494 | -0.00012 |
| 7 | learned_weights | 1 | paired | -0.00788 | -0.00004 |
| 7 | stacking | 1 | paired | -0.03494 | -0.00012 |
| 7 | threshold | 1 | paired | -0.00314 | -0.00002 |
| 7 | top_k | 1 | paired | -0.03494 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05676 | -0.00019 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02944 | -0.00011 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06886 | -0.00022 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03740 | -0.00016 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01090 | -0.00005 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02038 | -0.00007 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02841 | -0.00010 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01090 | -0.00005 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 64.4759 | 0.2065 | – | – | – |
| 2 | – | – | 111.2495 | – | backward_elimination 0.1665, best_party 0.1700, cost_aware 0.1621, diversity_selection 0.1634, dynamic_selection 0.5451, equal_weights 0.5379, exhaustive_selection 0.1649, forward_selection 0.1602, learned_weights 0.5278, stacking 0.5319, threshold 0.3531, top_k 0.1566 | – | – |
| 3 | – | – | 0.0209 | 0.2174 | – | – | – |
| 4 | – | – | 106.9862 | – | backward_elimination 0.1831, best_party 0.1814, cost_aware 0.1907, diversity_selection 0.1817, dynamic_selection 0.5101, equal_weights 0.5065, exhaustive_selection 0.1888, forward_selection 0.1843, learned_weights 0.4996, stacking 0.4967, threshold 0.3462, top_k 0.1873 | – | – |
| 5 | – | – | 0.0169 | 0.1763 | – | – | – |
| 6 | – | – | 0.0207 | 0.2259 | – | – | – |
| 7 | – | – | 118.1249 | – | backward_elimination 0.3424, best_party 0.1657, cost_aware 0.1665, diversity_selection 0.3369, dynamic_selection 0.5345, equal_weights 0.5181, exhaustive_selection 0.3334, forward_selection 0.3357, learned_weights 0.5134, stacking 0.5197, threshold 0.1723, top_k 0.3366 | – | – |
| 8 | – | – | 59.6331 | 0.1845 | – | – | – |
| 9 | – | – | 56.9287 | 0.1922 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
