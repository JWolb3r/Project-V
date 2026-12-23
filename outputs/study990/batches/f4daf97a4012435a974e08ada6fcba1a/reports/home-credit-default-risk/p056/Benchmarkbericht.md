# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54694 | 0.87389 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.18252 | 0.18337 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53954 | 0.81258 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.53484 | 0.80385 |
| 3 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.54645 | 0.83175 |
| 4 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51160 | 0.89721 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.27738 | 0.29620 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11527 | 0.11674 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.21775 | 0.22236 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 5 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.22275 | 0.22812 |
| 6 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52357 | 0.79503 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52569 | 0.83398 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52081 | 0.80419 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52081 | 0.80419 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52011 | 0.76502 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51654 | 0.90417 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.15846 | 0.15848 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52569 | 0.83398 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52569 | 0.83398 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.51923 | 0.89277 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52569 | 0.83398 |
| 7 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.52569 | 0.83398 |
| 8 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |
| 9 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.11825 | 0.11952 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 8 | paired | +0.40338 | +0.68857 |
| 3 | best_party | 8 | paired | +0.40338 | +0.68857 |
| 3 | cost_aware | 8 | paired | +0.40338 | +0.68857 |
| 3 | diversity_selection | 8 | paired | +0.40338 | +0.68857 |
| 3 | dynamic_selection | 8 | paired | +0.40387 | +0.73071 |
| 3 | equal_weights | 8 | paired | +0.03945 | +0.04019 |
| 3 | exhaustive_selection | 8 | paired | +0.40338 | +0.68857 |
| 3 | forward_selection | 8 | paired | +0.40338 | +0.68857 |
| 3 | learned_weights | 8 | paired | +0.39647 | +0.66940 |
| 3 | stacking | 8 | paired | +0.33590 | +0.77609 |
| 3 | threshold | 8 | paired | +0.39177 | +0.66067 |
| 3 | top_k | 8 | paired | +0.40338 | +0.68857 |
| 4 | – | 2 | paired | +0.37667 | +0.76190 |
| 5 | backward_elimination | 1 | paired | +0.08546 | +0.09056 |
| 5 | best_party | 1 | paired | +0.08546 | +0.09056 |
| 5 | cost_aware | 1 | paired | +0.08546 | +0.09056 |
| 5 | diversity_selection | 1 | paired | +0.08546 | +0.09056 |
| 5 | dynamic_selection | 1 | paired | +0.14009 | +0.15864 |
| 5 | equal_weights | 1 | paired | -0.02202 | -0.02081 |
| 5 | exhaustive_selection | 1 | paired | +0.08546 | +0.09056 |
| 5 | forward_selection | 1 | paired | +0.08546 | +0.09056 |
| 5 | learned_weights | 1 | paired | +0.08046 | +0.08481 |
| 5 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 5 | threshold | 1 | paired | +0.08546 | +0.09056 |
| 5 | top_k | 1 | paired | +0.08546 | +0.09056 |
| 6 | – | 8 | paired | +0.38051 | +0.65185 |
| 7 | backward_elimination | 2 | paired | +0.39077 | +0.69867 |
| 7 | best_party | 2 | paired | +0.38589 | +0.66888 |
| 7 | cost_aware | 2 | paired | +0.38589 | +0.66888 |
| 7 | diversity_selection | 2 | paired | +0.38518 | +0.62971 |
| 7 | dynamic_selection | 2 | paired | +0.38162 | +0.76886 |
| 7 | equal_weights | 2 | paired | +0.02354 | +0.02317 |
| 7 | exhaustive_selection | 2 | paired | +0.39077 | +0.69867 |
| 7 | forward_selection | 2 | paired | +0.39077 | +0.69867 |
| 7 | learned_weights | 2 | paired | +0.38431 | +0.75746 |
| 7 | stacking | 2 | paired | +0.34405 | +0.78396 |
| 7 | threshold | 2 | paired | +0.39077 | +0.69867 |
| 7 | top_k | 2 | paired | +0.39077 | +0.69867 |
| 9 | – | 1 | paired | -0.01904 | -0.01803 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29158 | +0.48267 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29320 | +0.49260 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29320 | +0.49260 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29134 | +0.46961 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.30852 | +0.55274 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29320 | +0.49260 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01365 | +0.01418 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.28933 | +0.48330 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29320 | +0.49260 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.24605 | +0.46524 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.29158 | +0.48267 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.28708 | +0.50389 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.1824 | 2.9366 | – | – | – |
| 2 | – | – | 10.7758 | 2.5666 | – | – | – |
| 3 | – | – | 4.1571 | – | backward_elimination 0.3741, best_party 0.3629, cost_aware 0.3321, diversity_selection 0.3098, dynamic_selection 1.6240, equal_weights 1.4671, exhaustive_selection 0.2613, forward_selection 0.2976, learned_weights 1.4296, stacking 1.5352, threshold 0.6124, top_k 0.3472 | 33714176 | – |
| 4 | – | – | 0.1958 | 1.0239 | – | 6037504 | – |
| 5 | – | – | 2.7039 | – | backward_elimination 0.3345, best_party 0.2492, cost_aware 0.3646, diversity_selection 0.2713, dynamic_selection 1.5417, equal_weights 1.6673, exhaustive_selection 0.3079, forward_selection 0.2823, learned_weights 1.6493, stacking 1.4410, threshold 0.3217, top_k 0.2417 | 35344384 | – |
| 6 | – | – | 0.0899 | 0.6056 | – | 6422528 | – |
| 7 | – | – | 4.7039 | – | backward_elimination 0.5233, best_party 0.3096, cost_aware 0.3322, diversity_selection 0.9421, dynamic_selection 1.4736, equal_weights 1.4576, exhaustive_selection 0.6074, forward_selection 0.5847, learned_weights 1.2054, stacking 1.3090, threshold 0.5865, top_k 0.5858 | 26316800 | – |
| 8 | – | – | 10.8857 | 2.7758 | – | – | – |
| 9 | – | – | 0.2134 | 1.0036 | – | 5701632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
