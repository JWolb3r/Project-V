# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | random_forest | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80256 | 0.99925 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83317 | 0.99933 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86349 | 0.99942 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 1 | credit-card-fraud | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87390 | 0.99942 |
| 2 | credit-card-fraud | random_forest | 456 | central | identity / 1 | 0.90146 | 0.99956 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87176 | 0.99946 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 3 | credit-card-fraud | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88512 | 0.99951 |
| 4 | credit-card-fraud | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85184 | 0.99935 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84195 | 0.99937 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89358 | 0.99953 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89832 | 0.99954 |
| 5 | credit-card-fraud | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 6 | credit-card-fraud | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89832 | 0.99954 |
| 7 | credit-card-fraud | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82768 | 0.99926 |
| 8 | credit-card-fraud | random_forest | 123 | central | identity / 1 | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | random_forest | 42 | central | identity / 1 | 0.89671 | 0.99954 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.02281 | -0.00012 |
| 1 | best_party | 9 | paired | -0.02281 | -0.00012 |
| 1 | cost_aware | 9 | paired | -0.02281 | -0.00012 |
| 1 | diversity_selection | 9 | paired | -0.02281 | -0.00012 |
| 1 | dynamic_selection | 9 | paired | -0.09415 | -0.00030 |
| 1 | equal_weights | 9 | paired | -0.06354 | -0.00021 |
| 1 | exhaustive_selection | 9 | paired | -0.02281 | -0.00012 |
| 1 | forward_selection | 9 | paired | -0.02281 | -0.00012 |
| 1 | learned_weights | 9 | paired | -0.03322 | -0.00012 |
| 1 | stacking | 9 | paired | -0.03019 | -0.00011 |
| 1 | threshold | 9 | paired | -0.02495 | -0.00009 |
| 1 | top_k | 9 | paired | -0.02281 | -0.00012 |
| 3 | backward_elimination | 8 | paired | -0.00676 | -0.00002 |
| 3 | best_party | 8 | paired | -0.00676 | -0.00002 |
| 3 | cost_aware | 8 | paired | -0.00676 | -0.00002 |
| 3 | diversity_selection | 8 | paired | -0.00676 | -0.00002 |
| 3 | dynamic_selection | 8 | paired | -0.04993 | -0.00016 |
| 3 | equal_weights | 8 | paired | -0.04721 | -0.00016 |
| 3 | exhaustive_selection | 8 | paired | -0.00676 | -0.00002 |
| 3 | forward_selection | 8 | paired | -0.00676 | -0.00002 |
| 3 | learned_weights | 8 | paired | -0.04721 | -0.00016 |
| 3 | stacking | 8 | paired | -0.02012 | -0.00007 |
| 3 | threshold | 8 | paired | -0.03305 | -0.00011 |
| 3 | top_k | 8 | paired | -0.00676 | -0.00002 |
| 4 | – | 9 | paired | -0.04487 | -0.00019 |
| 5 | backward_elimination | 2 | paired | -0.03494 | -0.00012 |
| 5 | best_party | 2 | paired | -0.00314 | -0.00002 |
| 5 | cost_aware | 2 | paired | -0.00314 | -0.00002 |
| 5 | diversity_selection | 2 | paired | -0.03494 | -0.00012 |
| 5 | dynamic_selection | 2 | paired | -0.06250 | -0.00021 |
| 5 | equal_weights | 2 | paired | -0.05952 | -0.00019 |
| 5 | exhaustive_selection | 2 | paired | -0.03494 | -0.00012 |
| 5 | forward_selection | 2 | paired | -0.03494 | -0.00012 |
| 5 | learned_weights | 2 | paired | -0.00788 | -0.00004 |
| 5 | stacking | 2 | paired | -0.03494 | -0.00012 |
| 5 | threshold | 2 | paired | -0.00314 | -0.00002 |
| 5 | top_k | 2 | paired | -0.03494 | -0.00012 |
| 6 | – | 2 | paired | -0.00314 | -0.00002 |
| 7 | – | 8 | paired | -0.06420 | -0.00026 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02944 | -0.00011 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03740 | -0.00016 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01090 | -0.00005 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02841 | -0.00010 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02038 | -0.00007 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05676 | -0.00019 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02150 | -0.00009 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06886 | -0.00022 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01090 | -0.00005 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 106.8479 | – | backward_elimination 0.2106, best_party 0.1896, cost_aware 0.1939, diversity_selection 0.1937, dynamic_selection 0.5270, equal_weights 0.5205, exhaustive_selection 0.1875, forward_selection 0.1898, learned_weights 0.5217, stacking 0.5012, threshold 0.3449, top_k 0.1864 | – | – |
| 2 | – | – | 64.4910 | 0.1961 | – | – | – |
| 3 | – | – | 111.2795 | – | backward_elimination 0.1597, best_party 0.1600, cost_aware 0.1595, diversity_selection 0.1580, dynamic_selection 0.5276, equal_weights 0.5262, exhaustive_selection 0.1583, forward_selection 0.1620, learned_weights 0.5320, stacking 0.5298, threshold 0.3446, top_k 0.1566 | – | – |
| 4 | – | – | 0.0177 | 0.1859 | – | – | – |
| 5 | – | – | 118.1013 | – | backward_elimination 0.3379, best_party 0.1677, cost_aware 0.1708, diversity_selection 0.3375, dynamic_selection 0.5208, equal_weights 0.5153, exhaustive_selection 0.3324, forward_selection 0.3381, learned_weights 0.5218, stacking 0.5249, threshold 0.1700, top_k 0.3293 | – | – |
| 6 | – | – | 0.0209 | 0.2208 | – | – | – |
| 7 | – | – | 0.0208 | 0.2325 | – | – | – |
| 8 | – | – | 59.6583 | 0.1805 | – | – | – |
| 9 | – | – | 56.8551 | 0.1898 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
