# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44117 | 0.55916 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13418 | 0.13456 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43735 | 0.55095 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24578 | 0.25578 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10749 | 0.10967 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16097 | 0.16102 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.15641 | 0.15642 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.16641 | 0.16656 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44175 | 0.55944 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13256 | 0.13303 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44277 | 0.55905 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44927 | 0.57176 |
| 6 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.13245 | 0.13290 |
| 7 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44566 | 0.56721 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.10290 | 0.10543 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.30260 | +0.42403 |
| 2 | best_party | 9 | paired | +0.30260 | +0.42403 |
| 2 | cost_aware | 9 | paired | +0.30260 | +0.42403 |
| 2 | diversity_selection | 9 | paired | +0.30260 | +0.42403 |
| 2 | dynamic_selection | 9 | paired | +0.29811 | +0.41598 |
| 2 | equal_weights | 9 | paired | -0.00889 | -0.00862 |
| 2 | exhaustive_selection | 9 | paired | +0.30260 | +0.42403 |
| 2 | forward_selection | 9 | paired | +0.30260 | +0.42403 |
| 2 | learned_weights | 9 | paired | +0.29429 | +0.40777 |
| 2 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 9 | paired | +0.30260 | +0.42403 |
| 2 | top_k | 9 | paired | +0.30260 | +0.42403 |
| 3 | backward_elimination | 4 | paired | +0.03148 | +0.03125 |
| 3 | best_party | 4 | paired | +0.03148 | +0.03125 |
| 3 | cost_aware | 4 | paired | +0.03148 | +0.03125 |
| 3 | diversity_selection | 4 | paired | +0.03148 | +0.03125 |
| 3 | dynamic_selection | 4 | paired | +0.11086 | +0.12047 |
| 3 | equal_weights | 4 | paired | -0.02744 | -0.02564 |
| 3 | exhaustive_selection | 4 | paired | +0.03148 | +0.03125 |
| 3 | forward_selection | 4 | paired | +0.03148 | +0.03125 |
| 3 | learned_weights | 4 | paired | +0.02605 | +0.02571 |
| 3 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 3 | threshold | 4 | paired | +0.02148 | +0.02110 |
| 3 | top_k | 4 | paired | +0.03148 | +0.03125 |
| 5 | backward_elimination | 1 | paired | +0.31198 | +0.43421 |
| 5 | best_party | 1 | paired | +0.31198 | +0.43421 |
| 5 | cost_aware | 1 | paired | +0.31198 | +0.43421 |
| 5 | diversity_selection | 1 | paired | +0.31198 | +0.43421 |
| 5 | dynamic_selection | 1 | paired | +0.30445 | +0.42188 |
| 5 | equal_weights | 1 | paired | -0.00473 | -0.00452 |
| 5 | exhaustive_selection | 1 | paired | +0.31198 | +0.43421 |
| 5 | forward_selection | 1 | paired | +0.31198 | +0.43421 |
| 5 | learned_weights | 1 | paired | +0.30547 | +0.42149 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.31198 | +0.43421 |
| 5 | top_k | 1 | paired | +0.31198 | +0.43421 |
| 6 | – | 4 | paired | -0.00248 | -0.00241 |
| 7 | – | 9 | paired | +0.30260 | +0.42403 |
| 8 | – | 1 | paired | -0.03439 | -0.03213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.20860 | +0.28499 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.23781 | +0.31944 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01369 | -0.01293 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21202 | +0.29311 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08857 | +0.12983 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.21535 | +0.29650 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.0072 | 2.0130 | – | – | – |
| 2 | – | – | 3.1489 | – | backward_elimination 0.9718, best_party 1.1656, cost_aware 1.6371, diversity_selection 2.0309, dynamic_selection 2.8057, equal_weights 3.4903, exhaustive_selection 0.9605, forward_selection 1.1136, learned_weights 4.8311, stacking 3.2501, threshold 0.5982, top_k 0.5988 | 34652160 | – |
| 3 | – | – | 3.2427 | – | backward_elimination 0.8663, best_party 1.3361, cost_aware 0.6370, diversity_selection 0.6096, dynamic_selection 3.2070, equal_weights 3.1325, exhaustive_selection 0.5325, forward_selection 0.7295, learned_weights 3.0683, stacking 2.2800, threshold 0.9253, top_k 0.4501 | 23363584 | – |
| 4 | – | – | 7.3324 | 1.5922 | – | – | – |
| 5 | – | – | 3.9138 | – | backward_elimination 0.5782, best_party 0.5159, cost_aware 0.5404, diversity_selection 0.5998, dynamic_selection 2.3870, equal_weights 2.5912, exhaustive_selection 0.4640, forward_selection 0.5449, learned_weights 2.7239, stacking 2.3798, threshold 0.5162, top_k 0.4618 | 35778560 | – |
| 6 | – | – | 0.1289 | 1.3133 | – | 5922816 | – |
| 7 | – | – | 0.1139 | 1.0033 | – | 6025216 | – |
| 8 | – | – | 0.1355 | 1.3476 | – | 6717440 | – |
| 9 | – | – | 8.3805 | 1.8699 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
