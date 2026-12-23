# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51445 | 0.70803 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15941 | 0.15944 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51276 | 0.70601 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 2 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.21972 | 0.22472 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.11032 | 0.11225 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16720 | 0.16739 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 3 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16955 | 0.16981 |
| 4 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 5 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.51475 | 0.71327 |
| 6 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.20666 | 0.20986 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.12052 | 0.12164 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14775 | 0.14778 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.14205 | 0.14217 |
| 7 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.15127 | 0.15128 |
| 8 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.11891 | 0.12012 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.37168 | +0.57009 |
| 2 | best_party | 9 | paired | +0.37168 | +0.57009 |
| 2 | cost_aware | 9 | paired | +0.37168 | +0.57009 |
| 2 | diversity_selection | 9 | paired | +0.37168 | +0.57009 |
| 2 | dynamic_selection | 9 | paired | +0.37138 | +0.56485 |
| 2 | equal_weights | 9 | paired | +0.01634 | +0.01626 |
| 2 | exhaustive_selection | 9 | paired | +0.37168 | +0.57009 |
| 2 | forward_selection | 9 | paired | +0.37168 | +0.57009 |
| 2 | learned_weights | 9 | paired | +0.36969 | +0.56283 |
| 2 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 2 | threshold | 9 | paired | +0.37168 | +0.57009 |
| 2 | top_k | 9 | paired | +0.37168 | +0.57009 |
| 3 | backward_elimination | 4 | paired | +0.03463 | +0.03450 |
| 3 | best_party | 4 | paired | +0.03463 | +0.03450 |
| 3 | cost_aware | 4 | paired | +0.03463 | +0.03450 |
| 3 | diversity_selection | 4 | paired | +0.03463 | +0.03450 |
| 3 | dynamic_selection | 4 | paired | +0.08479 | +0.08941 |
| 3 | equal_weights | 4 | paired | -0.02461 | -0.02306 |
| 3 | exhaustive_selection | 4 | paired | +0.03463 | +0.03450 |
| 3 | forward_selection | 4 | paired | +0.03463 | +0.03450 |
| 3 | learned_weights | 4 | paired | +0.03228 | +0.03208 |
| 3 | stacking | 4 | paired | +0.34405 | +0.78396 |
| 3 | threshold | 4 | paired | +0.03463 | +0.03450 |
| 3 | top_k | 4 | paired | +0.03463 | +0.03450 |
| 5 | – | 9 | paired | +0.37168 | +0.57009 |
| 6 | – | 1 | paired | +0.01398 | +0.01372 |
| 7 | backward_elimination | 1 | paired | +0.01398 | +0.01372 |
| 7 | best_party | 1 | paired | +0.01398 | +0.01372 |
| 7 | cost_aware | 1 | paired | +0.01398 | +0.01372 |
| 7 | diversity_selection | 1 | paired | +0.01398 | +0.01372 |
| 7 | dynamic_selection | 1 | paired | +0.06937 | +0.07231 |
| 7 | equal_weights | 1 | paired | -0.01677 | -0.01592 |
| 7 | exhaustive_selection | 1 | paired | +0.01398 | +0.01372 |
| 7 | forward_selection | 1 | paired | +0.01398 | +0.01372 |
| 7 | learned_weights | 1 | paired | +0.01045 | +0.01023 |
| 7 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 7 | threshold | 1 | paired | +0.00476 | +0.00462 |
| 7 | top_k | 1 | paired | +0.01398 | +0.01372 |
| 8 | – | 4 | paired | -0.01601 | -0.01519 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12322 | +0.18954 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13747 | +0.20171 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.13702 | +0.20307 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.14010 | +0.20610 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.17518 | +0.24219 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00834 | -0.00757 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.7300 | 3.5734 | – | – | – |
| 2 | – | – | 3.7078 | – | backward_elimination 0.8103, best_party 0.6599, cost_aware 0.8137, diversity_selection 0.5475, dynamic_selection 1.9756, equal_weights 2.3126, exhaustive_selection 0.6330, forward_selection 0.9479, learned_weights 2.6682, stacking 1.8998, threshold 0.6639, top_k 1.0718 | 32362496 | – |
| 3 | – | – | 4.6805 | – | backward_elimination 0.6251, best_party 0.6024, cost_aware 0.8318, diversity_selection 0.6846, dynamic_selection 2.0957, equal_weights 2.2435, exhaustive_selection 0.5624, forward_selection 0.6199, learned_weights 1.8734, stacking 1.6530, threshold 0.5406, top_k 0.7105 | 22528000 | – |
| 4 | – | – | 16.3781 | 3.0139 | – | – | – |
| 5 | – | – | 0.2190 | 1.1175 | – | 7462912 | – |
| 6 | – | – | 0.1569 | 0.8459 | – | 6266880 | – |
| 7 | – | – | 5.9632 | – | backward_elimination 0.8251, best_party 0.6044, cost_aware 0.6100, diversity_selection 0.7700, dynamic_selection 2.0475, equal_weights 2.0404, exhaustive_selection 0.8998, forward_selection 0.6157, learned_weights 1.7780, stacking 2.1416, threshold 1.3103, top_k 0.6312 | 34865152 | – |
| 8 | – | – | 0.2345 | 2.1688 | – | 7954432 | – |
| 9 | – | – | 8.8434 | 1.7642 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
