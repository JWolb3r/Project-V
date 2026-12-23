# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / best_party (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47893 | 0.91914 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47963 | 0.91877 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48254 | 0.91857 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48556 | 0.91774 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 4 | home-credit-default-risk | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91696 |
| 5 | home-credit-default-risk | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 7 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.48943 | 0.91885 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.51416 | 0.91389 |
| 9 | home-credit-default-risk | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47992 | 0.91838 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.02870 | +0.00332 |
| 2 | best_party | 6 | paired | -0.02775 | +0.00242 |
| 2 | cost_aware | 6 | paired | -0.02775 | +0.00242 |
| 2 | diversity_selection | 6 | paired | -0.02775 | +0.00242 |
| 2 | dynamic_selection | 6 | paired | -0.02870 | +0.00332 |
| 2 | equal_weights | 6 | paired | -0.02870 | +0.00332 |
| 2 | exhaustive_selection | 6 | paired | -0.02775 | +0.00242 |
| 2 | forward_selection | 6 | paired | -0.02775 | +0.00242 |
| 2 | learned_weights | 6 | paired | -0.02874 | +0.00319 |
| 2 | stacking | 6 | paired | -0.02804 | +0.00281 |
| 2 | threshold | 6 | paired | -0.02870 | +0.00332 |
| 2 | top_k | 6 | paired | -0.02775 | +0.00242 |
| 3 | backward_elimination | 7 | paired | -0.01663 | -0.00124 |
| 3 | best_party | 7 | paired | -0.01663 | -0.00124 |
| 3 | cost_aware | 7 | paired | -0.01663 | -0.00124 |
| 3 | diversity_selection | 7 | paired | -0.01663 | -0.00124 |
| 3 | dynamic_selection | 7 | paired | -0.02708 | +0.00107 |
| 3 | equal_weights | 7 | paired | -0.02708 | +0.00107 |
| 3 | exhaustive_selection | 7 | paired | -0.01663 | -0.00124 |
| 3 | forward_selection | 7 | paired | -0.01663 | -0.00124 |
| 3 | learned_weights | 7 | paired | -0.02352 | +0.00037 |
| 3 | stacking | 7 | paired | -0.02050 | -0.00046 |
| 3 | threshold | 7 | paired | -0.02708 | +0.00107 |
| 3 | top_k | 7 | paired | -0.01663 | -0.00124 |
| 4 | – | 7 | paired | -0.01663 | -0.00124 |
| 5 | – | 1 | paired | -0.02908 | +0.00184 |
| 8 | backward_elimination | 1 | paired | +0.00611 | -0.00354 |
| 8 | best_party | 1 | paired | +0.00611 | -0.00354 |
| 8 | cost_aware | 1 | paired | +0.00611 | -0.00354 |
| 8 | diversity_selection | 1 | paired | +0.00611 | -0.00354 |
| 8 | dynamic_selection | 1 | paired | -0.02908 | +0.00184 |
| 8 | equal_weights | 1 | paired | -0.02908 | +0.00184 |
| 8 | exhaustive_selection | 1 | paired | +0.00611 | -0.00354 |
| 8 | forward_selection | 1 | paired | +0.00611 | -0.00354 |
| 8 | learned_weights | 1 | paired | -0.02908 | +0.00184 |
| 8 | stacking | 1 | paired | -0.01863 | +0.00141 |
| 8 | threshold | 1 | paired | -0.02908 | +0.00184 |
| 8 | top_k | 1 | paired | +0.00611 | -0.00354 |
| 9 | – | 6 | paired | -0.02775 | +0.00242 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02711 | +0.00180 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02239 | +0.00126 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01307 | -0.00049 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02449 | +0.00101 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01276 | -0.00079 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 514.5846 | 1.1449 | – | – | – |
| 2 | – | – | 280.4307 | – | backward_elimination 0.5723, best_party 0.4862, cost_aware 0.4304, diversity_selection 0.4977, dynamic_selection 1.5427, equal_weights 1.9584, exhaustive_selection 0.5347, forward_selection 0.4981, learned_weights 1.3529, stacking 1.6105, threshold 1.5800, top_k 0.5627 | 34885632 | – |
| 3 | – | – | 327.8224 | – | backward_elimination 0.4570, best_party 0.4596, cost_aware 0.4151, diversity_selection 0.4182, dynamic_selection 1.3233, equal_weights 1.2959, exhaustive_selection 0.5374, forward_selection 0.4357, learned_weights 1.7614, stacking 1.8073, threshold 1.3628, top_k 0.5633 | 35868672 | – |
| 4 | – | – | 0.1772 | 1.4907 | – | 8089600 | – |
| 5 | – | – | 0.1057 | 0.8443 | – | 8916992 | – |
| 6 | – | – | 478.3298 | 0.9008 | – | – | – |
| 7 | – | – | 576.8475 | 1.9263 | – | – | – |
| 8 | – | – | 624.3209 | – | backward_elimination 0.5946, best_party 0.5243, cost_aware 0.5362, diversity_selection 0.6199, dynamic_selection 1.2427, equal_weights 1.8057, exhaustive_selection 0.5725, forward_selection 0.5775, learned_weights 1.3578, stacking 1.5095, threshold 1.6017, top_k 0.4742 | 22274048 | – |
| 9 | – | – | 0.2703 | 0.7298 | – | 7856128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
