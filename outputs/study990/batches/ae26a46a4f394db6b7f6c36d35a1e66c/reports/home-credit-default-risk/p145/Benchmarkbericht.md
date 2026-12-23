# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50473 | 0.91930 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 1 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47896 | 0.91924 |
| 2 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50159 | 0.91888 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 8 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50576 | 0.91922 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47916 | 0.91924 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.01744 | -0.00036 |
| 1 | best_party | 3 | paired | -0.01744 | -0.00036 |
| 1 | cost_aware | 3 | paired | -0.01744 | -0.00036 |
| 1 | diversity_selection | 3 | paired | -0.01744 | -0.00036 |
| 1 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 1 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 1 | exhaustive_selection | 3 | paired | -0.01744 | -0.00036 |
| 1 | forward_selection | 3 | paired | -0.01744 | -0.00036 |
| 1 | learned_weights | 3 | paired | -0.01743 | -0.00033 |
| 1 | stacking | 3 | paired | +0.00833 | -0.00029 |
| 1 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 1 | top_k | 3 | paired | -0.01744 | -0.00036 |
| 4 | backward_elimination | 2 | paired | -0.01596 | -0.00047 |
| 4 | best_party | 2 | paired | -0.01596 | -0.00047 |
| 4 | cost_aware | 2 | paired | -0.01596 | -0.00047 |
| 4 | diversity_selection | 2 | paired | -0.01596 | -0.00047 |
| 4 | dynamic_selection | 2 | paired | -0.01637 | -0.00047 |
| 4 | equal_weights | 2 | paired | -0.01637 | -0.00047 |
| 4 | exhaustive_selection | 2 | paired | -0.01596 | -0.00047 |
| 4 | forward_selection | 2 | paired | -0.01596 | -0.00047 |
| 4 | learned_weights | 2 | paired | -0.01637 | -0.00047 |
| 4 | stacking | 2 | paired | +0.00625 | -0.00086 |
| 4 | threshold | 2 | paired | -0.01637 | -0.00047 |
| 4 | top_k | 2 | paired | -0.01596 | -0.00047 |
| 5 | – | 2 | paired | -0.01616 | -0.00046 |
| 6 | – | 7 | paired | -0.01788 | -0.00011 |
| 8 | – | 3 | paired | -0.01743 | -0.00033 |
| 9 | backward_elimination | 7 | paired | -0.01808 | -0.00011 |
| 9 | best_party | 7 | paired | -0.01789 | -0.00015 |
| 9 | cost_aware | 7 | paired | -0.01789 | -0.00015 |
| 9 | diversity_selection | 7 | paired | -0.01789 | -0.00015 |
| 9 | dynamic_selection | 7 | paired | -0.01808 | -0.00011 |
| 9 | equal_weights | 7 | paired | -0.01808 | -0.00011 |
| 9 | exhaustive_selection | 7 | paired | -0.01789 | -0.00015 |
| 9 | forward_selection | 7 | paired | -0.01789 | -0.00015 |
| 9 | learned_weights | 7 | paired | -0.01808 | -0.00011 |
| 9 | stacking | 7 | paired | +0.00872 | -0.00016 |
| 9 | threshold | 7 | paired | -0.01808 | -0.00011 |
| 9 | top_k | 7 | paired | -0.01789 | -0.00015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00777 | -0.00044 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01716 | -0.00030 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01716 | -0.00031 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01710 | -0.00033 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.2645 | – | backward_elimination 0.7859, best_party 0.7359, cost_aware 0.6515, diversity_selection 0.8088, dynamic_selection 5.9574, equal_weights 3.4489, exhaustive_selection 0.6489, forward_selection 0.8977, learned_weights 3.3694, stacking 3.8150, threshold 3.2440, top_k 0.7159 | 34295808 | – |
| 2 | – | – | 18.9059 | 1.2229 | – | – | – |
| 3 | – | – | 18.3538 | 1.0975 | – | – | – |
| 4 | – | – | 22.2019 | – | backward_elimination 0.7426, best_party 1.2154, cost_aware 0.5783, diversity_selection 0.7188, dynamic_selection 3.7556, equal_weights 3.8697, exhaustive_selection 0.7042, forward_selection 1.0627, learned_weights 3.2078, stacking 4.2442, threshold 4.0396, top_k 0.9174 | 30068736 | – |
| 5 | – | – | 0.1438 | 1.0983 | – | 5754880 | – |
| 6 | – | – | 0.0866 | 0.6319 | – | 7860224 | – |
| 7 | – | – | 18.9100 | 1.0968 | – | – | – |
| 8 | – | – | 0.1109 | 0.6705 | – | 7581696 | – |
| 9 | – | – | 16.4399 | – | backward_elimination 0.7142, best_party 0.5516, cost_aware 0.7963, diversity_selection 0.5850, dynamic_selection 2.7148, equal_weights 2.7737, exhaustive_selection 0.5379, forward_selection 0.5122, learned_weights 2.6201, stacking 3.0820, threshold 2.9209, top_k 0.6886 | 18882560 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
