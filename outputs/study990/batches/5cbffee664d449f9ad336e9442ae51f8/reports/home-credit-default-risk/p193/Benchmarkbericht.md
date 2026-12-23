# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | knn | 456 | central | identity / 1 | 0.49827 | 0.91321 |
| 2 | home-credit-default-risk | knn | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49658 | 0.91327 |
| 3 | home-credit-default-risk | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 3 | home-credit-default-risk | knn | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47934 | 0.91916 |
| 3 | home-credit-default-risk | knn | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 3 | home-credit-default-risk | knn | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 3 | home-credit-default-risk | knn | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49702 | 0.91277 |
| 4 | home-credit-default-risk | knn | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48377 | 0.91480 |
| 5 | home-credit-default-risk | knn | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49556 | 0.91332 |
| 6 | home-credit-default-risk | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 6 | home-credit-default-risk | knn | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47935 | 0.91921 |
| 6 | home-credit-default-risk | knn | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 6 | home-credit-default-risk | knn | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47956 | 0.91922 |
| 6 | home-credit-default-risk | knn | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | knn | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47935 | 0.91921 |
| 6 | home-credit-default-risk | knn | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49794 | 0.91222 |
| 7 | home-credit-default-risk | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | knn | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 7 | home-credit-default-risk | knn | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 7 | home-credit-default-risk | knn | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | knn | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47896 | 0.91926 |
| 7 | home-credit-default-risk | knn | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49509 | 0.91306 |
| 8 | home-credit-default-risk | knn | 123 | central | identity / 1 | 0.50090 | 0.91334 |
| 9 | home-credit-default-risk | knn | 42 | central | identity / 1 | 0.49942 | 0.91345 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.00284 | -0.00018 |
| 3 | backward_elimination | 9 | paired | -0.00240 | -0.00068 |
| 3 | best_party | 9 | paired | -0.00240 | -0.00068 |
| 3 | cost_aware | 9 | paired | -0.00240 | -0.00068 |
| 3 | diversity_selection | 9 | paired | -0.00240 | -0.00068 |
| 3 | dynamic_selection | 9 | paired | -0.02045 | +0.00582 |
| 3 | equal_weights | 9 | paired | -0.02025 | +0.00582 |
| 3 | exhaustive_selection | 9 | paired | -0.00240 | -0.00068 |
| 3 | forward_selection | 9 | paired | -0.00240 | -0.00068 |
| 3 | learned_weights | 9 | paired | -0.02008 | +0.00571 |
| 3 | stacking | 9 | paired | -0.02025 | +0.00584 |
| 3 | threshold | 9 | paired | -0.02025 | +0.00582 |
| 3 | top_k | 9 | paired | -0.00240 | -0.00068 |
| 4 | – | 8 | paired | -0.01713 | +0.00146 |
| 5 | – | 1 | paired | -0.00271 | +0.00011 |
| 6 | backward_elimination | 8 | paired | -0.00296 | -0.00112 |
| 6 | best_party | 8 | paired | -0.00296 | -0.00112 |
| 6 | cost_aware | 8 | paired | -0.00296 | -0.00112 |
| 6 | diversity_selection | 8 | paired | -0.00296 | -0.00112 |
| 6 | dynamic_selection | 8 | paired | -0.02173 | +0.00593 |
| 6 | equal_weights | 8 | paired | -0.02155 | +0.00587 |
| 6 | exhaustive_selection | 8 | paired | -0.00296 | -0.00112 |
| 6 | forward_selection | 8 | paired | -0.00296 | -0.00112 |
| 6 | learned_weights | 8 | paired | -0.02134 | +0.00589 |
| 6 | stacking | 8 | paired | -0.02172 | +0.00595 |
| 6 | threshold | 8 | paired | -0.02155 | +0.00587 |
| 6 | top_k | 8 | paired | -0.00296 | -0.00112 |
| 7 | backward_elimination | 1 | paired | -0.00318 | -0.00015 |
| 7 | best_party | 1 | paired | -0.00318 | -0.00015 |
| 7 | cost_aware | 1 | paired | -0.00318 | -0.00015 |
| 7 | diversity_selection | 1 | paired | -0.00318 | -0.00015 |
| 7 | dynamic_selection | 1 | paired | -0.01930 | +0.00606 |
| 7 | equal_weights | 1 | paired | -0.01931 | +0.00605 |
| 7 | exhaustive_selection | 1 | paired | -0.00318 | -0.00015 |
| 7 | forward_selection | 1 | paired | -0.00318 | -0.00015 |
| 7 | learned_weights | 1 | paired | -0.01890 | +0.00605 |
| 7 | stacking | 1 | paired | -0.01930 | +0.00606 |
| 7 | threshold | 1 | paired | -0.01931 | +0.00605 |
| 7 | top_k | 1 | paired | -0.00318 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02049 | +0.00594 |
| knn | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02037 | +0.00591 |
| knn | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00756 | +0.00047 |
| knn | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00285 | -0.00065 |
| knn | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02011 | +0.00588 |
| knn | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02037 | +0.00591 |
| knn | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02042 | +0.00595 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.2418 | 248.5442 | – | – | – |
| 2 | – | – | 0.5673 | 115.7124 | – | 8318976 | – |
| 3 | – | – | 3.5285 | – | backward_elimination 115.1686, best_party 108.8618, cost_aware 113.9108, diversity_selection 108.7054, dynamic_selection 324.8651, equal_weights 333.8364, exhaustive_selection 106.7525, forward_selection 103.3812, learned_weights 312.8835, stacking 319.5864, threshold 310.1119, top_k 103.0179 | 23670784 | – |
| 4 | – | – | 0.4572 | 106.4210 | – | 7266304 | – |
| 5 | – | – | 0.4956 | 109.7467 | – | 7372800 | – |
| 6 | – | – | 4.1364 | – | backward_elimination 95.7148, best_party 108.4338, cost_aware 117.6652, diversity_selection 102.6400, dynamic_selection 318.9113, equal_weights 324.8759, exhaustive_selection 99.5845, forward_selection 106.6805, learned_weights 297.9869, stacking 336.4901, threshold 324.7498, top_k 106.8341 | 35143680 | – |
| 7 | – | – | 4.5854 | – | backward_elimination 113.5131, best_party 98.9312, cost_aware 109.9452, diversity_selection 106.3637, dynamic_selection 326.5875, equal_weights 322.9498, exhaustive_selection 102.1291, forward_selection 110.0468, learned_weights 313.4800, stacking 325.4592, threshold 315.0545, top_k 109.5740 | 35045376 | – |
| 8 | – | – | 5.5199 | 255.2986 | – | – | – |
| 9 | – | – | 5.0539 | 247.7498 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
