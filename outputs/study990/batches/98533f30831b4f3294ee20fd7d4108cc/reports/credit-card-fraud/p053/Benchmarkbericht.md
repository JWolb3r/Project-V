# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62584 | 0.99384 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62584 | 0.99384 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50564 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53603 | 0.99150 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62496 | 0.99480 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.84730 | 0.99937 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62830 | 0.99419 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49961 | 0.99846 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57423 | 0.99219 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74481 | 0.99861 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.76025 | 0.99900 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.74641 | 0.99863 |
| 4 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49822 | 0.97760 |
| 5 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70687 | 0.99703 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70687 | 0.99703 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49965 | 0.99860 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57722 | 0.99289 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71949 | 0.99737 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.77598 | 0.99917 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.70687 | 0.99703 |
| 8 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72558 | 0.99758 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.20593 | +0.01954 |
| 2 | backward_elimination | 9 | paired | +0.08782 | +0.01510 |
| 2 | best_party | 9 | paired | +0.08536 | +0.01475 |
| 2 | cost_aware | 9 | paired | +0.08536 | +0.01475 |
| 2 | diversity_selection | 9 | paired | +0.08782 | +0.01510 |
| 2 | dynamic_selection | 9 | paired | -0.03484 | +0.01817 |
| 2 | equal_weights | 9 | paired | -0.00444 | +0.01241 |
| 2 | exhaustive_selection | 9 | paired | +0.08782 | +0.01510 |
| 2 | forward_selection | 9 | paired | +0.08782 | +0.01510 |
| 2 | learned_weights | 9 | paired | +0.08448 | +0.01571 |
| 2 | stacking | 9 | paired | +0.30682 | +0.02028 |
| 2 | threshold | 9 | paired | +0.08782 | +0.01510 |
| 2 | top_k | 9 | paired | +0.08782 | +0.01510 |
| 3 | backward_elimination | 5 | paired | +0.20593 | +0.01954 |
| 3 | best_party | 5 | paired | +0.20593 | +0.01954 |
| 3 | cost_aware | 5 | paired | +0.20593 | +0.01954 |
| 3 | diversity_selection | 5 | paired | +0.20593 | +0.01954 |
| 3 | dynamic_selection | 5 | paired | -0.04087 | +0.01936 |
| 3 | equal_weights | 5 | paired | +0.03375 | +0.01310 |
| 3 | exhaustive_selection | 5 | paired | +0.20593 | +0.01954 |
| 3 | forward_selection | 5 | paired | +0.20593 | +0.01954 |
| 3 | learned_weights | 5 | paired | +0.20434 | +0.01952 |
| 3 | stacking | 5 | paired | +0.21978 | +0.01991 |
| 3 | threshold | 5 | paired | +0.20593 | +0.01954 |
| 3 | top_k | 5 | paired | +0.20593 | +0.01954 |
| 4 | – | 9 | paired | -0.04225 | -0.00149 |
| 7 | – | 6 | paired | +0.16639 | +0.01794 |
| 8 | backward_elimination | 6 | paired | +0.18510 | +0.01849 |
| 8 | best_party | 6 | paired | +0.16639 | +0.01794 |
| 8 | cost_aware | 6 | paired | +0.18510 | +0.01849 |
| 8 | diversity_selection | 6 | paired | +0.18510 | +0.01849 |
| 8 | dynamic_selection | 6 | paired | -0.04083 | +0.01950 |
| 8 | equal_weights | 6 | paired | +0.03674 | +0.01380 |
| 8 | exhaustive_selection | 6 | paired | +0.18510 | +0.01849 |
| 8 | forward_selection | 6 | paired | +0.18510 | +0.01849 |
| 8 | learned_weights | 6 | paired | +0.17901 | +0.01828 |
| 8 | stacking | 6 | paired | +0.23551 | +0.02008 |
| 8 | threshold | 6 | paired | +0.16639 | +0.01794 |
| 8 | top_k | 6 | paired | +0.18510 | +0.01849 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11002 | +0.01200 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15256 | +0.01741 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15594 | +0.01784 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.25403 | +0.02009 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15338 | +0.01753 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03884 | +0.01901 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15880 | +0.01759 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.15962 | +0.01771 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02201 | +0.01310 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0353 | 0.2123 | – | 7774208 | – |
| 2 | – | – | 1.4243 | – | backward_elimination 0.1764, best_party 0.1022, cost_aware 0.0954, diversity_selection 0.1915, dynamic_selection 0.4291, equal_weights 0.4919, exhaustive_selection 0.1763, forward_selection 0.1596, learned_weights 0.5230, stacking 0.4390, threshold 0.1780, top_k 0.1741 | 11898880 | – |
| 3 | – | – | 1.1905 | – | backward_elimination 0.0813, best_party 0.1046, cost_aware 0.1021, diversity_selection 0.0826, dynamic_selection 0.5516, equal_weights 0.4957, exhaustive_selection 0.1229, forward_selection 0.0864, learned_weights 0.5167, stacking 0.4398, threshold 0.0984, top_k 0.0866 | 9445376 | – |
| 4 | – | – | 0.0420 | 0.2169 | – | 9011200 | – |
| 5 | – | – | 0.7408 | 0.3824 | – | – | – |
| 6 | – | – | 0.6407 | 0.2802 | – | – | – |
| 7 | – | – | 0.0574 | 0.2047 | – | 7409664 | – |
| 8 | – | – | 1.2794 | – | backward_elimination 0.1572, best_party 0.0959, cost_aware 0.1935, diversity_selection 0.1697, dynamic_selection 0.4438, equal_weights 0.4496, exhaustive_selection 0.1372, forward_selection 0.2069, learned_weights 0.4906, stacking 0.4058, threshold 0.0857, top_k 0.1546 | 9805824 | – |
| 9 | – | – | 0.7239 | 0.2769 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
