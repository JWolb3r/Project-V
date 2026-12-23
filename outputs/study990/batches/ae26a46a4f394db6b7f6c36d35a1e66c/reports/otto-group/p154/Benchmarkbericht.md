# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.22945 | 0.51802 |
| 1 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.26809 | 0.53264 |
| 1 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.31514 | 0.55438 |
| 1 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 1 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 3 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.04593 | 0.26050 |
| 4 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 5 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 6 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.30025 | 0.60819 |
| 6 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.28562 | 0.60512 |
| 6 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29230 | 0.60504 |
| 6 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.45178 | 0.67502 |
| 6 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.29391 | 0.57967 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.23348 | 0.55721 |
| 9 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.37543 | 0.62629 |
| 9 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.39075 | 0.63761 |
| 9 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.42348 | 0.64601 |
| 9 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.52146 | 0.69562 |
| 9 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |
| 9 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.40642 | 0.62056 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.22663 | +0.27392 |
| 1 | best_party | 7 | paired | +0.22663 | +0.27392 |
| 1 | cost_aware | 7 | paired | +0.22663 | +0.27392 |
| 1 | diversity_selection | 7 | paired | +0.22663 | +0.27392 |
| 1 | dynamic_selection | 7 | paired | +0.22663 | +0.27392 |
| 1 | equal_weights | 7 | paired | +0.18353 | +0.25751 |
| 1 | exhaustive_selection | 7 | paired | +0.22663 | +0.27392 |
| 1 | forward_selection | 7 | paired | +0.22663 | +0.27392 |
| 1 | learned_weights | 7 | paired | +0.22216 | +0.27214 |
| 1 | stacking | 7 | paired | +0.26921 | +0.29388 |
| 1 | threshold | 7 | paired | +0.22663 | +0.27392 |
| 1 | top_k | 7 | paired | +0.22663 | +0.27392 |
| 3 | – | 7 | paired | -0.00000 | +0.00000 |
| 4 | – | 2 | paired | -0.17163 | -0.10310 |
| 6 | backward_elimination | 2 | paired | -0.17163 | -0.10310 |
| 6 | best_party | 2 | paired | -0.17163 | -0.10310 |
| 6 | cost_aware | 2 | paired | -0.17163 | -0.10310 |
| 6 | diversity_selection | 2 | paired | -0.17163 | -0.10310 |
| 6 | dynamic_selection | 2 | paired | -0.16529 | -0.07458 |
| 6 | equal_weights | 2 | paired | -0.17992 | -0.07765 |
| 6 | exhaustive_selection | 2 | paired | -0.17163 | -0.10310 |
| 6 | forward_selection | 2 | paired | -0.17163 | -0.10310 |
| 6 | learned_weights | 2 | paired | -0.17324 | -0.07773 |
| 6 | stacking | 2 | paired | -0.01377 | -0.00776 |
| 6 | threshold | 2 | paired | -0.17163 | -0.10310 |
| 6 | top_k | 2 | paired | -0.17163 | -0.10310 |
| 8 | – | 5 | paired | -0.28516 | -0.15126 |
| 9 | backward_elimination | 5 | paired | -0.11221 | -0.08791 |
| 9 | best_party | 5 | paired | -0.11221 | -0.08791 |
| 9 | cost_aware | 5 | paired | -0.11221 | -0.08791 |
| 9 | diversity_selection | 5 | paired | -0.11221 | -0.08791 |
| 9 | dynamic_selection | 5 | paired | -0.14321 | -0.08218 |
| 9 | equal_weights | 5 | paired | -0.12789 | -0.07086 |
| 9 | exhaustive_selection | 5 | paired | -0.11221 | -0.08791 |
| 9 | forward_selection | 5 | paired | -0.11221 | -0.08791 |
| 9 | learned_weights | 5 | paired | -0.09515 | -0.06246 |
| 9 | stacking | 5 | paired | +0.00283 | -0.01285 |
| 9 | threshold | 5 | paired | -0.11221 | -0.08791 |
| 9 | top_k | 5 | paired | -0.11221 | -0.08791 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08609 | +0.09109 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04143 | +0.03633 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01541 | +0.04398 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15226 | -0.08479 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02729 | +0.03905 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 92.4688 | – | backward_elimination 0.1603, best_party 0.1412, cost_aware 0.1382, diversity_selection 0.0885, dynamic_selection 0.1298, equal_weights 0.1118, exhaustive_selection 0.0572, forward_selection 0.0544, learned_weights 0.1369, stacking 0.1176, threshold 0.0559, top_k 0.0605 | 10805248 | – |
| 2 | – | – | 80.2893 | 0.2098 | – | – | – |
| 3 | – | – | 0.0453 | 0.1486 | – | 1323008 | – |
| 4 | – | – | 0.0364 | 0.1627 | – | 1163264 | – |
| 5 | – | – | 71.6655 | 0.1696 | – | – | – |
| 6 | – | – | 124.8790 | – | backward_elimination 0.1330, best_party 0.1261, cost_aware 0.1505, diversity_selection 0.0470, dynamic_selection 0.3286, equal_weights 0.2451, exhaustive_selection 0.0884, forward_selection 0.0793, learned_weights 0.1594, stacking 0.1645, threshold 0.0786, top_k 0.0895 | 12451840 | – |
| 7 | – | – | 2.3670 | 0.2324 | – | – | – |
| 8 | – | – | 0.0485 | 0.1699 | – | 1269760 | – |
| 9 | – | – | 123.3099 | – | backward_elimination 0.0749, best_party 0.0605, cost_aware 0.0619, diversity_selection 0.0696, dynamic_selection 0.1572, equal_weights 0.1418, exhaustive_selection 0.0675, forward_selection 0.0851, learned_weights 0.2081, stacking 0.2274, threshold 0.0854, top_k 0.0936 | 11272192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
