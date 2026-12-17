# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.11372 | 0.11531 |
| 2 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20625 | 0.20937 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.14249 | 0.14263 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19081 | 0.19230 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 4 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19109 | 0.19261 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.11397 | 0.11554 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24510 | 0.25472 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.15051 | 0.15051 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23324 | 0.24044 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23393 | 0.24124 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18356 | 0.18459 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.14118 | 0.14133 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16882 | 0.16910 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 8 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.16888 | 0.16916 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.02935 | -0.02787 |
| 4 | backward_elimination | 3 | paired | +0.05617 | +0.05730 |
| 4 | best_party | 3 | paired | +0.05617 | +0.05730 |
| 4 | cost_aware | 3 | paired | +0.05617 | +0.05730 |
| 4 | diversity_selection | 3 | paired | +0.05617 | +0.05730 |
| 4 | dynamic_selection | 3 | paired | +0.07133 | +0.07406 |
| 4 | equal_weights | 3 | paired | +0.00756 | +0.00732 |
| 4 | exhaustive_selection | 3 | paired | +0.05617 | +0.05730 |
| 4 | forward_selection | 3 | paired | +0.05617 | +0.05730 |
| 4 | learned_weights | 3 | paired | +0.05588 | +0.05699 |
| 4 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 4 | threshold | 3 | paired | +0.05617 | +0.05730 |
| 4 | top_k | 3 | paired | +0.05617 | +0.05730 |
| 5 | – | 3 | paired | -0.02096 | -0.01977 |
| 6 | – | 2 | paired | +0.03159 | +0.03161 |
| 7 | backward_elimination | 9 | paired | +0.09086 | +0.09806 |
| 7 | best_party | 9 | paired | +0.09086 | +0.09806 |
| 7 | cost_aware | 9 | paired | +0.09086 | +0.09806 |
| 7 | diversity_selection | 9 | paired | +0.09086 | +0.09806 |
| 7 | dynamic_selection | 9 | paired | +0.10203 | +0.11154 |
| 7 | equal_weights | 9 | paired | +0.00744 | +0.00733 |
| 7 | exhaustive_selection | 9 | paired | +0.09086 | +0.09806 |
| 7 | forward_selection | 9 | paired | +0.09086 | +0.09806 |
| 7 | learned_weights | 9 | paired | +0.09018 | +0.09726 |
| 7 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 9 | paired | +0.09086 | +0.09806 |
| 7 | top_k | 9 | paired | +0.09086 | +0.09806 |
| 8 | backward_elimination | 2 | paired | +0.03159 | +0.03161 |
| 8 | best_party | 2 | paired | +0.03159 | +0.03161 |
| 8 | cost_aware | 2 | paired | +0.03159 | +0.03161 |
| 8 | diversity_selection | 2 | paired | +0.03159 | +0.03161 |
| 8 | dynamic_selection | 2 | paired | +0.04627 | +0.04704 |
| 8 | equal_weights | 2 | paired | +0.00388 | +0.00377 |
| 8 | exhaustive_selection | 2 | paired | +0.03159 | +0.03161 |
| 8 | forward_selection | 2 | paired | +0.03159 | +0.03161 |
| 8 | learned_weights | 2 | paired | +0.03153 | +0.03154 |
| 8 | stacking | 2 | paired | +0.34168 | +0.78172 |
| 8 | threshold | 2 | paired | +0.03159 | +0.03161 |
| 8 | top_k | 2 | paired | +0.03159 | +0.03161 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05920 | +0.06193 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07321 | +0.07755 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00630 | +0.00614 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05954 | +0.06232 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00624 | -0.00534 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1301 | 1.0492 | – | 7503872 | – |
| 2 | – | – | 12.9082 | 2.9624 | – | – | – |
| 3 | – | – | 11.0880 | 2.5909 | – | – | – |
| 4 | – | – | 3.0426 | – | backward_elimination 1.6587, best_party 1.7253, cost_aware 2.4958, diversity_selection 1.8298, dynamic_selection 3.1146, equal_weights 3.0750, exhaustive_selection 1.7156, forward_selection 1.6829, learned_weights 4.7870, stacking 3.5506, threshold 2.0827, top_k 2.4220 | 24473600 | – |
| 5 | – | – | 0.4969 | 1.8415 | – | 7401472 | – |
| 6 | – | – | 1.7077 | 2.0836 | – | 10199040 | – |
| 7 | – | – | 2.4630 | – | backward_elimination 1.7871, best_party 1.7763, cost_aware 2.4769, diversity_selection 2.1332, dynamic_selection 4.4401, equal_weights 4.7645, exhaustive_selection 1.7334, forward_selection 2.0388, learned_weights 4.1878, stacking 5.1657, threshold 2.3264, top_k 2.0960 | 33447936 | – |
| 8 | – | – | 3.0008 | – | backward_elimination 2.2019, best_party 2.2828, cost_aware 2.2505, diversity_selection 1.9326, dynamic_selection 5.1290, equal_weights 3.3904, exhaustive_selection 1.2402, forward_selection 2.8520, learned_weights 4.5530, stacking 3.8184, threshold 2.0464, top_k 2.4825 | 15740928 | – |
| 9 | – | – | 10.3798 | 2.4721 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
