# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49572 | 0.91857 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47956 | 0.91924 |
| 2 | home-credit-default-risk | linear_svm | 456 | central | identity / 1 | 0.48927 | 0.91942 |
| 3 | home-credit-default-risk | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | linear_svm | 42 | central | identity / 1 | 0.48719 | 0.91904 |
| 5 | home-credit-default-risk | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49703 | 0.91896 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 8 | home-credit-default-risk | linear_svm | 123 | central | identity / 1 | 0.49026 | 0.91950 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49796 | 0.91898 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00822 | +0.00023 |
| 1 | best_party | 4 | paired | -0.00763 | +0.00020 |
| 1 | cost_aware | 4 | paired | -0.00763 | +0.00020 |
| 1 | diversity_selection | 4 | paired | -0.00763 | +0.00020 |
| 1 | dynamic_selection | 4 | paired | -0.00822 | +0.00023 |
| 1 | equal_weights | 4 | paired | -0.00822 | +0.00023 |
| 1 | exhaustive_selection | 4 | paired | -0.00763 | +0.00020 |
| 1 | forward_selection | 4 | paired | -0.00763 | +0.00020 |
| 1 | learned_weights | 4 | paired | -0.00822 | +0.00023 |
| 1 | stacking | 4 | paired | +0.00854 | -0.00047 |
| 1 | threshold | 4 | paired | -0.00822 | +0.00023 |
| 1 | top_k | 4 | paired | -0.00763 | +0.00020 |
| 3 | – | 4 | paired | -0.00822 | +0.00023 |
| 5 | – | 8 | paired | -0.01109 | -0.00021 |
| 6 | – | 2 | paired | -0.01030 | -0.00015 |
| 7 | backward_elimination | 2 | paired | -0.01011 | -0.00018 |
| 7 | best_party | 2 | paired | -0.01030 | -0.00016 |
| 7 | cost_aware | 2 | paired | -0.01030 | -0.00016 |
| 7 | diversity_selection | 2 | paired | -0.01030 | -0.00016 |
| 7 | dynamic_selection | 2 | paired | -0.01030 | -0.00015 |
| 7 | equal_weights | 2 | paired | -0.01030 | -0.00015 |
| 7 | exhaustive_selection | 2 | paired | -0.01030 | -0.00016 |
| 7 | forward_selection | 2 | paired | -0.01030 | -0.00016 |
| 7 | learned_weights | 2 | paired | -0.01030 | -0.00015 |
| 7 | stacking | 2 | paired | +0.00776 | -0.00046 |
| 7 | threshold | 2 | paired | -0.01030 | -0.00015 |
| 7 | top_k | 2 | paired | -0.01030 | -0.00016 |
| 9 | backward_elimination | 8 | paired | -0.01089 | -0.00023 |
| 9 | best_party | 8 | paired | -0.01089 | -0.00023 |
| 9 | cost_aware | 8 | paired | -0.01089 | -0.00023 |
| 9 | diversity_selection | 8 | paired | -0.01089 | -0.00023 |
| 9 | dynamic_selection | 8 | paired | -0.01130 | -0.00023 |
| 9 | equal_weights | 8 | paired | -0.01130 | -0.00023 |
| 9 | exhaustive_selection | 8 | paired | -0.01089 | -0.00023 |
| 9 | forward_selection | 8 | paired | -0.01089 | -0.00023 |
| 9 | learned_weights | 8 | paired | -0.01130 | -0.00023 |
| 9 | stacking | 8 | paired | +0.00770 | -0.00052 |
| 9 | threshold | 8 | paired | -0.01130 | -0.00023 |
| 9 | top_k | 8 | paired | -0.01089 | -0.00023 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00800 | -0.00048 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00994 | -0.00005 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00987 | -0.00004 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00974 | -0.00006 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00961 | -0.00007 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 20.4712 | – | backward_elimination 0.1632, best_party 0.2022, cost_aware 0.1621, diversity_selection 0.1442, dynamic_selection 0.8259, equal_weights 0.7954, exhaustive_selection 0.1531, forward_selection 0.1295, learned_weights 0.6908, stacking 0.6569, threshold 0.6462, top_k 0.1503 | – | – |
| 2 | – | – | 85.0703 | 0.4622 | – | – | – |
| 3 | – | – | 0.0226 | 0.2827 | – | – | – |
| 4 | – | – | 98.0631 | 0.4963 | – | – | – |
| 5 | – | – | 0.0307 | 0.2841 | – | – | – |
| 6 | – | – | 0.0174 | 0.2266 | – | – | – |
| 7 | – | – | 17.6434 | – | backward_elimination 0.1525, best_party 0.1362, cost_aware 0.1544, diversity_selection 0.1764, dynamic_selection 0.8104, equal_weights 0.7366, exhaustive_selection 0.1463, forward_selection 0.1558, learned_weights 0.7123, stacking 0.7276, threshold 0.8210, top_k 0.1892 | – | – |
| 8 | – | – | 91.3908 | 0.4017 | – | – | – |
| 9 | – | – | 18.0574 | – | backward_elimination 0.1949, best_party 0.2195, cost_aware 0.1800, diversity_selection 0.1730, dynamic_selection 0.8694, equal_weights 0.8958, exhaustive_selection 0.1647, forward_selection 0.1593, learned_weights 0.8674, stacking 1.1432, threshold 1.0532, top_k 0.1968 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
