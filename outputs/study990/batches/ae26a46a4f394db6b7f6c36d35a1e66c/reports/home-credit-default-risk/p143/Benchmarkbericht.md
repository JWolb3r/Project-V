# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47895 | 0.91921 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51095 | 0.91900 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51925 | 0.91880 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48199 | 0.91934 |
| 8 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47895 | 0.91921 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47917 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51168 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01637 | -0.00047 |
| 4 | – | 3 | paired | -0.01743 | -0.00033 |
| 5 | backward_elimination | 6 | paired | -0.01809 | -0.00018 |
| 5 | best_party | 6 | paired | -0.01747 | -0.00010 |
| 5 | cost_aware | 6 | paired | -0.01747 | -0.00010 |
| 5 | diversity_selection | 6 | paired | -0.01747 | -0.00010 |
| 5 | dynamic_selection | 6 | paired | -0.01808 | -0.00011 |
| 5 | equal_weights | 6 | paired | -0.01808 | -0.00011 |
| 5 | exhaustive_selection | 6 | paired | -0.01747 | -0.00010 |
| 5 | forward_selection | 6 | paired | -0.01747 | -0.00010 |
| 5 | learned_weights | 6 | paired | -0.01808 | -0.00011 |
| 5 | stacking | 6 | paired | +0.01391 | -0.00039 |
| 5 | threshold | 6 | paired | -0.01808 | -0.00011 |
| 5 | top_k | 6 | paired | -0.01747 | -0.00010 |
| 7 | backward_elimination | 3 | paired | -0.01743 | -0.00033 |
| 7 | best_party | 3 | paired | -0.01441 | -0.00026 |
| 7 | cost_aware | 3 | paired | -0.01441 | -0.00026 |
| 7 | diversity_selection | 3 | paired | -0.01441 | -0.00026 |
| 7 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 7 | equal_weights | 3 | paired | -0.01743 | -0.00033 |
| 7 | exhaustive_selection | 3 | paired | -0.01441 | -0.00026 |
| 7 | forward_selection | 3 | paired | -0.01441 | -0.00026 |
| 7 | learned_weights | 3 | paired | -0.01743 | -0.00033 |
| 7 | stacking | 3 | paired | +0.02285 | -0.00080 |
| 7 | threshold | 3 | paired | -0.01743 | -0.00033 |
| 7 | top_k | 3 | paired | -0.01441 | -0.00026 |
| 8 | – | 6 | paired | -0.01809 | -0.00018 |
| 9 | backward_elimination | 1 | paired | -0.01617 | -0.00049 |
| 9 | best_party | 1 | paired | -0.01597 | -0.00049 |
| 9 | cost_aware | 1 | paired | -0.01597 | -0.00049 |
| 9 | diversity_selection | 1 | paired | -0.01597 | -0.00049 |
| 9 | dynamic_selection | 1 | paired | -0.01637 | -0.00047 |
| 9 | equal_weights | 1 | paired | -0.01637 | -0.00047 |
| 9 | exhaustive_selection | 1 | paired | -0.01597 | -0.00049 |
| 9 | forward_selection | 1 | paired | -0.01597 | -0.00049 |
| 9 | learned_weights | 1 | paired | -0.01637 | -0.00047 |
| 9 | stacking | 1 | paired | +0.01634 | -0.00044 |
| 9 | threshold | 1 | paired | -0.01637 | -0.00047 |
| 9 | top_k | 1 | paired | -0.01597 | -0.00049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01723 | -0.00033 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01770 | -0.00054 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01730 | -0.00033 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01729 | -0.00030 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01595 | -0.00028 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.1315 | 1.0360 | – | – | – |
| 2 | – | – | 0.0999 | 0.7857 | – | 7372800 | – |
| 3 | – | – | 17.6196 | 1.2193 | – | – | – |
| 4 | – | – | 0.0900 | 0.7428 | – | 7372800 | – |
| 5 | – | – | 16.4108 | – | backward_elimination 0.6407, best_party 0.4419, cost_aware 0.7762, diversity_selection 0.7956, dynamic_selection 3.2728, equal_weights 2.2209, exhaustive_selection 0.7158, forward_selection 0.5146, learned_weights 3.1872, stacking 3.7396, threshold 2.4631, top_k 0.6747 | 18313216 | – |
| 6 | – | – | 18.0139 | 1.0524 | – | – | – |
| 7 | – | – | 14.6241 | – | backward_elimination 0.6376, best_party 0.5725, cost_aware 0.5178, diversity_selection 0.5694, dynamic_selection 2.8538, equal_weights 2.7795, exhaustive_selection 0.5357, forward_selection 0.8680, learned_weights 3.1221, stacking 3.3206, threshold 2.9707, top_k 0.5218 | 35545088 | – |
| 8 | – | – | 0.0771 | 0.5863 | – | 8187904 | – |
| 9 | – | – | 24.4296 | – | backward_elimination 0.8249, best_party 0.4574, cost_aware 0.4770, diversity_selection 0.8935, dynamic_selection 2.6538, equal_weights 2.3782, exhaustive_selection 0.8787, forward_selection 0.5978, learned_weights 2.7014, stacking 2.3567, threshold 2.4277, top_k 0.7280 | 30117888 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
