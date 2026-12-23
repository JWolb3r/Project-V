# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.21169 | 0.21553 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11080 | 0.11271 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17527 | 0.17578 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36150 | 0.41878 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.13885 | 0.13907 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35773 | 0.41248 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36503 | 0.42427 |
| 5 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.13633 | 0.13659 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26725 | 0.28322 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11652 | 0.11791 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23980 | 0.24854 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24220 | 0.25147 |
| 8 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 9 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17664 | 0.17721 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | +0.22196 | +0.28109 |
| 3 | backward_elimination | 5 | paired | +0.04171 | +0.04190 |
| 3 | best_party | 5 | paired | +0.04171 | +0.04190 |
| 3 | cost_aware | 5 | paired | +0.04171 | +0.04190 |
| 3 | diversity_selection | 5 | paired | +0.04171 | +0.04190 |
| 3 | dynamic_selection | 5 | paired | +0.07677 | +0.08022 |
| 3 | equal_weights | 5 | paired | -0.02412 | -0.02260 |
| 3 | exhaustive_selection | 5 | paired | +0.04171 | +0.04190 |
| 3 | forward_selection | 5 | paired | +0.04171 | +0.04190 |
| 3 | learned_weights | 5 | paired | +0.04035 | +0.04047 |
| 3 | stacking | 5 | paired | +0.34405 | +0.78396 |
| 3 | threshold | 5 | paired | +0.04171 | +0.04190 |
| 3 | top_k | 5 | paired | +0.04171 | +0.04190 |
| 4 | backward_elimination | 8 | paired | +0.22196 | +0.28109 |
| 4 | best_party | 8 | paired | +0.22196 | +0.28109 |
| 4 | cost_aware | 8 | paired | +0.22196 | +0.28109 |
| 4 | diversity_selection | 8 | paired | +0.22196 | +0.28109 |
| 4 | dynamic_selection | 8 | paired | +0.21844 | +0.27560 |
| 4 | equal_weights | 8 | paired | -0.00422 | -0.00411 |
| 4 | exhaustive_selection | 8 | paired | +0.22196 | +0.28109 |
| 4 | forward_selection | 8 | paired | +0.22196 | +0.28109 |
| 4 | learned_weights | 8 | paired | +0.21467 | +0.26930 |
| 4 | stacking | 8 | paired | +0.33590 | +0.77609 |
| 4 | threshold | 8 | paired | +0.22196 | +0.28109 |
| 4 | top_k | 8 | paired | +0.22196 | +0.28109 |
| 6 | – | 1 | paired | -0.00096 | -0.00096 |
| 7 | backward_elimination | 1 | paired | +0.10491 | +0.11391 |
| 7 | best_party | 1 | paired | +0.10491 | +0.11391 |
| 7 | cost_aware | 1 | paired | +0.10491 | +0.11391 |
| 7 | diversity_selection | 1 | paired | +0.10491 | +0.11391 |
| 7 | dynamic_selection | 1 | paired | +0.12996 | +0.14567 |
| 7 | equal_weights | 1 | paired | -0.02077 | -0.01964 |
| 7 | exhaustive_selection | 1 | paired | +0.10491 | +0.11391 |
| 7 | forward_selection | 1 | paired | +0.10491 | +0.11391 |
| 7 | learned_weights | 1 | paired | +0.10251 | +0.11099 |
| 7 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 7 | threshold | 1 | paired | +0.10491 | +0.11391 |
| 7 | top_k | 1 | paired | +0.10491 | +0.11391 |
| 9 | – | 5 | paired | +0.04171 | +0.04190 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.11917 | +0.14025 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08757 | +0.10734 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.14172 | +0.16716 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01637 | -0.01545 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12286 | +0.14564 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.8287 | 4.5206 | – | – | – |
| 2 | – | – | 0.2163 | 1.4120 | – | 6033408 | – |
| 3 | – | – | 4.9116 | – | backward_elimination 1.0527, best_party 1.1346, cost_aware 1.3801, diversity_selection 0.9221, dynamic_selection 3.8622, equal_weights 2.8293, exhaustive_selection 1.1152, forward_selection 1.1525, learned_weights 3.4340, stacking 3.5025, threshold 1.7389, top_k 1.1270 | 29233152 | – |
| 4 | – | – | 3.6890 | – | backward_elimination 0.9663, best_party 1.0000, cost_aware 1.0017, diversity_selection 1.1090, dynamic_selection 3.1811, equal_weights 3.0572, exhaustive_selection 1.0929, forward_selection 1.2800, learned_weights 3.7286, stacking 4.0267, threshold 1.2415, top_k 1.3021 | 29364224 | – |
| 5 | – | – | 17.0988 | 3.6152 | – | – | – |
| 6 | – | – | 0.1813 | 2.6011 | – | 5898240 | – |
| 7 | – | – | 5.0682 | – | backward_elimination 1.3352, best_party 1.2148, cost_aware 1.0481, diversity_selection 1.5707, dynamic_selection 3.3631, equal_weights 3.6233, exhaustive_selection 1.0243, forward_selection 1.3575, learned_weights 3.2044, stacking 3.5516, threshold 1.0018, top_k 1.2366 | 38084608 | – |
| 8 | – | – | 9.0521 | 1.9621 | – | – | – |
| 9 | – | – | 0.2764 | 2.3551 | – | 8708096 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
