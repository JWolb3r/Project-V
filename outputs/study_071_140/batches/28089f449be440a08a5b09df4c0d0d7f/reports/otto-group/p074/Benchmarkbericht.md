# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.38742 | 0.61175 |
| 3 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 3 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49008 | 0.60981 |
| 3 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52867 | 0.67534 |
| 3 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 3 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57261 | 0.71921 |
| 3 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 3 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 3 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 3 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.52187 | 0.69845 |
| 3 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70493 | 0.77085 |
| 3 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.49008 | 0.60981 |
| 3 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53612 | 0.71113 |
| 4 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.35685 | 0.59009 |
| 5 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 5 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48507 | 0.61207 |
| 5 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 5 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 5 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.56539 | 0.72237 |
| 5 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53795 | 0.71501 |
| 5 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 5 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 5 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53539 | 0.70774 |
| 5 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70328 | 0.77012 |
| 5 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.48507 | 0.61207 |
| 5 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.54405 | 0.69821 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 7 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 7 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.43009 | 0.56997 |
| 7 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53112 | 0.67833 |
| 7 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 7 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.57437 | 0.72156 |
| 7 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 7 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 7 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 7 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.51628 | 0.70467 |
| 7 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.70742 | 0.77384 |
| 7 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53112 | 0.67833 |
| 7 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.53958 | 0.71420 |
| 8 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |
| 9 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.34660 | 0.58791 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.19236 | -0.11894 |
| 3 | backward_elimination | 8 | paired | -0.04366 | -0.01955 |
| 3 | best_party | 8 | paired | -0.08971 | -0.12088 |
| 3 | cost_aware | 8 | paired | -0.05111 | -0.05535 |
| 3 | diversity_selection | 8 | paired | -0.04366 | -0.01955 |
| 3 | dynamic_selection | 8 | paired | -0.00718 | -0.01147 |
| 3 | equal_weights | 8 | paired | -0.04366 | -0.01955 |
| 3 | exhaustive_selection | 8 | paired | -0.04366 | -0.01955 |
| 3 | forward_selection | 8 | paired | -0.04366 | -0.01955 |
| 3 | learned_weights | 8 | paired | -0.05791 | -0.03224 |
| 3 | stacking | 8 | paired | +0.12515 | +0.04016 |
| 3 | threshold | 8 | paired | -0.08971 | -0.12088 |
| 3 | top_k | 8 | paired | -0.04366 | -0.01955 |
| 4 | – | 6 | paired | -0.22590 | -0.14358 |
| 5 | backward_elimination | 6 | paired | -0.03870 | -0.03547 |
| 5 | best_party | 6 | paired | -0.09768 | -0.12161 |
| 5 | cost_aware | 6 | paired | -0.03870 | -0.03547 |
| 5 | diversity_selection | 6 | paired | -0.03870 | -0.03547 |
| 5 | dynamic_selection | 6 | paired | -0.01736 | -0.01131 |
| 5 | equal_weights | 6 | paired | -0.04480 | -0.01867 |
| 5 | exhaustive_selection | 6 | paired | -0.03870 | -0.03547 |
| 5 | forward_selection | 6 | paired | -0.03870 | -0.03547 |
| 5 | learned_weights | 6 | paired | -0.04736 | -0.02594 |
| 5 | stacking | 6 | paired | +0.12053 | +0.03644 |
| 5 | threshold | 6 | paired | -0.09768 | -0.12161 |
| 5 | top_k | 6 | paired | -0.03870 | -0.03547 |
| 7 | backward_elimination | 1 | paired | -0.03450 | -0.01624 |
| 7 | best_party | 1 | paired | -0.14399 | -0.16047 |
| 7 | cost_aware | 1 | paired | -0.04296 | -0.05212 |
| 7 | diversity_selection | 1 | paired | -0.03450 | -0.01624 |
| 7 | dynamic_selection | 1 | paired | +0.00029 | -0.00889 |
| 7 | equal_weights | 1 | paired | -0.03450 | -0.01624 |
| 7 | exhaustive_selection | 1 | paired | -0.03450 | -0.01624 |
| 7 | forward_selection | 1 | paired | -0.03450 | -0.01624 |
| 7 | learned_weights | 1 | paired | -0.05779 | -0.02578 |
| 7 | stacking | 1 | paired | +0.13334 | +0.04339 |
| 7 | threshold | 1 | paired | -0.04296 | -0.05212 |
| 7 | top_k | 1 | paired | -0.03450 | -0.01624 |
| 9 | – | 1 | paired | -0.22748 | -0.14253 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04426 | -0.04765 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04099 | -0.01815 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05436 | -0.02798 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.21525 | -0.13502 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11046 | -0.13432 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00808 | -0.01056 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07678 | -0.09820 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12634 | +0.04000 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.5933 | 0.0921 | – | – | – |
| 2 | – | – | 0.0493 | 0.0966 | – | – | – |
| 3 | – | – | 4.8709 | – | backward_elimination 0.2150, best_party 0.0706, cost_aware 0.1372, diversity_selection 0.2505, dynamic_selection 0.2298, equal_weights 0.2205, exhaustive_selection 0.2195, forward_selection 0.2318, learned_weights 0.2228, stacking 0.2619, threshold 0.0795, top_k 0.2869 | – | – |
| 4 | – | – | 0.0475 | 0.0923 | – | – | – |
| 5 | – | – | 4.9483 | – | backward_elimination 0.1884, best_party 0.0784, cost_aware 0.1474, diversity_selection 0.1487, dynamic_selection 0.2153, equal_weights 0.2260, exhaustive_selection 0.1361, forward_selection 0.1393, learned_weights 0.2247, stacking 0.2299, threshold 0.0714, top_k 0.1399 | – | – |
| 6 | – | – | 2.5547 | 0.1073 | – | – | – |
| 7 | – | – | 5.1660 | – | backward_elimination 0.2112, best_party 0.0729, cost_aware 0.1454, diversity_selection 0.2184, dynamic_selection 0.2373, equal_weights 0.2202, exhaustive_selection 0.2319, forward_selection 0.2309, learned_weights 0.2303, stacking 0.2592, threshold 0.1539, top_k 0.2274 | – | – |
| 8 | – | – | 2.5392 | 0.0926 | – | – | – |
| 9 | – | – | 0.0468 | 0.0954 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
