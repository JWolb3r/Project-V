# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61465 | 0.99882 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78552 | 0.99921 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85330 | 0.99940 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86427 | 0.99944 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84767 | 0.99939 |
| 2 | credit-card-fraud | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86961 | 0.99946 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84150 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86419 | 0.99939 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86419 | 0.99939 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86419 | 0.99939 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.68453 | 0.99898 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84150 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86419 | 0.99939 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86275 | 0.99940 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84150 | 0.99933 |
| 3 | credit-card-fraud | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.84150 | 0.99933 |
| 4 | credit-card-fraud | xgboost | 123 | central | identity / 1 | 0.86908 | 0.99940 |
| 5 | credit-card-fraud | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82213 | 0.99905 |
| 6 | credit-card-fraud | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 7 | credit-card-fraud | xgboost | 42 | central | identity / 1 | 0.86908 | 0.99940 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86653 | 0.99944 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87487 | 0.99947 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.85883 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 8 | credit-card-fraud | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.86120 | 0.99942 |
| 9 | credit-card-fraud | xgboost | 456 | central | identity / 1 | 0.86908 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.25443 | -0.00058 |
| 2 | backward_elimination | 7 | paired | +0.00053 | +0.00005 |
| 2 | best_party | 7 | paired | -0.02141 | -0.00002 |
| 2 | cost_aware | 7 | paired | +0.00053 | +0.00005 |
| 2 | diversity_selection | 7 | paired | +0.00053 | +0.00005 |
| 2 | dynamic_selection | 7 | paired | -0.08356 | -0.00019 |
| 2 | equal_weights | 7 | paired | -0.04493 | -0.00009 |
| 2 | exhaustive_selection | 7 | paired | +0.00053 | +0.00005 |
| 2 | forward_selection | 7 | paired | +0.00053 | +0.00005 |
| 2 | learned_weights | 7 | paired | -0.01578 | +0.00000 |
| 2 | stacking | 7 | paired | -0.00482 | +0.00004 |
| 2 | threshold | 7 | paired | -0.02141 | -0.00002 |
| 2 | top_k | 7 | paired | +0.00053 | +0.00005 |
| 3 | backward_elimination | 4 | paired | -0.02758 | -0.00007 |
| 3 | best_party | 4 | paired | -0.00489 | -0.00002 |
| 3 | cost_aware | 4 | paired | -0.00489 | -0.00002 |
| 3 | diversity_selection | 4 | paired | -0.00489 | -0.00002 |
| 3 | dynamic_selection | 4 | paired | -0.18455 | -0.00042 |
| 3 | equal_weights | 4 | paired | -0.05733 | -0.00012 |
| 3 | exhaustive_selection | 4 | paired | -0.02758 | -0.00007 |
| 3 | forward_selection | 4 | paired | -0.00489 | -0.00002 |
| 3 | learned_weights | 4 | paired | -0.00633 | +0.00000 |
| 3 | stacking | 4 | paired | -0.00788 | +0.00002 |
| 3 | threshold | 4 | paired | -0.02758 | -0.00007 |
| 3 | top_k | 4 | paired | -0.02758 | -0.00007 |
| 5 | – | 4 | paired | -0.04695 | -0.00035 |
| 6 | – | 9 | paired | -0.00256 | +0.00004 |
| 8 | backward_elimination | 9 | paired | -0.00788 | +0.00002 |
| 8 | best_party | 9 | paired | -0.00256 | +0.00004 |
| 8 | cost_aware | 9 | paired | -0.00788 | +0.00002 |
| 8 | diversity_selection | 9 | paired | -0.00788 | +0.00002 |
| 8 | dynamic_selection | 9 | paired | -0.11930 | -0.00028 |
| 8 | equal_weights | 9 | paired | -0.09744 | -0.00023 |
| 8 | exhaustive_selection | 9 | paired | -0.00788 | +0.00002 |
| 8 | forward_selection | 9 | paired | -0.00788 | +0.00002 |
| 8 | learned_weights | 9 | paired | +0.00579 | +0.00007 |
| 8 | stacking | 9 | paired | -0.01025 | +0.00002 |
| 8 | threshold | 9 | paired | -0.00788 | +0.00002 |
| 8 | top_k | 9 | paired | -0.00788 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12914 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00962 | +0.00000 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00544 | +0.00002 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00765 | +0.00002 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01896 | -0.00002 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06657 | -0.00015 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10131 | -0.00030 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00408 | +0.00002 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01164 | +0.00000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0315 | 0.2609 | – | 5865472 | – |
| 2 | – | – | 7.2208 | – | backward_elimination 0.2900, best_party 0.1885, cost_aware 0.3162, diversity_selection 0.2806, dynamic_selection 0.7720, equal_weights 0.7396, exhaustive_selection 0.3085, forward_selection 0.3081, learned_weights 0.6136, stacking 0.7206, threshold 0.3870, top_k 0.2903 | 7073792 | – |
| 3 | – | – | 6.0529 | – | backward_elimination 0.4066, best_party 0.1698, cost_aware 0.1369, diversity_selection 0.1419, dynamic_selection 0.7336, equal_weights 0.6682, exhaustive_selection 0.3419, forward_selection 0.1431, learned_weights 0.6709, stacking 0.6420, threshold 0.3822, top_k 0.4185 | 10887168 | – |
| 4 | – | – | 3.6167 | 0.3093 | – | – | – |
| 5 | – | – | 0.0337 | 0.2498 | – | 6356992 | – |
| 6 | – | – | 0.0342 | 0.2207 | – | 7311360 | – |
| 7 | – | – | 3.4216 | 0.2407 | – | – | – |
| 8 | – | – | 6.0570 | – | backward_elimination 0.2301, best_party 0.1241, cost_aware 0.2942, diversity_selection 0.2593, dynamic_selection 0.9217, equal_weights 0.7149, exhaustive_selection 0.4103, forward_selection 0.3618, learned_weights 0.6936, stacking 0.6816, threshold 0.2470, top_k 0.2790 | 11186176 | – |
| 9 | – | – | 3.7062 | 0.3053 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
