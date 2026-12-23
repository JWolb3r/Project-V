# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 2 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68848 | 0.77005 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61398 | 0.77218 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65954 | 0.78637 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69600 | 0.79205 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68449 | 0.78850 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 3 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.69535 | 0.78282 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.50973 | 0.75373 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70730 | 0.79134 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70216 | 0.79134 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 4 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71651 | 0.78992 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64763 | 0.76437 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64930 | 0.76721 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 5 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67032 | 0.76224 |
| 6 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |
| 9 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.02204 | +0.01703 |
| 2 | – | 8 | paired | -0.25411 | -0.02910 |
| 3 | backward_elimination | 8 | paired | +0.01776 | +0.01916 |
| 3 | best_party | 8 | paired | +0.01088 | +0.00639 |
| 3 | cost_aware | 8 | paired | +0.01776 | +0.01916 |
| 3 | diversity_selection | 8 | paired | +0.01776 | +0.01916 |
| 3 | dynamic_selection | 8 | paired | -0.06361 | +0.00852 |
| 3 | equal_weights | 8 | paired | -0.01806 | +0.02271 |
| 3 | exhaustive_selection | 8 | paired | +0.01776 | +0.01916 |
| 3 | forward_selection | 8 | paired | +0.01776 | +0.01916 |
| 3 | learned_weights | 8 | paired | +0.01841 | +0.02839 |
| 3 | stacking | 8 | paired | +0.00690 | +0.02484 |
| 3 | threshold | 8 | paired | +0.01776 | +0.01916 |
| 3 | top_k | 8 | paired | +0.01776 | +0.01916 |
| 4 | backward_elimination | 7 | paired | -0.02479 | -0.01987 |
| 4 | best_party | 7 | paired | -0.02479 | -0.01987 |
| 4 | cost_aware | 7 | paired | -0.02479 | -0.01987 |
| 4 | diversity_selection | 7 | paired | -0.02479 | -0.01987 |
| 4 | dynamic_selection | 7 | paired | -0.23157 | -0.05607 |
| 4 | equal_weights | 7 | paired | -0.31781 | -0.07523 |
| 4 | exhaustive_selection | 7 | paired | -0.02479 | -0.01987 |
| 4 | forward_selection | 7 | paired | -0.02479 | -0.01987 |
| 4 | learned_weights | 7 | paired | -0.03400 | -0.01845 |
| 4 | stacking | 7 | paired | -0.03914 | -0.01845 |
| 4 | threshold | 7 | paired | -0.02479 | -0.01987 |
| 4 | top_k | 7 | paired | -0.02479 | -0.01987 |
| 5 | backward_elimination | 6 | paired | -0.02204 | +0.01703 |
| 5 | best_party | 6 | paired | -0.02204 | +0.01703 |
| 5 | cost_aware | 6 | paired | -0.02204 | +0.01703 |
| 5 | diversity_selection | 6 | paired | -0.02204 | +0.01703 |
| 5 | dynamic_selection | 6 | paired | -0.26887 | -0.01065 |
| 5 | equal_weights | 6 | paired | -0.26887 | -0.01065 |
| 5 | exhaustive_selection | 6 | paired | -0.02204 | +0.01703 |
| 5 | forward_selection | 6 | paired | -0.02204 | +0.01703 |
| 5 | learned_weights | 6 | paired | -0.04473 | +0.01916 |
| 5 | stacking | 6 | paired | -0.04306 | +0.02200 |
| 5 | threshold | 6 | paired | -0.02204 | +0.01703 |
| 5 | top_k | 6 | paired | -0.02204 | +0.01703 |
| 9 | – | 7 | paired | -0.31781 | -0.07523 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01198 | +0.00118 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02011 | +0.00970 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19799 | -0.02910 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.20158 | -0.02106 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02510 | +0.00946 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18802 | -0.01940 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00969 | +0.00544 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0253 | 0.0263 | – | 65536 | – |
| 2 | – | – | 0.0221 | 0.0249 | – | 159744 | – |
| 3 | – | – | 9.2280 | – | backward_elimination 0.0786, best_party 0.0211, cost_aware 0.0463, diversity_selection 0.0519, dynamic_selection 0.0830, equal_weights 0.1307, exhaustive_selection 0.1259, forward_selection 0.1026, learned_weights 0.0836, stacking 0.1046, threshold 0.0737, top_k 0.0562 | 5455872 | – |
| 4 | – | – | 5.6957 | – | backward_elimination 0.0210, best_party 0.0205, cost_aware 0.0174, diversity_selection 0.0196, dynamic_selection 0.0618, equal_weights 0.0621, exhaustive_selection 0.0189, forward_selection 0.0289, learned_weights 0.1846, stacking 0.1828, threshold 0.0632, top_k 0.0739 | 5595136 | – |
| 5 | – | – | 6.7783 | – | backward_elimination 0.0824, best_party 0.0694, cost_aware 0.0679, diversity_selection 0.0653, dynamic_selection 0.1770, equal_weights 0.1906, exhaustive_selection 0.0763, forward_selection 0.0472, learned_weights 0.1685, stacking 0.1707, threshold 0.0561, top_k 0.0706 | 6639616 | – |
| 6 | – | – | 6.8854 | 0.0819 | – | – | – |
| 7 | – | – | 6.2245 | 0.0293 | – | – | – |
| 8 | – | – | 5.5668 | 0.0383 | – | – | – |
| 9 | – | – | 0.0342 | 0.0335 | – | 73728 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
