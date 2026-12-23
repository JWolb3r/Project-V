# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 2 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14420 | 0.14427 |
| 3 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.50016 | 0.67289 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.16604 | 0.16620 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49558 | 0.66215 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.49560 | 0.66218 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14420 | 0.14427 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14420 | 0.14427 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.19858 | 0.20101 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14322 | 0.14331 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14854 | 0.14856 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12612 | 0.12686 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.18510 | 0.18623 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.13776 | 0.13804 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.12265 | 0.12357 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |
| 9 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.14796 | 0.14799 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | +0.01304 | +0.01268 |
| 2 | – | 5 | paired | +0.00113 | +0.00109 |
| 6 | backward_elimination | 3 | paired | +0.35831 | +0.52462 |
| 6 | best_party | 3 | paired | +0.35831 | +0.52462 |
| 6 | cost_aware | 3 | paired | +0.35831 | +0.52462 |
| 6 | diversity_selection | 3 | paired | +0.35831 | +0.52462 |
| 6 | dynamic_selection | 3 | paired | +0.36287 | +0.53534 |
| 6 | equal_weights | 3 | paired | +0.02875 | +0.02865 |
| 6 | exhaustive_selection | 3 | paired | +0.35831 | +0.52462 |
| 6 | forward_selection | 3 | paired | +0.35831 | +0.52462 |
| 6 | learned_weights | 3 | paired | +0.35829 | +0.52459 |
| 6 | stacking | 3 | paired | +0.34168 | +0.78172 |
| 6 | threshold | 3 | paired | +0.35831 | +0.52462 |
| 6 | top_k | 3 | paired | +0.35831 | +0.52462 |
| 7 | backward_elimination | 5 | paired | +0.00547 | +0.00538 |
| 7 | best_party | 5 | paired | +0.00113 | +0.00109 |
| 7 | cost_aware | 5 | paired | +0.00113 | +0.00109 |
| 7 | diversity_selection | 5 | paired | +0.00547 | +0.00538 |
| 7 | dynamic_selection | 5 | paired | +0.05551 | +0.05783 |
| 7 | equal_weights | 5 | paired | +0.00547 | +0.00538 |
| 7 | exhaustive_selection | 5 | paired | +0.00547 | +0.00538 |
| 7 | forward_selection | 5 | paired | +0.00547 | +0.00538 |
| 7 | learned_weights | 5 | paired | +0.00016 | +0.00013 |
| 7 | stacking | 5 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 5 | paired | +0.00547 | +0.00538 |
| 7 | top_k | 5 | paired | +0.00547 | +0.00538 |
| 8 | – | 3 | paired | -0.01117 | -0.01070 |
| 9 | backward_elimination | 4 | paired | +0.01304 | +0.01268 |
| 9 | best_party | 4 | paired | +0.01304 | +0.01268 |
| 9 | cost_aware | 4 | paired | +0.01304 | +0.01268 |
| 9 | diversity_selection | 4 | paired | +0.01304 | +0.01268 |
| 9 | dynamic_selection | 4 | paired | +0.05017 | +0.05092 |
| 9 | equal_weights | 4 | paired | +0.00284 | +0.00273 |
| 9 | exhaustive_selection | 4 | paired | +0.01304 | +0.01268 |
| 9 | forward_selection | 4 | paired | +0.01304 | +0.01268 |
| 9 | learned_weights | 4 | paired | -0.01227 | -0.01174 |
| 9 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 9 | threshold | 4 | paired | +0.01304 | +0.01268 |
| 9 | top_k | 4 | paired | +0.01304 | +0.01268 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.11539 | +0.17099 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01235 | +0.01225 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12416 | +0.17947 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.15619 | +0.21470 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00100 | +0.00102 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12561 | +0.18090 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.12416 | +0.17947 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1435 | 1.1237 | – | 8278016 | – |
| 2 | – | – | 0.1513 | 1.5405 | – | 8114176 | – |
| 3 | – | – | 7.3002 | 1.7296 | – | – | – |
| 4 | – | – | 8.0227 | 2.1206 | – | – | – |
| 5 | – | – | 7.3231 | 2.0377 | – | – | – |
| 6 | – | – | 0.2096 | – | backward_elimination 0.8853, best_party 0.8793, cost_aware 0.8731, diversity_selection 0.8515, dynamic_selection 1.8902, equal_weights 1.8819, exhaustive_selection 0.7962, forward_selection 1.1325, learned_weights 1.8912, stacking 1.7987, threshold 0.8580, top_k 0.8744 | 11583488 | – |
| 7 | – | – | 2.9199 | – | backward_elimination 1.9280, best_party 0.8380, cost_aware 0.8329, diversity_selection 1.6988, dynamic_selection 1.8595, equal_weights 2.0548, exhaustive_selection 1.7199, forward_selection 1.6500, learned_weights 1.5646, stacking 1.8901, threshold 1.9055, top_k 2.2301 | 36687872 | – |
| 8 | – | – | 0.1531 | 1.5048 | – | 9179136 | – |
| 9 | – | – | 2.8889 | – | backward_elimination 1.1513, best_party 0.9184, cost_aware 1.0454, diversity_selection 0.9783, dynamic_selection 1.9187, equal_weights 1.7751, exhaustive_selection 0.8513, forward_selection 1.1064, learned_weights 1.4196, stacking 1.9134, threshold 1.2223, top_k 0.7786 | 25931776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
