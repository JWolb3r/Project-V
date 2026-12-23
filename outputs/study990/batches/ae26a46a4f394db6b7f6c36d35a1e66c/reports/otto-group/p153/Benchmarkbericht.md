# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | neural_network | 42 | central | identity / 1 | 0.46554 | 0.68277 |
| 2 | otto-group | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22945 | 0.51802 |
| 2 | otto-group | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26809 | 0.53264 |
| 2 | otto-group | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31514 | 0.55438 |
| 2 | otto-group | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 2 | otto-group | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27256 | 0.53442 |
| 3 | otto-group | neural_network | 123 | central | identity / 1 | 0.51863 | 0.70847 |
| 4 | otto-group | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.30025 | 0.60819 |
| 4 | otto-group | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.28562 | 0.60512 |
| 4 | otto-group | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29230 | 0.60504 |
| 4 | otto-group | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.45178 | 0.67502 |
| 4 | otto-group | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 4 | otto-group | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 5 | otto-group | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29391 | 0.57967 |
| 6 | otto-group | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37543 | 0.62629 |
| 6 | otto-group | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39075 | 0.63761 |
| 6 | otto-group | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.42348 | 0.64601 |
| 6 | otto-group | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.52146 | 0.69562 |
| 6 | otto-group | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 6 | otto-group | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40642 | 0.62056 |
| 7 | otto-group | neural_network | 456 | central | identity / 1 | 0.04593 | 0.26050 |
| 8 | otto-group | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.04593 | 0.26050 |
| 9 | otto-group | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23348 | 0.55721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | +0.22663 | +0.27392 |
| 2 | best_party | 7 | paired | +0.22663 | +0.27392 |
| 2 | cost_aware | 7 | paired | +0.22663 | +0.27392 |
| 2 | diversity_selection | 7 | paired | +0.22663 | +0.27392 |
| 2 | dynamic_selection | 7 | paired | +0.22663 | +0.27392 |
| 2 | equal_weights | 7 | paired | +0.18353 | +0.25751 |
| 2 | exhaustive_selection | 7 | paired | +0.22663 | +0.27392 |
| 2 | forward_selection | 7 | paired | +0.22663 | +0.27392 |
| 2 | learned_weights | 7 | paired | +0.22216 | +0.27214 |
| 2 | stacking | 7 | paired | +0.26921 | +0.29388 |
| 2 | threshold | 7 | paired | +0.22663 | +0.27392 |
| 2 | top_k | 7 | paired | +0.22663 | +0.27392 |
| 4 | backward_elimination | 1 | paired | -0.17163 | -0.10310 |
| 4 | best_party | 1 | paired | -0.17163 | -0.10310 |
| 4 | cost_aware | 1 | paired | -0.17163 | -0.10310 |
| 4 | diversity_selection | 1 | paired | -0.17163 | -0.10310 |
| 4 | dynamic_selection | 1 | paired | -0.16529 | -0.07458 |
| 4 | equal_weights | 1 | paired | -0.17992 | -0.07765 |
| 4 | exhaustive_selection | 1 | paired | -0.17163 | -0.10310 |
| 4 | forward_selection | 1 | paired | -0.17163 | -0.10310 |
| 4 | learned_weights | 1 | paired | -0.17324 | -0.07773 |
| 4 | stacking | 1 | paired | -0.01377 | -0.00776 |
| 4 | threshold | 1 | paired | -0.17163 | -0.10310 |
| 4 | top_k | 1 | paired | -0.17163 | -0.10310 |
| 5 | – | 1 | paired | -0.17163 | -0.10310 |
| 6 | backward_elimination | 3 | paired | -0.11221 | -0.08791 |
| 6 | best_party | 3 | paired | -0.11221 | -0.08791 |
| 6 | cost_aware | 3 | paired | -0.11221 | -0.08791 |
| 6 | diversity_selection | 3 | paired | -0.11221 | -0.08791 |
| 6 | dynamic_selection | 3 | paired | -0.14321 | -0.08218 |
| 6 | equal_weights | 3 | paired | -0.12789 | -0.07086 |
| 6 | exhaustive_selection | 3 | paired | -0.11221 | -0.08791 |
| 6 | forward_selection | 3 | paired | -0.11221 | -0.08791 |
| 6 | learned_weights | 3 | paired | -0.09515 | -0.06246 |
| 6 | stacking | 3 | paired | +0.00283 | -0.01285 |
| 6 | threshold | 3 | paired | -0.11221 | -0.08791 |
| 6 | top_k | 3 | paired | -0.11221 | -0.08791 |
| 8 | – | 7 | paired | -0.00000 | +0.00000 |
| 9 | – | 3 | paired | -0.28516 | -0.15126 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04143 | +0.03633 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.08609 | +0.09109 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01541 | +0.04398 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15226 | -0.08479 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01907 | +0.02763 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02729 | +0.03905 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 78.0066 | 0.1382 | – | – | – |
| 2 | – | – | 71.7280 | – | backward_elimination 0.1568, best_party 0.1736, cost_aware 0.0552, diversity_selection 0.0601, dynamic_selection 0.1016, equal_weights 0.1479, exhaustive_selection 0.0680, forward_selection 0.1355, learned_weights 0.1071, stacking 0.3508, threshold 0.1555, top_k 0.1771 | 10915840 | – |
| 3 | – | – | 71.2296 | 0.1482 | – | – | – |
| 4 | – | – | 127.2868 | – | backward_elimination 0.1583, best_party 0.1460, cost_aware 0.1404, diversity_selection 0.0592, dynamic_selection 0.1290, equal_weights 0.1434, exhaustive_selection 0.0742, forward_selection 0.0811, learned_weights 0.1783, stacking 0.1726, threshold 0.0959, top_k 0.0849 | 12693504 | – |
| 5 | – | – | 0.0487 | 0.0910 | – | 1155072 | – |
| 6 | – | – | 120.2189 | – | backward_elimination 0.0946, best_party 0.0993, cost_aware 0.0529, diversity_selection 0.0500, dynamic_selection 0.1089, equal_weights 0.3105, exhaustive_selection 0.0541, forward_selection 0.0552, learned_weights 0.1198, stacking 0.1153, threshold 0.0485, top_k 0.0571 | 10747904 | – |
| 7 | – | – | 1.2398 | 0.1260 | – | – | – |
| 8 | – | – | 0.0422 | 0.1465 | – | 1581056 | – |
| 9 | – | – | 0.0339 | 0.1027 | – | 1503232 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
