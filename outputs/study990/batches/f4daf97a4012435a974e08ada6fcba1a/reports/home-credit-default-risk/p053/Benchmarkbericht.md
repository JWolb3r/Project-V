# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08989 | 0.09383 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52527 | 0.75668 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52527 | 0.75668 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53093 | 0.88018 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27685 | 0.29438 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52198 | 0.80001 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52503 | 0.78829 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.11273 | 0.11440 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30940 | 0.34055 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30428 | 0.33398 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30428 | 0.33398 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30940 | 0.34055 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.39617 | 0.48066 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.09174 | 0.09561 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30940 | 0.34055 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30940 | 0.34055 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25803 | 0.27130 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30428 | 0.33398 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30428 | 0.33398 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52879 | 0.75154 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.10983 | 0.11185 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51462 | 0.71265 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51709 | 0.72216 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.12755 | 0.12821 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.05318 | -0.04935 |
| 3 | backward_elimination | 9 | paired | +0.38197 | +0.64511 |
| 3 | best_party | 9 | paired | +0.38220 | +0.61350 |
| 3 | cost_aware | 9 | paired | +0.38220 | +0.61350 |
| 3 | diversity_selection | 9 | paired | +0.38197 | +0.64511 |
| 3 | dynamic_selection | 9 | paired | +0.38786 | +0.73700 |
| 3 | equal_weights | 9 | paired | +0.13378 | +0.15120 |
| 3 | exhaustive_selection | 9 | paired | +0.38197 | +0.64511 |
| 3 | forward_selection | 9 | paired | +0.38197 | +0.64511 |
| 3 | learned_weights | 9 | paired | +0.37891 | +0.65683 |
| 3 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 3 | threshold | 9 | paired | +0.38197 | +0.64511 |
| 3 | top_k | 9 | paired | +0.38197 | +0.64511 |
| 5 | – | 4 | paired | -0.02220 | -0.02091 |
| 6 | backward_elimination | 4 | paired | +0.17447 | +0.20524 |
| 6 | best_party | 4 | paired | +0.16935 | +0.19867 |
| 6 | cost_aware | 4 | paired | +0.16935 | +0.19867 |
| 6 | diversity_selection | 4 | paired | +0.17447 | +0.20524 |
| 6 | dynamic_selection | 4 | paired | +0.26125 | +0.34535 |
| 6 | equal_weights | 4 | paired | -0.04319 | -0.03971 |
| 6 | exhaustive_selection | 4 | paired | +0.17447 | +0.20524 |
| 6 | forward_selection | 4 | paired | +0.17447 | +0.20524 |
| 6 | learned_weights | 4 | paired | +0.12311 | +0.13599 |
| 6 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 6 | threshold | 4 | paired | +0.16935 | +0.19867 |
| 6 | top_k | 4 | paired | +0.16935 | +0.19867 |
| 7 | backward_elimination | 1 | paired | +0.37979 | +0.58461 |
| 7 | best_party | 1 | paired | +0.37979 | +0.58461 |
| 7 | cost_aware | 1 | paired | +0.37979 | +0.58461 |
| 7 | diversity_selection | 1 | paired | +0.37979 | +0.58461 |
| 7 | dynamic_selection | 1 | paired | +0.39150 | +0.61399 |
| 7 | equal_weights | 1 | paired | -0.02746 | -0.02571 |
| 7 | exhaustive_selection | 1 | paired | +0.37979 | +0.58461 |
| 7 | forward_selection | 1 | paired | +0.37979 | +0.58461 |
| 7 | learned_weights | 1 | paired | +0.37733 | +0.57509 |
| 7 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 7 | threshold | 1 | paired | +0.37979 | +0.58461 |
| 7 | top_k | 1 | paired | +0.37979 | +0.58461 |
| 8 | – | 1 | paired | -0.00974 | -0.00935 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31045 | +0.46559 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31208 | +0.47832 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31208 | +0.47832 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31037 | +0.47613 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02105 | +0.02859 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31208 | +0.47832 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.29312 | +0.45597 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02837 | -0.02654 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31045 | +0.46559 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.34687 | +0.56545 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31208 | +0.47832 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.31037 | +0.47613 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.8161 | 3.2326 | – | – | – |
| 2 | – | – | 0.3601 | 3.3873 | – | 5701632 | – |
| 3 | – | – | 4.6323 | – | backward_elimination 0.9774, best_party 0.4311, cost_aware 0.4773, diversity_selection 0.8429, dynamic_selection 3.3900, equal_weights 2.7351, exhaustive_selection 0.8938, forward_selection 1.0135, learned_weights 3.1727, stacking 3.3791, threshold 1.0114, top_k 1.3227 | 35561472 | – |
| 4 | – | – | 15.7102 | 3.8117 | – | – | – |
| 5 | – | – | 0.1213 | 0.8863 | – | 8183808 | – |
| 6 | – | – | 9.8448 | – | backward_elimination 1.1634, best_party 0.5660, cost_aware 0.7212, diversity_selection 1.4446, dynamic_selection 5.4397, equal_weights 2.4847, exhaustive_selection 0.7776, forward_selection 1.3439, learned_weights 2.7381, stacking 5.3633, threshold 0.4195, top_k 0.4470 | 25255936 | – |
| 7 | – | – | 4.9878 | – | backward_elimination 0.4848, best_party 0.4739, cost_aware 0.5831, diversity_selection 0.5793, dynamic_selection 2.6711, equal_weights 2.5484, exhaustive_selection 0.4330, forward_selection 0.6124, learned_weights 2.4040, stacking 2.4461, threshold 0.4007, top_k 0.4434 | 34340864 | – |
| 8 | – | – | 0.1379 | 1.0677 | – | 10743808 | – |
| 9 | – | – | 11.2902 | 3.2747 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
