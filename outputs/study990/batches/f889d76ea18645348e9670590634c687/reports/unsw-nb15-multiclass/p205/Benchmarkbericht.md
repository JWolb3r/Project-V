# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | knn | 456 | central | identity / 1 | 0.39129 | 0.71880 |
| 2 | unsw-nb15-multiclass | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34467 | 0.67437 |
| 3 | unsw-nb15-multiclass | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.36395 | 0.69120 |
| 4 | unsw-nb15-multiclass | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34910 | 0.70198 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37587 | 0.71851 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39723 | 0.72526 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39723 | 0.72526 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37587 | 0.71851 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33584 | 0.69148 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37057 | 0.72171 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.37587 | 0.71851 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39723 | 0.72526 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38703 | 0.73058 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41083 | 0.74156 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39723 | 0.72526 |
| 5 | unsw-nb15-multiclass | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39723 | 0.72526 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41886 | 0.73220 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43023 | 0.72139 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42053 | 0.72585 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41886 | 0.73220 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34404 | 0.69360 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39211 | 0.72275 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41886 | 0.73220 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41886 | 0.73220 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42042 | 0.73140 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42182 | 0.74386 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42053 | 0.72585 |
| 6 | unsw-nb15-multiclass | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41886 | 0.73220 |
| 7 | unsw-nb15-multiclass | knn | 42 | central | identity / 1 | 0.38667 | 0.71883 |
| 8 | unsw-nb15-multiclass | knn | 123 | central | identity / 1 | 0.38455 | 0.71826 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31459 | 0.69312 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35801 | 0.72234 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40869 | 0.73762 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.41842 | 0.74755 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |
| 9 | unsw-nb15-multiclass | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42215 | 0.71852 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.04662 | -0.04443 |
| 3 | – | 8 | paired | -0.02060 | -0.02707 |
| 4 | – | 7 | paired | -0.03757 | -0.01686 |
| 5 | backward_elimination | 8 | paired | -0.00868 | +0.00025 |
| 5 | best_party | 8 | paired | +0.01268 | +0.00700 |
| 5 | cost_aware | 8 | paired | +0.01268 | +0.00700 |
| 5 | diversity_selection | 8 | paired | -0.00868 | +0.00025 |
| 5 | dynamic_selection | 8 | paired | -0.04871 | -0.02679 |
| 5 | equal_weights | 8 | paired | -0.01398 | +0.00344 |
| 5 | exhaustive_selection | 8 | paired | -0.00868 | +0.00025 |
| 5 | forward_selection | 8 | paired | +0.01268 | +0.00700 |
| 5 | learned_weights | 8 | paired | +0.00248 | +0.01231 |
| 5 | stacking | 8 | paired | +0.02628 | +0.02329 |
| 5 | threshold | 8 | paired | +0.01268 | +0.00700 |
| 5 | top_k | 8 | paired | +0.01268 | +0.00700 |
| 6 | backward_elimination | 1 | paired | +0.02757 | +0.01340 |
| 6 | best_party | 1 | paired | +0.03894 | +0.00259 |
| 6 | cost_aware | 1 | paired | +0.02924 | +0.00705 |
| 6 | diversity_selection | 1 | paired | +0.02757 | +0.01340 |
| 6 | dynamic_selection | 1 | paired | -0.04726 | -0.02520 |
| 6 | equal_weights | 1 | paired | +0.00081 | +0.00395 |
| 6 | exhaustive_selection | 1 | paired | +0.02757 | +0.01340 |
| 6 | forward_selection | 1 | paired | +0.02757 | +0.01340 |
| 6 | learned_weights | 1 | paired | +0.02912 | +0.01260 |
| 6 | stacking | 1 | paired | +0.03053 | +0.02506 |
| 6 | threshold | 1 | paired | +0.02924 | +0.00705 |
| 6 | top_k | 1 | paired | +0.02757 | +0.01340 |
| 9 | backward_elimination | 7 | paired | +0.03548 | -0.00031 |
| 9 | best_party | 7 | paired | +0.03548 | -0.00031 |
| 9 | cost_aware | 7 | paired | +0.03548 | -0.00031 |
| 9 | diversity_selection | 7 | paired | +0.03548 | -0.00031 |
| 9 | dynamic_selection | 7 | paired | -0.07208 | -0.02572 |
| 9 | equal_weights | 7 | paired | -0.02866 | +0.00350 |
| 9 | exhaustive_selection | 7 | paired | +0.03548 | -0.00031 |
| 9 | forward_selection | 7 | paired | +0.03548 | -0.00031 |
| 9 | learned_weights | 7 | paired | +0.02202 | +0.01879 |
| 9 | stacking | 7 | paired | +0.03175 | +0.02872 |
| 9 | threshold | 7 | paired | +0.03548 | -0.00031 |
| 9 | top_k | 7 | paired | +0.03548 | -0.00031 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01788 | +0.01457 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02580 | +0.00458 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02952 | +0.02569 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02580 | +0.00458 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01812 | +0.00445 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05602 | -0.02590 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02524 | +0.00670 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01812 | +0.00445 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01812 | +0.00445 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01394 | +0.00363 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03493 | -0.02945 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02524 | +0.00670 |
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02903 | +0.00309 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4719 | 248.6581 | – | – | – |
| 2 | – | – | 0.1542 | 103.9674 | – | 3690496 | – |
| 3 | – | – | 0.2475 | 130.2546 | – | 3403776 | – |
| 4 | – | – | 0.1723 | 110.3819 | – | 2633728 | – |
| 5 | – | – | 2.1780 | – | backward_elimination 309.7723, best_party 98.3118, cost_aware 92.9037, diversity_selection 303.9984, dynamic_selection 478.0387, equal_weights 470.8838, exhaustive_selection 278.4475, forward_selection 99.1975, learned_weights 469.3497, stacking 445.1774, threshold 89.8636, top_k 95.1433 | 24199168 | – |
| 6 | – | – | 2.6427 | – | backward_elimination 290.5017, best_party 90.0399, cost_aware 176.7369, diversity_selection 272.3845, dynamic_selection 456.4275, equal_weights 453.3220, exhaustive_selection 276.0795, forward_selection 275.8956, learned_weights 462.9575, stacking 451.7755, threshold 180.8481, top_k 272.8027 | 23793664 | – |
| 7 | – | – | 0.9151 | 317.0669 | – | – | – |
| 8 | – | – | 0.8327 | 337.3074 | – | – | – |
| 9 | – | – | 2.3315 | – | backward_elimination 88.5753, best_party 91.6278, cost_aware 88.1935, diversity_selection 93.4389, dynamic_selection 502.7441, equal_weights 321.8760, exhaustive_selection 91.2308, forward_selection 90.2300, learned_weights 456.1362, stacking 437.2894, threshold 86.3965, top_k 84.1931 | 26234880 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
