# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 2 | otto-group | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 2 | otto-group | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48507 | 0.61207 |
| 2 | otto-group | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 2 | otto-group | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 2 | otto-group | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.56539 | 0.72237 |
| 2 | otto-group | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53795 | 0.71501 |
| 2 | otto-group | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 2 | otto-group | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 2 | otto-group | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53539 | 0.70774 |
| 2 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70328 | 0.77012 |
| 2 | otto-group | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.48507 | 0.61207 |
| 2 | otto-group | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.54405 | 0.69821 |
| 3 | otto-group | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 3 | otto-group | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43009 | 0.56997 |
| 3 | otto-group | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53112 | 0.67833 |
| 3 | otto-group | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 3 | otto-group | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57437 | 0.72156 |
| 3 | otto-group | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 3 | otto-group | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 3 | otto-group | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 3 | otto-group | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51628 | 0.70467 |
| 3 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70742 | 0.77384 |
| 3 | otto-group | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53112 | 0.67833 |
| 3 | otto-group | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53958 | 0.71420 |
| 4 | otto-group | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38742 | 0.61175 |
| 5 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 6 | otto-group | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34660 | 0.58791 |
| 7 | otto-group | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 7 | otto-group | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49008 | 0.60981 |
| 7 | otto-group | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52867 | 0.67534 |
| 7 | otto-group | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 7 | otto-group | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.57261 | 0.71921 |
| 7 | otto-group | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 7 | otto-group | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 7 | otto-group | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 7 | otto-group | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.52187 | 0.69845 |
| 7 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70493 | 0.77085 |
| 7 | otto-group | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.49008 | 0.60981 |
| 7 | otto-group | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.53612 | 0.71113 |
| 8 | otto-group | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35685 | 0.59009 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.03870 | -0.03547 |
| 2 | best_party | 5 | paired | -0.09768 | -0.12161 |
| 2 | cost_aware | 5 | paired | -0.03870 | -0.03547 |
| 2 | diversity_selection | 5 | paired | -0.03870 | -0.03547 |
| 2 | dynamic_selection | 5 | paired | -0.01736 | -0.01131 |
| 2 | equal_weights | 5 | paired | -0.04480 | -0.01867 |
| 2 | exhaustive_selection | 5 | paired | -0.03870 | -0.03547 |
| 2 | forward_selection | 5 | paired | -0.03870 | -0.03547 |
| 2 | learned_weights | 5 | paired | -0.04736 | -0.02594 |
| 2 | stacking | 5 | paired | +0.12053 | +0.03644 |
| 2 | threshold | 5 | paired | -0.09768 | -0.12161 |
| 2 | top_k | 5 | paired | -0.03870 | -0.03547 |
| 3 | backward_elimination | 1 | paired | -0.03450 | -0.01624 |
| 3 | best_party | 1 | paired | -0.14399 | -0.16047 |
| 3 | cost_aware | 1 | paired | -0.04296 | -0.05212 |
| 3 | diversity_selection | 1 | paired | -0.03450 | -0.01624 |
| 3 | dynamic_selection | 1 | paired | +0.00029 | -0.00889 |
| 3 | equal_weights | 1 | paired | -0.03450 | -0.01624 |
| 3 | exhaustive_selection | 1 | paired | -0.03450 | -0.01624 |
| 3 | forward_selection | 1 | paired | -0.03450 | -0.01624 |
| 3 | learned_weights | 1 | paired | -0.05779 | -0.02578 |
| 3 | stacking | 1 | paired | +0.13334 | +0.04339 |
| 3 | threshold | 1 | paired | -0.04296 | -0.05212 |
| 3 | top_k | 1 | paired | -0.03450 | -0.01624 |
| 4 | – | 9 | paired | -0.19236 | -0.11894 |
| 6 | – | 1 | paired | -0.22748 | -0.14253 |
| 7 | backward_elimination | 9 | paired | -0.04366 | -0.01955 |
| 7 | best_party | 9 | paired | -0.08971 | -0.12088 |
| 7 | cost_aware | 9 | paired | -0.05111 | -0.05535 |
| 7 | diversity_selection | 9 | paired | -0.04366 | -0.01955 |
| 7 | dynamic_selection | 9 | paired | -0.00718 | -0.01147 |
| 7 | equal_weights | 9 | paired | -0.04366 | -0.01955 |
| 7 | exhaustive_selection | 9 | paired | -0.04366 | -0.01955 |
| 7 | forward_selection | 9 | paired | -0.04366 | -0.01955 |
| 7 | learned_weights | 9 | paired | -0.05791 | -0.03224 |
| 7 | stacking | 9 | paired | +0.12515 | +0.04016 |
| 7 | threshold | 9 | paired | -0.08971 | -0.12088 |
| 7 | top_k | 9 | paired | -0.04366 | -0.01955 |
| 8 | – | 5 | paired | -0.22590 | -0.14358 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04099 | -0.01815 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00808 | -0.01056 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.12634 | +0.04000 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05436 | -0.02798 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11046 | -0.13432 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07678 | -0.09820 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21525 | -0.13502 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03895 | -0.02376 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04426 | -0.04765 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.4805 | 0.1034 | – | – | – |
| 2 | – | – | 4.9772 | – | backward_elimination 0.1496, best_party 0.0766, cost_aware 0.1537, diversity_selection 0.1453, dynamic_selection 0.2317, equal_weights 0.2140, exhaustive_selection 0.1662, forward_selection 0.1601, learned_weights 0.2293, stacking 0.2263, threshold 0.0734, top_k 0.1390 | – | – |
| 3 | – | – | 4.9263 | – | backward_elimination 0.2136, best_party 0.0705, cost_aware 0.1479, diversity_selection 0.2389, dynamic_selection 0.2193, equal_weights 0.2245, exhaustive_selection 0.2357, forward_selection 0.2268, learned_weights 0.2638, stacking 0.2633, threshold 0.1750, top_k 0.2767 | – | – |
| 4 | – | – | 0.0437 | 0.0852 | – | – | – |
| 5 | – | – | 2.5231 | 0.1022 | – | – | – |
| 6 | – | – | 0.0470 | 0.0960 | – | – | – |
| 7 | – | – | 4.8540 | – | backward_elimination 0.2249, best_party 0.0710, cost_aware 0.1503, diversity_selection 0.2169, dynamic_selection 0.2142, equal_weights 0.2086, exhaustive_selection 0.2200, forward_selection 0.2102, learned_weights 0.2131, stacking 0.2345, threshold 0.0754, top_k 0.2275 | – | – |
| 8 | – | – | 0.0450 | 0.0887 | – | – | – |
| 9 | – | – | 2.6988 | 0.1041 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
