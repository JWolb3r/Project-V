# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.23565 | 0.55373 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 4 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54215 | 0.72261 |
| 4 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53040 | 0.71534 |
| 4 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54215 | 0.72261 |
| 4 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55035 | 0.71388 |
| 4 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.57310 | 0.73352 |
| 4 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 4 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 5 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 6 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55233 | 0.71202 |
| 7 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33709 | 0.65005 |
| 8 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35039 | 0.65546 |
| 8 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37241 | 0.65692 |
| 8 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.48669 | 0.69716 |
| 8 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 8 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36921 | 0.64431 |
| 9 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |
| 9 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34231 | 0.61175 |
| 9 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34231 | 0.61175 |
| 9 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |
| 9 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34715 | 0.62169 |
| 9 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |
| 9 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |
| 9 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |
| 9 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34621 | 0.61918 |
| 9 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.45434 | 0.66071 |
| 9 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34231 | 0.61175 |
| 9 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35315 | 0.63058 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.18973 | +0.29323 |
| 4 | backward_elimination | 3 | paired | +0.03370 | +0.00356 |
| 4 | best_party | 3 | paired | +0.03370 | +0.00356 |
| 4 | cost_aware | 3 | paired | +0.03370 | +0.00356 |
| 4 | diversity_selection | 3 | paired | +0.02352 | +0.01414 |
| 4 | dynamic_selection | 3 | paired | +0.01176 | +0.00687 |
| 4 | equal_weights | 3 | paired | +0.02352 | +0.01414 |
| 4 | exhaustive_selection | 3 | paired | +0.03370 | +0.00356 |
| 4 | forward_selection | 3 | paired | +0.03370 | +0.00356 |
| 4 | learned_weights | 3 | paired | +0.03172 | +0.00541 |
| 4 | stacking | 3 | paired | +0.05446 | +0.02505 |
| 4 | threshold | 3 | paired | +0.03370 | +0.00356 |
| 4 | top_k | 3 | paired | +0.03370 | +0.00356 |
| 6 | – | 3 | paired | +0.03370 | +0.00356 |
| 7 | – | 2 | paired | -0.09633 | -0.03846 |
| 8 | backward_elimination | 2 | paired | -0.09633 | -0.03846 |
| 8 | best_party | 2 | paired | -0.09633 | -0.03846 |
| 8 | cost_aware | 2 | paired | -0.09633 | -0.03846 |
| 8 | diversity_selection | 2 | paired | -0.09633 | -0.03846 |
| 8 | dynamic_selection | 2 | paired | -0.12845 | -0.03272 |
| 8 | equal_weights | 2 | paired | -0.11515 | -0.02731 |
| 8 | exhaustive_selection | 2 | paired | -0.09633 | -0.03846 |
| 8 | forward_selection | 2 | paired | -0.09633 | -0.03846 |
| 8 | learned_weights | 2 | paired | -0.09313 | -0.02586 |
| 8 | stacking | 2 | paired | +0.02115 | +0.01438 |
| 8 | threshold | 2 | paired | -0.09633 | -0.03846 |
| 8 | top_k | 2 | paired | -0.09633 | -0.03846 |
| 9 | backward_elimination | 5 | paired | +0.30722 | +0.37007 |
| 9 | best_party | 5 | paired | +0.29638 | +0.35124 |
| 9 | cost_aware | 5 | paired | +0.29638 | +0.35124 |
| 9 | diversity_selection | 5 | paired | +0.30722 | +0.37007 |
| 9 | dynamic_selection | 5 | paired | +0.30122 | +0.36118 |
| 9 | equal_weights | 5 | paired | +0.30722 | +0.37007 |
| 9 | exhaustive_selection | 5 | paired | +0.30722 | +0.37007 |
| 9 | forward_selection | 5 | paired | +0.30722 | +0.37007 |
| 9 | learned_weights | 5 | paired | +0.30028 | +0.35868 |
| 9 | stacking | 5 | paired | +0.40842 | +0.40021 |
| 9 | threshold | 5 | paired | +0.29638 | +0.35124 |
| 9 | top_k | 5 | paired | +0.30722 | +0.37007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07962 | +0.11275 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07814 | +0.11525 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06151 | +0.11178 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07792 | +0.10545 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07792 | +0.10545 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07792 | +0.10545 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08153 | +0.11172 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07186 | +0.11897 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08153 | +0.11172 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08153 | +0.11172 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.16134 | +0.14655 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08153 | +0.11172 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04237 | +0.08611 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0343 | 0.0952 | – | 1564672 | – |
| 2 | – | – | 81.0095 | 0.2381 | – | – | – |
| 3 | – | – | 92.2868 | 0.3230 | – | – | – |
| 4 | – | – | 161.8742 | – | backward_elimination 0.0790, best_party 0.0807, cost_aware 0.0535, diversity_selection 0.1030, dynamic_selection 0.1064, equal_weights 0.2631, exhaustive_selection 0.0557, forward_selection 0.0819, learned_weights 0.1760, stacking 0.3326, threshold 0.1267, top_k 0.1457 | 10997760 | – |
| 5 | – | – | 2.0008 | 0.1473 | – | – | – |
| 6 | – | – | 0.0393 | 0.0981 | – | 1155072 | – |
| 7 | – | – | 0.0337 | 0.1215 | – | 1372160 | – |
| 8 | – | – | 148.2039 | – | backward_elimination 0.0689, best_party 0.0523, cost_aware 0.0532, diversity_selection 0.1185, dynamic_selection 0.3378, equal_weights 0.3431, exhaustive_selection 0.1588, forward_selection 0.1533, learned_weights 0.2914, stacking 0.2659, threshold 0.1865, top_k 0.1414 | 12324864 | – |
| 9 | – | – | 191.3283 | – | backward_elimination 0.2447, best_party 0.0595, cost_aware 0.0928, diversity_selection 0.1625, dynamic_selection 0.2048, equal_weights 0.2538, exhaustive_selection 0.2800, forward_selection 0.2810, learned_weights 0.2662, stacking 0.0914, threshold 0.0554, top_k 0.0972 | 11165696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
