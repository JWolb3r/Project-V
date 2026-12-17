# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.16804 | 0.16830 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.16804 | 0.16830 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.22135 | 0.22675 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11341 | 0.11500 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.16667 | 0.16689 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.17786 | 0.17853 |
| 3 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.15399 | 0.15399 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.13764 | 0.13790 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32688 | 0.36496 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.12250 | 0.12351 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31584 | 0.34836 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31913 | 0.35327 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14972 | 0.14973 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14610 | 0.14616 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14610 | 0.14616 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14972 | 0.14973 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.20347 | 0.20627 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11001 | 0.11196 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14972 | 0.14973 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14972 | 0.14973 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14396 | 0.14406 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11001 | 0.11196 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.14972 | 0.14973 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.11690 | 0.11822 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.03480 | +0.03535 |
| 2 | best_party | 9 | paired | +0.02497 | +0.02512 |
| 2 | cost_aware | 9 | paired | +0.02497 | +0.02512 |
| 2 | diversity_selection | 9 | paired | +0.03480 | +0.03535 |
| 2 | dynamic_selection | 9 | paired | +0.07829 | +0.08357 |
| 2 | equal_weights | 9 | paired | -0.02966 | -0.02818 |
| 2 | exhaustive_selection | 9 | paired | +0.03480 | +0.03535 |
| 2 | forward_selection | 9 | paired | +0.03480 | +0.03535 |
| 2 | learned_weights | 9 | paired | +0.02361 | +0.02371 |
| 2 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 9 | paired | +0.03480 | +0.03535 |
| 2 | top_k | 9 | paired | +0.03480 | +0.03535 |
| 3 | – | 9 | paired | +0.01093 | +0.01081 |
| 5 | – | 4 | paired | +0.00272 | +0.00259 |
| 6 | backward_elimination | 1 | paired | +0.18184 | +0.21571 |
| 6 | best_party | 1 | paired | +0.18184 | +0.21571 |
| 6 | cost_aware | 1 | paired | +0.18184 | +0.21571 |
| 6 | diversity_selection | 1 | paired | +0.18184 | +0.21571 |
| 6 | dynamic_selection | 1 | paired | +0.18959 | +0.22740 |
| 6 | equal_weights | 1 | paired | -0.01479 | -0.01405 |
| 6 | exhaustive_selection | 1 | paired | +0.18184 | +0.21571 |
| 6 | forward_selection | 1 | paired | +0.18184 | +0.21571 |
| 6 | learned_weights | 1 | paired | +0.17854 | +0.21080 |
| 6 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 6 | threshold | 1 | paired | +0.18184 | +0.21571 |
| 6 | top_k | 1 | paired | +0.18184 | +0.21571 |
| 7 | backward_elimination | 4 | paired | +0.01480 | +0.01442 |
| 7 | best_party | 4 | paired | +0.01117 | +0.01084 |
| 7 | cost_aware | 4 | paired | +0.01117 | +0.01084 |
| 7 | diversity_selection | 4 | paired | +0.01480 | +0.01442 |
| 7 | dynamic_selection | 4 | paired | +0.06854 | +0.07096 |
| 7 | equal_weights | 4 | paired | -0.02492 | -0.02335 |
| 7 | exhaustive_selection | 4 | paired | +0.01480 | +0.01442 |
| 7 | forward_selection | 4 | paired | +0.01480 | +0.01442 |
| 7 | learned_weights | 4 | paired | +0.00904 | +0.00875 |
| 7 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 4 | paired | -0.02492 | -0.02335 |
| 7 | top_k | 4 | paired | +0.01480 | +0.01442 |
| 8 | – | 1 | paired | -0.02039 | -0.01933 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02312 | -0.02186 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07714 | +0.08849 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07714 | +0.08849 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06391 | +0.07590 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07266 | +0.08389 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00225 | -0.00198 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07714 | +0.08849 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.11214 | +0.12731 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07040 | +0.08109 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07266 | +0.08389 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07714 | +0.08849 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.07714 | +0.08849 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.1163 | 2.6492 | – | – | – |
| 2 | – | – | 3.9203 | – | backward_elimination 3.9396, best_party 1.8314, cost_aware 1.7755, diversity_selection 3.4459, dynamic_selection 5.1025, equal_weights 5.5056, exhaustive_selection 3.1730, forward_selection 3.3866, learned_weights 5.9019, stacking 5.0794, threshold 3.3717, top_k 3.9681 | 33349632 | – |
| 3 | – | – | 0.1705 | 1.7976 | – | 6746112 | – |
| 4 | – | – | 8.8708 | 2.0368 | – | – | – |
| 5 | – | – | 0.1457 | 1.0064 | – | 6860800 | – |
| 6 | – | – | 25.9247 | – | backward_elimination 1.8394, best_party 1.6158, cost_aware 1.9453, diversity_selection 1.7501, dynamic_selection 4.9343, equal_weights 5.7716, exhaustive_selection 1.6190, forward_selection 1.8120, learned_weights 5.2241, stacking 5.9122, threshold 2.1016, top_k 1.7551 | 35229696 | – |
| 7 | – | – | 2.9925 | – | backward_elimination 3.2976, best_party 1.4350, cost_aware 1.8496, diversity_selection 3.1814, dynamic_selection 5.1646, equal_weights 4.7342, exhaustive_selection 1.6518, forward_selection 1.6748, learned_weights 2.9769, stacking 2.9716, threshold 3.5617, top_k 1.5585 | 23855104 | – |
| 8 | – | – | 0.2105 | 1.9964 | – | 6934528 | – |
| 9 | – | – | 14.1301 | 3.4228 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
