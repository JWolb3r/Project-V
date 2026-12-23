# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87945 | 0.98962 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87945 | 0.98962 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.87945 | 0.98962 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80702 | 0.98694 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88996 | 0.99094 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88899 | 0.99094 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 2 | scania-aps-failure | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88633 | 0.99062 |
| 3 | scania-aps-failure | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88226 | 0.98994 |
| 4 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85886 | 0.98794 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85306 | 0.98769 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 5 | scania-aps-failure | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.85727 | 0.98775 |
| 6 | scania-aps-failure | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88293 | 0.99062 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88226 | 0.98994 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88226 | 0.98994 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88226 | 0.98994 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.80964 | 0.98700 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88293 | 0.99062 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88293 | 0.99062 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88226 | 0.98994 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88767 | 0.99094 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88388 | 0.99069 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88293 | 0.99062 |
| 7 | scania-aps-failure | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.88293 | 0.99062 |
| 8 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 9 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00403 | -0.00038 |
| 2 | backward_elimination | 8 | paired | +0.00285 | +0.00062 |
| 2 | best_party | 8 | paired | -0.00403 | -0.00038 |
| 2 | cost_aware | 8 | paired | -0.00403 | -0.00038 |
| 2 | diversity_selection | 8 | paired | +0.00285 | +0.00062 |
| 2 | dynamic_selection | 8 | paired | -0.07646 | -0.00306 |
| 2 | equal_weights | 8 | paired | +0.00285 | +0.00062 |
| 2 | exhaustive_selection | 8 | paired | +0.00285 | +0.00062 |
| 2 | forward_selection | 8 | paired | +0.00285 | +0.00062 |
| 2 | learned_weights | 8 | paired | +0.00648 | +0.00094 |
| 2 | stacking | 8 | paired | +0.00551 | +0.00094 |
| 2 | threshold | 8 | paired | +0.00285 | +0.00062 |
| 2 | top_k | 8 | paired | +0.00285 | +0.00062 |
| 3 | – | 4 | paired | +0.00724 | +0.00081 |
| 5 | backward_elimination | 9 | paired | -0.02239 | -0.00156 |
| 5 | best_party | 9 | paired | -0.02239 | -0.00156 |
| 5 | cost_aware | 9 | paired | -0.02239 | -0.00156 |
| 5 | diversity_selection | 9 | paired | -0.02239 | -0.00156 |
| 5 | dynamic_selection | 9 | paired | -0.38559 | -0.01275 |
| 5 | equal_weights | 9 | paired | -0.38559 | -0.01275 |
| 5 | exhaustive_selection | 9 | paired | -0.02239 | -0.00156 |
| 5 | forward_selection | 9 | paired | -0.02239 | -0.00156 |
| 5 | learned_weights | 9 | paired | -0.02080 | -0.00138 |
| 5 | stacking | 9 | paired | -0.02660 | -0.00162 |
| 5 | threshold | 9 | paired | -0.02239 | -0.00156 |
| 5 | top_k | 9 | paired | -0.02239 | -0.00156 |
| 6 | – | 9 | paired | -0.38559 | -0.01275 |
| 7 | backward_elimination | 4 | paired | +0.00790 | +0.00150 |
| 7 | best_party | 4 | paired | +0.00724 | +0.00081 |
| 7 | cost_aware | 4 | paired | +0.00724 | +0.00081 |
| 7 | diversity_selection | 4 | paired | +0.00724 | +0.00081 |
| 7 | dynamic_selection | 4 | paired | -0.06539 | -0.00213 |
| 7 | equal_weights | 4 | paired | +0.00790 | +0.00150 |
| 7 | exhaustive_selection | 4 | paired | +0.00790 | +0.00150 |
| 7 | forward_selection | 4 | paired | +0.00724 | +0.00081 |
| 7 | learned_weights | 4 | paired | +0.01264 | +0.00181 |
| 7 | stacking | 4 | paired | +0.00885 | +0.00156 |
| 7 | threshold | 4 | paired | +0.00790 | +0.00150 |
| 7 | top_k | 4 | paired | +0.00790 | +0.00150 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00640 | -0.00038 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12746 | -0.00410 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12495 | -0.00354 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00640 | -0.00038 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.17581 | -0.00598 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00056 | +0.00046 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00410 | -0.00004 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00408 | +0.00029 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00388 | +0.00019 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00410 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0757 | 0.1344 | – | 4333568 | – |
| 2 | – | – | 261.1133 | – | backward_elimination 0.7058, best_party 0.0804, cost_aware 0.0889, diversity_selection 0.3287, dynamic_selection 0.5778, equal_weights 0.1728, exhaustive_selection 0.1597, forward_selection 0.1627, learned_weights 0.2269, stacking 0.2610, threshold 0.2367, top_k 0.2647 | 22917120 | – |
| 3 | – | – | 0.0697 | 0.1436 | – | 3985408 | – |
| 4 | – | – | 32.4886 | 0.3063 | – | – | – |
| 5 | – | – | 73.4369 | – | backward_elimination 0.0948, best_party 0.1722, cost_aware 0.1450, diversity_selection 0.1595, dynamic_selection 0.5505, equal_weights 0.4311, exhaustive_selection 0.1329, forward_selection 0.1658, learned_weights 0.4814, stacking 0.6027, threshold 0.0555, top_k 0.0561 | 22695936 | – |
| 6 | – | – | 0.0659 | 0.1151 | – | 4820992 | – |
| 7 | – | – | 227.3084 | – | backward_elimination 0.4250, best_party 0.1288, cost_aware 0.1349, diversity_selection 0.1928, dynamic_selection 0.3001, equal_weights 0.3868, exhaustive_selection 0.2403, forward_selection 0.0876, learned_weights 0.3056, stacking 0.5861, threshold 0.1464, top_k 0.2164 | 23764992 | – |
| 8 | – | – | 134.5502 | 0.1839 | – | – | – |
| 9 | – | – | 103.2999 | 0.2953 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
