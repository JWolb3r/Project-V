# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51332 | 0.71398 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26496 | 0.27825 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48535 | 0.64470 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49038 | 0.65865 |
| 3 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51957 | 0.72868 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27640 | 0.29325 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48988 | 0.65743 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49442 | 0.67171 |
| 5 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.08816 | 0.09234 |
| 7 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.31232 | 0.34442 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.46266 | 0.59571 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.16002 | 0.16004 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44532 | 0.55921 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44785 | 0.56389 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.35545 | +0.52334 |
| 2 | best_party | 5 | paired | +0.35545 | +0.52334 |
| 2 | cost_aware | 5 | paired | +0.35545 | +0.52334 |
| 2 | diversity_selection | 5 | paired | +0.35545 | +0.52334 |
| 2 | dynamic_selection | 5 | paired | +0.37839 | +0.57867 |
| 2 | equal_weights | 5 | paired | +0.13004 | +0.14294 |
| 2 | exhaustive_selection | 5 | paired | +0.35545 | +0.52334 |
| 2 | forward_selection | 5 | paired | +0.35545 | +0.52334 |
| 2 | learned_weights | 5 | paired | +0.35042 | +0.50939 |
| 2 | stacking | 5 | paired | +0.34405 | +0.78396 |
| 2 | threshold | 5 | paired | +0.35545 | +0.52334 |
| 2 | top_k | 5 | paired | +0.35545 | +0.52334 |
| 3 | – | 9 | paired | +0.35135 | +0.52853 |
| 4 | backward_elimination | 9 | paired | +0.35135 | +0.52853 |
| 4 | best_party | 9 | paired | +0.35135 | +0.52853 |
| 4 | cost_aware | 9 | paired | +0.35135 | +0.52853 |
| 4 | diversity_selection | 9 | paired | +0.35135 | +0.52853 |
| 4 | dynamic_selection | 9 | paired | +0.37650 | +0.58550 |
| 4 | equal_weights | 9 | paired | +0.13333 | +0.15007 |
| 4 | exhaustive_selection | 9 | paired | +0.35135 | +0.52853 |
| 4 | forward_selection | 9 | paired | +0.35135 | +0.52853 |
| 4 | learned_weights | 9 | paired | +0.34681 | +0.51425 |
| 4 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 4 | threshold | 9 | paired | +0.35135 | +0.52853 |
| 4 | top_k | 9 | paired | +0.35135 | +0.52853 |
| 6 | – | 1 | paired | -0.04913 | -0.04522 |
| 7 | – | 5 | paired | +0.17739 | +0.20911 |
| 8 | backward_elimination | 1 | paired | +0.31056 | +0.42634 |
| 8 | best_party | 1 | paired | +0.31056 | +0.42634 |
| 8 | cost_aware | 1 | paired | +0.31056 | +0.42634 |
| 8 | diversity_selection | 1 | paired | +0.31056 | +0.42634 |
| 8 | dynamic_selection | 1 | paired | +0.32537 | +0.45816 |
| 8 | equal_weights | 1 | paired | +0.02272 | +0.02249 |
| 8 | exhaustive_selection | 1 | paired | +0.31056 | +0.42634 |
| 8 | forward_selection | 1 | paired | +0.31056 | +0.42634 |
| 8 | learned_weights | 1 | paired | +0.30802 | +0.42165 |
| 8 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 8 | threshold | 1 | paired | +0.31056 | +0.42634 |
| 8 | top_k | 1 | paired | +0.31056 | +0.42634 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.09536 | +0.10517 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15987 | +0.23081 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33509 | +0.48177 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.33912 | +0.49273 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.36009 | +0.54078 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.9375 | 3.8082 | – | – | – |
| 2 | – | – | 5.0920 | – | backward_elimination 0.8358, best_party 0.8708, cost_aware 1.0818, diversity_selection 0.9231, dynamic_selection 2.8333, equal_weights 3.0600, exhaustive_selection 0.7243, forward_selection 0.7070, learned_weights 2.5988, stacking 4.0417, threshold 0.6325, top_k 0.8387 | 26320896 | – |
| 3 | – | – | 0.1490 | 1.3800 | – | 7221248 | – |
| 4 | – | – | 3.0780 | – | backward_elimination 0.8406, best_party 0.7480, cost_aware 0.9151, diversity_selection 1.0556, dynamic_selection 2.6466, equal_weights 3.3222, exhaustive_selection 0.9301, forward_selection 0.9154, learned_weights 2.8307, stacking 3.5346, threshold 0.8911, top_k 0.8224 | 33681408 | – |
| 5 | – | – | 13.8586 | 3.2067 | – | – | – |
| 6 | – | – | 0.3026 | 2.2059 | – | 6295552 | – |
| 7 | – | – | 0.2681 | 2.4013 | – | 7036928 | – |
| 8 | – | – | 4.9189 | – | backward_elimination 0.8536, best_party 0.8161, cost_aware 0.6717, diversity_selection 0.9310, dynamic_selection 3.0390, equal_weights 2.9407, exhaustive_selection 0.9553, forward_selection 1.3660, learned_weights 3.2088, stacking 3.6912, threshold 1.3180, top_k 0.6857 | 17780736 | – |
| 9 | – | – | 10.8693 | 2.5408 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
