# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16023 | 0.16028 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16219 | 0.16228 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16219 | 0.16228 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.15806 | 0.15809 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25984 | 0.27355 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.10833 | 0.11037 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16219 | 0.16228 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16219 | 0.16228 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.14695 | 0.14698 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.12424 | 0.12512 |
| 3 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.16219 | 0.16228 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23509 | 0.24277 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30270 | 0.33046 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.11677 | 0.11814 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.22917 | 0.23568 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 4 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24997 | 0.26062 |
| 5 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.11588 | 0.11726 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35829 | 0.41551 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.12592 | 0.12673 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32491 | 0.36330 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.33425 | 0.37741 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.15780 | 0.15783 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | +0.19933 | +0.24210 |
| 3 | backward_elimination | 1 | paired | +0.02294 | +0.02273 |
| 3 | best_party | 1 | paired | +0.02490 | +0.02473 |
| 3 | cost_aware | 1 | paired | +0.02490 | +0.02473 |
| 3 | diversity_selection | 1 | paired | +0.02077 | +0.02054 |
| 3 | dynamic_selection | 1 | paired | +0.12255 | +0.13599 |
| 3 | equal_weights | 1 | paired | -0.02896 | -0.02719 |
| 3 | exhaustive_selection | 1 | paired | +0.02490 | +0.02473 |
| 3 | forward_selection | 1 | paired | +0.02490 | +0.02473 |
| 3 | learned_weights | 1 | paired | +0.00966 | +0.00943 |
| 3 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 3 | threshold | 1 | paired | -0.01306 | -0.01244 |
| 3 | top_k | 1 | paired | +0.02490 | +0.02473 |
| 4 | backward_elimination | 9 | paired | +0.10690 | +0.11744 |
| 4 | best_party | 9 | paired | +0.09203 | +0.09959 |
| 4 | cost_aware | 9 | paired | +0.10690 | +0.11744 |
| 4 | diversity_selection | 9 | paired | +0.10690 | +0.11744 |
| 4 | dynamic_selection | 9 | paired | +0.15964 | +0.18728 |
| 4 | equal_weights | 9 | paired | -0.02630 | -0.02504 |
| 4 | exhaustive_selection | 9 | paired | +0.10690 | +0.11744 |
| 4 | forward_selection | 9 | paired | +0.10690 | +0.11744 |
| 4 | learned_weights | 9 | paired | +0.08610 | +0.09250 |
| 4 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 4 | threshold | 9 | paired | +0.10690 | +0.11744 |
| 4 | top_k | 9 | paired | +0.10690 | +0.11744 |
| 6 | – | 9 | paired | -0.02718 | -0.02592 |
| 7 | backward_elimination | 5 | paired | +0.19933 | +0.24210 |
| 7 | best_party | 5 | paired | +0.19933 | +0.24210 |
| 7 | cost_aware | 5 | paired | +0.19933 | +0.24210 |
| 7 | diversity_selection | 5 | paired | +0.19933 | +0.24210 |
| 7 | dynamic_selection | 5 | paired | +0.22337 | +0.28020 |
| 7 | equal_weights | 5 | paired | -0.00900 | -0.00858 |
| 7 | exhaustive_selection | 5 | paired | +0.19933 | +0.24210 |
| 7 | forward_selection | 5 | paired | +0.19933 | +0.24210 |
| 7 | learned_weights | 5 | paired | +0.18999 | +0.22799 |
| 7 | stacking | 5 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 5 | paired | +0.19933 | +0.24210 |
| 7 | top_k | 5 | paired | +0.19933 | +0.24210 |
| 8 | – | 1 | paired | +0.02051 | +0.02028 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06422 | +0.07882 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.10972 | +0.12742 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09525 | +0.10997 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.10542 | +0.12214 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.16852 | +0.20116 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11038 | +0.12809 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02142 | -0.02027 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11038 | +0.12809 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09772 | +0.11570 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11038 | +0.12809 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11038 | +0.12809 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.10900 | +0.12669 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.2698 | 2.1166 | – | – | – |
| 2 | – | – | 0.1977 | 1.9542 | – | 6328320 | – |
| 3 | – | – | 3.5986 | – | backward_elimination 1.3249, best_party 0.6732, cost_aware 0.6859, diversity_selection 1.3551, dynamic_selection 2.4891, equal_weights 2.3352, exhaustive_selection 0.6504, forward_selection 0.4922, learned_weights 2.7191, stacking 2.9353, threshold 1.9020, top_k 0.6408 | 34566144 | – |
| 4 | – | – | 4.2544 | – | backward_elimination 1.8736, best_party 0.6060, cost_aware 1.4787, diversity_selection 1.0533, dynamic_selection 5.4638, equal_weights 2.9790, exhaustive_selection 1.1643, forward_selection 1.5327, learned_weights 4.0636, stacking 3.5464, threshold 1.1400, top_k 1.2557 | 32468992 | – |
| 5 | – | – | 16.7683 | 4.1976 | – | – | – |
| 6 | – | – | 0.1804 | 1.4359 | – | 6328320 | – |
| 7 | – | – | 7.0740 | – | backward_elimination 0.7666, best_party 0.8688, cost_aware 0.8019, diversity_selection 0.5586, dynamic_selection 3.0160, equal_weights 3.5819, exhaustive_selection 0.7019, forward_selection 1.0787, learned_weights 3.6543, stacking 3.5410, threshold 0.7268, top_k 0.6255 | 25931776 | – |
| 8 | – | – | 0.2395 | 1.1894 | – | 6467584 | – |
| 9 | – | – | 10.6386 | 1.9326 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
