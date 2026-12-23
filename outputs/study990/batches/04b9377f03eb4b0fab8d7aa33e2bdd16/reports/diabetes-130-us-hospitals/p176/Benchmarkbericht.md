# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32708 | 0.54291 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24342 | 0.54228 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26446 | 0.54981 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34670 | 0.57144 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36787 | 0.57521 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36094 | 0.56489 |
| 5 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32352 | 0.55022 |
| 6 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32303 | 0.55284 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23887 | 0.54343 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31440 | 0.55357 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32171 | 0.55485 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32303 | 0.55284 |
| 8 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33131 | 0.53638 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.23618 | 0.54366 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.24582 | 0.54701 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33857 | 0.57085 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35499 | 0.57238 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33342 | 0.56927 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35114 | 0.56646 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | +0.09347 | +0.00347 |
| 4 | backward_elimination | 2 | paired | +0.12733 | +0.02545 |
| 4 | best_party | 2 | paired | +0.12733 | +0.02545 |
| 4 | cost_aware | 2 | paired | +0.12733 | +0.02545 |
| 4 | diversity_selection | 2 | paired | +0.12733 | +0.02545 |
| 4 | dynamic_selection | 2 | paired | +0.00981 | +0.00284 |
| 4 | equal_weights | 2 | paired | +0.03085 | +0.01037 |
| 4 | exhaustive_selection | 2 | paired | +0.12733 | +0.02545 |
| 4 | forward_selection | 2 | paired | +0.12733 | +0.02545 |
| 4 | learned_weights | 2 | paired | +0.11309 | +0.03200 |
| 4 | stacking | 2 | paired | +0.13427 | +0.03577 |
| 4 | threshold | 2 | paired | +0.12733 | +0.02545 |
| 4 | top_k | 2 | paired | +0.12733 | +0.02545 |
| 5 | – | 1 | paired | +0.08904 | +0.00769 |
| 7 | – | 6 | paired | -0.15210 | -0.03746 |
| 8 | backward_elimination | 1 | paired | +0.09684 | -0.00616 |
| 8 | best_party | 1 | paired | +0.09684 | -0.00616 |
| 8 | cost_aware | 1 | paired | +0.09684 | -0.00616 |
| 8 | diversity_selection | 1 | paired | +0.08855 | +0.01030 |
| 8 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 1 | paired | +0.00439 | +0.00089 |
| 8 | exhaustive_selection | 1 | paired | +0.09684 | -0.00616 |
| 8 | forward_selection | 1 | paired | +0.09684 | -0.00616 |
| 8 | learned_weights | 1 | paired | +0.07992 | +0.01104 |
| 8 | stacking | 1 | paired | +0.08724 | +0.01232 |
| 8 | threshold | 1 | paired | +0.08855 | +0.01030 |
| 8 | top_k | 1 | paired | +0.09684 | -0.00616 |
| 9 | backward_elimination | 6 | paired | -0.03563 | -0.01426 |
| 9 | best_party | 6 | paired | -0.03563 | -0.01426 |
| 9 | cost_aware | 6 | paired | -0.03563 | -0.01426 |
| 9 | diversity_selection | 6 | paired | -0.03563 | -0.01426 |
| 9 | dynamic_selection | 6 | paired | -0.15060 | -0.03707 |
| 9 | equal_weights | 6 | paired | -0.14096 | -0.03371 |
| 9 | exhaustive_selection | 6 | paired | -0.03563 | -0.01426 |
| 9 | forward_selection | 6 | paired | -0.03563 | -0.01426 |
| 9 | learned_weights | 6 | paired | -0.04821 | -0.00987 |
| 9 | stacking | 6 | paired | -0.03178 | -0.00834 |
| 9 | threshold | 6 | paired | -0.05335 | -0.01145 |
| 9 | top_k | 6 | paired | -0.03563 | -0.01426 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03524 | -0.00748 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05418 | +0.00810 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04827 | +0.01106 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01014 | -0.00877 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06008 | +0.00716 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04693 | -0.01141 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06324 | +0.01325 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06285 | +0.00167 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1800 | 0.6656 | – | – | – |
| 2 | – | – | 6.1872 | 0.6267 | – | – | – |
| 3 | – | – | 0.0357 | 0.2238 | – | 13959168 | – |
| 4 | – | – | 363.6307 | – | backward_elimination 0.1686, best_party 0.1270, cost_aware 0.1344, diversity_selection 0.1323, dynamic_selection 0.6013, equal_weights 0.7386, exhaustive_selection 0.1528, forward_selection 0.1538, learned_weights 0.6533, stacking 0.6110, threshold 0.1646, top_k 0.1538 | 99463168 | – |
| 5 | – | – | 0.0327 | 0.1860 | – | 15331328 | – |
| 6 | – | – | 266.9740 | 0.7905 | – | – | – |
| 7 | – | – | 0.0332 | 0.2081 | – | 12185600 | – |
| 8 | – | – | 215.9471 | – | backward_elimination 0.1298, best_party 0.1779, cost_aware 0.1497, diversity_selection 0.3111, dynamic_selection 0.6886, equal_weights 0.7317, exhaustive_selection 0.1676, forward_selection 0.1399, learned_weights 0.6671, stacking 0.7446, threshold 0.2811, top_k 0.1359 | 94310400 | – |
| 9 | – | – | 256.0194 | – | backward_elimination 0.1215, best_party 0.1342, cost_aware 0.1210, diversity_selection 0.1242, dynamic_selection 0.6482, equal_weights 0.6523, exhaustive_selection 0.1240, forward_selection 0.1974, learned_weights 0.6962, stacking 0.7816, threshold 0.3866, top_k 0.1685 | 92475392 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
