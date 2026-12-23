# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29774 | 0.35447 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68322 | 0.68395 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24801 | 0.32282 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62666 | 0.62669 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68554 | 0.68634 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62737 | 0.62740 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68081 | 0.68145 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25043 | 0.32430 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62575 | 0.62579 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68324 | 0.68395 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62586 | 0.62591 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68682 | 0.68766 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24886 | 0.32334 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.68687 | 0.68771 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55635 | 0.55898 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.39556 | 0.42343 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29792 | 0.35460 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.32398 | -0.26733 |
| 3 | backward_elimination | 1 | paired | +0.00531 | +0.00526 |
| 3 | best_party | 1 | paired | +0.00531 | +0.00526 |
| 3 | cost_aware | 1 | paired | +0.00531 | +0.00526 |
| 3 | diversity_selection | 1 | paired | +0.00531 | +0.00526 |
| 3 | dynamic_selection | 1 | paired | +0.06115 | +0.06181 |
| 3 | equal_weights | 1 | paired | -0.37405 | -0.29932 |
| 3 | exhaustive_selection | 1 | paired | +0.00531 | +0.00526 |
| 3 | forward_selection | 1 | paired | +0.00531 | +0.00526 |
| 3 | learned_weights | 1 | paired | +0.00459 | +0.00455 |
| 3 | stacking | 1 | paired | +0.06348 | +0.06420 |
| 3 | threshold | 1 | paired | +0.00531 | +0.00526 |
| 3 | top_k | 1 | paired | +0.00531 | +0.00526 |
| 4 | backward_elimination | 8 | paired | +0.00415 | +0.00411 |
| 4 | best_party | 8 | paired | +0.00415 | +0.00411 |
| 4 | cost_aware | 8 | paired | +0.00415 | +0.00411 |
| 4 | diversity_selection | 8 | paired | +0.00415 | +0.00411 |
| 4 | dynamic_selection | 8 | paired | +0.05909 | +0.05965 |
| 4 | equal_weights | 8 | paired | -0.37129 | -0.29750 |
| 4 | exhaustive_selection | 8 | paired | +0.00415 | +0.00411 |
| 4 | forward_selection | 8 | paired | +0.00415 | +0.00411 |
| 4 | learned_weights | 8 | paired | +0.00403 | +0.00399 |
| 4 | stacking | 8 | paired | +0.06152 | +0.06215 |
| 4 | threshold | 8 | paired | +0.00415 | +0.00411 |
| 4 | top_k | 8 | paired | +0.00415 | +0.00411 |
| 5 | backward_elimination | 9 | paired | -0.06538 | -0.06284 |
| 5 | best_party | 9 | paired | -0.06538 | -0.06284 |
| 5 | cost_aware | 9 | paired | -0.06538 | -0.06284 |
| 5 | diversity_selection | 9 | paired | -0.06538 | -0.06284 |
| 5 | dynamic_selection | 9 | paired | +0.06509 | +0.06584 |
| 5 | equal_weights | 9 | paired | -0.37287 | -0.29848 |
| 5 | exhaustive_selection | 9 | paired | -0.06538 | -0.06284 |
| 5 | forward_selection | 9 | paired | -0.06538 | -0.06284 |
| 5 | learned_weights | 9 | paired | -0.06538 | -0.06284 |
| 5 | stacking | 9 | paired | +0.06513 | +0.06589 |
| 5 | threshold | 9 | paired | -0.06538 | -0.06284 |
| 5 | top_k | 9 | paired | -0.06538 | -0.06284 |
| 6 | – | 9 | paired | -0.22617 | -0.19838 |
| 7 | – | 1 | paired | -0.32414 | -0.26754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01892 | -0.01810 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.29143 | -0.24442 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06338 | +0.06408 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.37274 | -0.29843 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01864 | -0.01782 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06178 | +0.06243 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8715 | 2.9338 | – | – | – |
| 2 | – | – | 0.0384 | 1.7264 | – | 3964928 | – |
| 3 | – | – | 1.0788 | – | backward_elimination 1.5468, best_party 1.7032, cost_aware 1.9043, diversity_selection 2.0113, dynamic_selection 5.0677, equal_weights 5.4710, exhaustive_selection 1.8565, forward_selection 1.8774, learned_weights 4.5587, stacking 4.5647, threshold 1.6970, top_k 1.4970 | 24322048 | – |
| 4 | – | – | 1.0000 | – | backward_elimination 1.9388, best_party 1.6194, cost_aware 1.7968, diversity_selection 1.7446, dynamic_selection 4.7664, equal_weights 4.9091, exhaustive_selection 1.6943, forward_selection 1.7201, learned_weights 4.7849, stacking 4.5361, threshold 1.7361, top_k 2.1005 | 24596480 | – |
| 5 | – | – | 1.0271 | – | backward_elimination 1.7216, best_party 1.6445, cost_aware 1.6793, diversity_selection 2.0804, dynamic_selection 4.7890, equal_weights 4.9852, exhaustive_selection 1.7701, forward_selection 1.5133, learned_weights 5.6042, stacking 4.8033, threshold 1.6550, top_k 2.2384 | 25792512 | – |
| 6 | – | – | 0.0368 | 1.7901 | – | 3719168 | – |
| 7 | – | – | 0.0336 | 1.7578 | – | 4268032 | – |
| 8 | – | – | 1.0192 | 3.0528 | – | – | – |
| 9 | – | – | 1.0731 | 3.3604 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
