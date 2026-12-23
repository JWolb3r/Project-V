# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88293 | 0.99062 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88226 | 0.98994 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88226 | 0.98994 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88226 | 0.98994 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.80964 | 0.98700 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88293 | 0.99062 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88293 | 0.99062 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88226 | 0.98994 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88767 | 0.99094 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88388 | 0.99069 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88293 | 0.99062 |
| 1 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88293 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88226 | 0.98994 |
| 3 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.98962 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85886 | 0.98794 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85306 | 0.98769 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.85727 | 0.98775 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.98962 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.87945 | 0.98962 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.80702 | 0.98694 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88996 | 0.99094 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88899 | 0.99094 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |
| 9 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.88633 | 0.99062 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00790 | +0.00150 |
| 1 | best_party | 4 | paired | +0.00724 | +0.00081 |
| 1 | cost_aware | 4 | paired | +0.00724 | +0.00081 |
| 1 | diversity_selection | 4 | paired | +0.00724 | +0.00081 |
| 1 | dynamic_selection | 4 | paired | -0.06539 | -0.00213 |
| 1 | equal_weights | 4 | paired | +0.00790 | +0.00150 |
| 1 | exhaustive_selection | 4 | paired | +0.00790 | +0.00150 |
| 1 | forward_selection | 4 | paired | +0.00724 | +0.00081 |
| 1 | learned_weights | 4 | paired | +0.01264 | +0.00181 |
| 1 | stacking | 4 | paired | +0.00885 | +0.00156 |
| 1 | threshold | 4 | paired | +0.00790 | +0.00150 |
| 1 | top_k | 4 | paired | +0.00790 | +0.00150 |
| 2 | – | 4 | paired | +0.00724 | +0.00081 |
| 3 | – | 7 | paired | -0.00403 | -0.00038 |
| 5 | – | 8 | paired | -0.38559 | -0.01275 |
| 6 | backward_elimination | 8 | paired | -0.02239 | -0.00156 |
| 6 | best_party | 8 | paired | -0.02239 | -0.00156 |
| 6 | cost_aware | 8 | paired | -0.02239 | -0.00156 |
| 6 | diversity_selection | 8 | paired | -0.02239 | -0.00156 |
| 6 | dynamic_selection | 8 | paired | -0.38559 | -0.01275 |
| 6 | equal_weights | 8 | paired | -0.38559 | -0.01275 |
| 6 | exhaustive_selection | 8 | paired | -0.02239 | -0.00156 |
| 6 | forward_selection | 8 | paired | -0.02239 | -0.00156 |
| 6 | learned_weights | 8 | paired | -0.02080 | -0.00138 |
| 6 | stacking | 8 | paired | -0.02660 | -0.00162 |
| 6 | threshold | 8 | paired | -0.02239 | -0.00156 |
| 6 | top_k | 8 | paired | -0.02239 | -0.00156 |
| 9 | backward_elimination | 7 | paired | +0.00285 | +0.00062 |
| 9 | best_party | 7 | paired | -0.00403 | -0.00038 |
| 9 | cost_aware | 7 | paired | -0.00403 | -0.00038 |
| 9 | diversity_selection | 7 | paired | +0.00285 | +0.00062 |
| 9 | dynamic_selection | 7 | paired | -0.07646 | -0.00306 |
| 9 | equal_weights | 7 | paired | +0.00285 | +0.00062 |
| 9 | exhaustive_selection | 7 | paired | +0.00285 | +0.00062 |
| 9 | forward_selection | 7 | paired | +0.00285 | +0.00062 |
| 9 | learned_weights | 7 | paired | +0.00648 | +0.00094 |
| 9 | stacking | 7 | paired | +0.00551 | +0.00094 |
| 9 | threshold | 7 | paired | +0.00285 | +0.00062 |
| 9 | top_k | 7 | paired | +0.00285 | +0.00062 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00640 | -0.00038 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00410 | -0.00004 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.17581 | -0.00598 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00410 | -0.00004 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00640 | -0.00038 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00408 | +0.00029 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12495 | -0.00354 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12746 | -0.00410 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00056 | +0.00046 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 202.0181 | – | backward_elimination 0.3018, best_party 0.1421, cost_aware 0.0575, diversity_selection 0.0609, dynamic_selection 0.1723, equal_weights 0.3150, exhaustive_selection 0.2313, forward_selection 0.0894, learned_weights 0.2673, stacking 0.4690, threshold 0.3096, top_k 0.1860 | 22917120 | – |
| 2 | – | – | 0.0457 | 0.1348 | – | 4136960 | – |
| 3 | – | – | 0.0375 | 0.1091 | – | 4886528 | – |
| 4 | – | – | 31.5538 | 0.2419 | – | – | – |
| 5 | – | – | 0.0340 | 0.0948 | – | 4853760 | – |
| 6 | – | – | 74.3971 | – | backward_elimination 0.1394, best_party 0.1458, cost_aware 0.1618, diversity_selection 0.0945, dynamic_selection 0.5282, equal_weights 0.3923, exhaustive_selection 0.1934, forward_selection 0.0779, learned_weights 0.5569, stacking 0.4743, threshold 0.0987, top_k 0.0677 | 22749184 | – |
| 7 | – | – | 127.6911 | 0.3102 | – | – | – |
| 8 | – | – | 112.0630 | 0.2534 | – | – | – |
| 9 | – | – | 239.5165 | – | backward_elimination 0.1851, best_party 0.0636, cost_aware 0.1675, diversity_selection 0.1627, dynamic_selection 0.1646, equal_weights 0.2167, exhaustive_selection 0.1669, forward_selection 0.4807, learned_weights 0.4405, stacking 0.2082, threshold 0.1771, top_k 0.2214 | 23982080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
