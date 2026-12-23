# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64693 | 0.72534 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69269 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61277 | 0.77076 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62570 | 0.77005 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68332 | 0.78566 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71781 | 0.79418 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65327 | 0.77857 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67487 | 0.76650 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68919 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68919 | 0.78566 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.42633 | 0.73527 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45335 | 0.74095 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.68542 | 0.78708 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69040 | 0.78921 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.69385 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46433 | 0.74450 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51493 | 0.75586 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64431 | 0.78495 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.67951 | 0.78992 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62244 | 0.77786 |
| 8 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66429 | 0.77360 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.09438 | -0.08446 |
| 2 | – | 9 | paired | -0.25411 | -0.02910 |
| 3 | backward_elimination | 7 | paired | -0.06643 | -0.04329 |
| 3 | best_party | 7 | paired | -0.06643 | -0.04329 |
| 3 | cost_aware | 7 | paired | -0.06643 | -0.04329 |
| 3 | diversity_selection | 7 | paired | -0.04861 | -0.02413 |
| 3 | dynamic_selection | 7 | paired | -0.12853 | -0.03903 |
| 3 | equal_weights | 7 | paired | -0.11560 | -0.03974 |
| 3 | exhaustive_selection | 7 | paired | -0.06643 | -0.04329 |
| 3 | forward_selection | 7 | paired | -0.06643 | -0.04329 |
| 3 | learned_weights | 7 | paired | -0.05798 | -0.02413 |
| 3 | stacking | 7 | paired | -0.02349 | -0.01561 |
| 3 | threshold | 7 | paired | -0.08803 | -0.03123 |
| 3 | top_k | 7 | paired | -0.06643 | -0.04329 |
| 5 | – | 4 | paired | -0.26887 | -0.01065 |
| 6 | backward_elimination | 9 | paired | +0.01626 | +0.02839 |
| 6 | best_party | 9 | paired | +0.01160 | +0.02200 |
| 6 | cost_aware | 9 | paired | +0.01160 | +0.02200 |
| 6 | diversity_selection | 9 | paired | +0.01626 | +0.02839 |
| 6 | dynamic_selection | 9 | paired | -0.25127 | -0.02839 |
| 6 | equal_weights | 9 | paired | -0.22424 | -0.02271 |
| 6 | exhaustive_selection | 9 | paired | +0.01626 | +0.02839 |
| 6 | forward_selection | 9 | paired | +0.01626 | +0.02839 |
| 6 | learned_weights | 9 | paired | +0.00782 | +0.02342 |
| 6 | stacking | 9 | paired | +0.01281 | +0.02555 |
| 6 | threshold | 9 | paired | +0.01626 | +0.02839 |
| 6 | top_k | 9 | paired | +0.01626 | +0.02839 |
| 8 | backward_elimination | 4 | paired | -0.02807 | +0.02839 |
| 8 | best_party | 4 | paired | -0.02807 | +0.02839 |
| 8 | cost_aware | 4 | paired | -0.02807 | +0.02839 |
| 8 | diversity_selection | 4 | paired | -0.02807 | +0.02839 |
| 8 | dynamic_selection | 4 | paired | -0.22803 | -0.00071 |
| 8 | equal_weights | 4 | paired | -0.17743 | +0.01065 |
| 8 | exhaustive_selection | 4 | paired | -0.02807 | +0.02839 |
| 8 | forward_selection | 4 | paired | -0.02807 | +0.02839 |
| 8 | learned_weights | 4 | paired | -0.04805 | +0.03974 |
| 8 | stacking | 4 | paired | -0.01284 | +0.04471 |
| 8 | threshold | 4 | paired | -0.06992 | +0.03265 |
| 8 | top_k | 4 | paired | -0.02807 | +0.02839 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03274 | +0.01301 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20579 | -0.04140 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02608 | +0.00449 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02608 | +0.00449 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17242 | -0.01727 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02763 | +0.00237 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02763 | +0.00237 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20261 | -0.02271 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02608 | +0.00449 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04723 | +0.00994 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00784 | +0.01822 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02608 | +0.00449 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02014 | +0.01088 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0294 | 0.0448 | – | 45056 | – |
| 2 | – | – | 0.0331 | 0.0331 | – | 65536 | – |
| 3 | – | – | 17.8373 | – | backward_elimination 0.0143, best_party 0.0134, cost_aware 0.0277, diversity_selection 0.0450, dynamic_selection 0.0635, equal_weights 0.0646, exhaustive_selection 0.0133, forward_selection 0.0118, learned_weights 0.0672, stacking 0.0580, threshold 0.0443, top_k 0.0113 | 5234688 | – |
| 4 | – | – | 6.4152 | 0.0621 | – | – | – |
| 5 | – | – | 0.0243 | 0.0398 | – | 143360 | – |
| 6 | – | – | 12.0536 | – | backward_elimination 0.0250, best_party 0.0094, cost_aware 0.0112, diversity_selection 0.0371, dynamic_selection 0.0915, equal_weights 0.0767, exhaustive_selection 0.0259, forward_selection 0.0264, learned_weights 0.0634, stacking 0.0602, threshold 0.0226, top_k 0.0247 | 5410816 | – |
| 7 | – | – | 5.8654 | 0.0332 | – | – | – |
| 8 | – | – | 14.1764 | – | backward_elimination 0.0176, best_party 0.0140, cost_aware 0.0153, diversity_selection 0.0146, dynamic_selection 0.1789, equal_weights 0.1747, exhaustive_selection 0.0141, forward_selection 0.0139, learned_weights 0.0568, stacking 0.0562, threshold 0.0334, top_k 0.0129 | 6250496 | – |
| 9 | – | – | 7.8370 | 0.1270 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
