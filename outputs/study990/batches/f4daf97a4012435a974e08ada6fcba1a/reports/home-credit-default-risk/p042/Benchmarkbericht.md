# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16415 | 0.16427 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20021 | 0.20274 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11022 | 0.11209 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12923 | 0.12985 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 2 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16464 | 0.16480 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16798 | 0.16820 |
| 5 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.14356 | 0.14365 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24038 | 0.24883 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.10971 | 0.11172 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20654 | 0.20942 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20859 | 0.21171 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20713 | 0.21048 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.24526 | 0.25511 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.12751 | 0.12821 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.16488 | 0.16502 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.20976 | 0.21344 |
| 8 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.11610 | 0.11746 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.02735 | +0.02725 |
| 2 | best_party | 1 | paired | +0.02735 | +0.02725 |
| 2 | cost_aware | 1 | paired | +0.02735 | +0.02725 |
| 2 | diversity_selection | 1 | paired | +0.02686 | +0.02671 |
| 2 | dynamic_selection | 1 | paired | +0.06291 | +0.06518 |
| 2 | equal_weights | 1 | paired | -0.02707 | -0.02546 |
| 2 | exhaustive_selection | 1 | paired | +0.02735 | +0.02725 |
| 2 | forward_selection | 1 | paired | +0.02735 | +0.02725 |
| 2 | learned_weights | 1 | paired | -0.00806 | -0.00771 |
| 2 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 2 | threshold | 1 | paired | +0.02735 | +0.02725 |
| 2 | top_k | 1 | paired | +0.02735 | +0.02725 |
| 4 | – | 9 | paired | +0.02491 | +0.02502 |
| 5 | – | 3 | paired | +0.00863 | +0.00834 |
| 6 | backward_elimination | 3 | paired | +0.07367 | +0.07640 |
| 6 | best_party | 3 | paired | +0.07367 | +0.07640 |
| 6 | cost_aware | 3 | paired | +0.07367 | +0.07640 |
| 6 | diversity_selection | 3 | paired | +0.07367 | +0.07640 |
| 6 | dynamic_selection | 3 | paired | +0.10546 | +0.11352 |
| 6 | equal_weights | 3 | paired | -0.02521 | -0.02359 |
| 6 | exhaustive_selection | 3 | paired | +0.07367 | +0.07640 |
| 6 | forward_selection | 3 | paired | +0.07367 | +0.07640 |
| 6 | learned_weights | 3 | paired | +0.07162 | +0.07411 |
| 6 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 6 | threshold | 3 | paired | +0.07367 | +0.07640 |
| 6 | top_k | 3 | paired | +0.07367 | +0.07640 |
| 7 | backward_elimination | 9 | paired | +0.06669 | +0.07026 |
| 7 | best_party | 9 | paired | +0.06669 | +0.07026 |
| 7 | cost_aware | 9 | paired | +0.06669 | +0.07026 |
| 7 | diversity_selection | 9 | paired | +0.06406 | +0.06730 |
| 7 | dynamic_selection | 9 | paired | +0.10219 | +0.11193 |
| 7 | equal_weights | 9 | paired | -0.01555 | -0.01497 |
| 7 | exhaustive_selection | 9 | paired | +0.06669 | +0.07026 |
| 7 | forward_selection | 9 | paired | +0.06669 | +0.07026 |
| 7 | learned_weights | 9 | paired | +0.02181 | +0.02184 |
| 7 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 9 | paired | +0.06669 | +0.07026 |
| 7 | top_k | 9 | paired | +0.06669 | +0.07026 |
| 8 | – | 1 | paired | -0.02119 | -0.02010 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.09019 | +0.09688 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05486 | +0.05680 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02261 | -0.02134 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00412 | +0.00442 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05590 | +0.05797 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02845 | +0.02941 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.6729 | 3.2791 | – | – | – |
| 2 | – | – | 3.5729 | – | backward_elimination 1.0219, best_party 0.9803, cost_aware 1.0828, diversity_selection 1.0755, dynamic_selection 1.9669, equal_weights 1.9017, exhaustive_selection 0.8025, forward_selection 0.7296, learned_weights 2.3674, stacking 2.0095, threshold 0.5156, top_k 0.6056 | 37089280 | – |
| 3 | – | – | 13.2123 | 3.2535 | – | – | – |
| 4 | – | – | 0.1692 | 1.2508 | – | 6144000 | – |
| 5 | – | – | 0.1698 | 1.6370 | – | 6967296 | – |
| 6 | – | – | 4.4985 | – | backward_elimination 0.5996, best_party 0.7114, cost_aware 0.5046, diversity_selection 0.4618, dynamic_selection 1.8179, equal_weights 1.8028, exhaustive_selection 0.5134, forward_selection 0.4262, learned_weights 2.3044, stacking 2.0173, threshold 0.4504, top_k 0.4980 | 26214400 | – |
| 7 | – | – | 3.8631 | – | backward_elimination 0.8151, best_party 0.7504, cost_aware 0.8249, diversity_selection 2.1813, dynamic_selection 2.4133, equal_weights 2.6068, exhaustive_selection 1.1556, forward_selection 1.1956, learned_weights 2.2693, stacking 2.8648, threshold 0.7275, top_k 0.9647 | 33234944 | – |
| 8 | – | – | 0.1912 | 1.2400 | – | 6959104 | – |
| 9 | – | – | 11.2050 | 2.9255 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
