# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35140 | 0.72867 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34948 | 0.72191 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35833 | 0.73254 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36374 | 0.74061 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44337 | 0.75890 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42110 | 0.75128 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36736 | 0.73858 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36781 | 0.73885 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43422 | 0.75982 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 8 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40230 | 0.74761 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35935 | 0.72872 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36667 | 0.73786 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43551 | 0.75448 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40407 | 0.74570 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.03445 | -0.01536 |
| 2 | – | 6 | paired | -0.03090 | -0.02305 |
| 4 | – | 5 | paired | +0.04528 | +0.00605 |
| 7 | backward_elimination | 5 | paired | +0.04528 | +0.00605 |
| 7 | best_party | 5 | paired | +0.04528 | +0.00605 |
| 7 | cost_aware | 5 | paired | +0.04528 | +0.00605 |
| 7 | diversity_selection | 5 | paired | +0.04528 | +0.00605 |
| 7 | dynamic_selection | 5 | paired | -0.01749 | -0.01269 |
| 7 | equal_weights | 5 | paired | -0.01208 | -0.00462 |
| 7 | exhaustive_selection | 5 | paired | +0.04528 | +0.00605 |
| 7 | forward_selection | 5 | paired | +0.04528 | +0.00605 |
| 7 | learned_weights | 5 | paired | +0.04528 | +0.00605 |
| 7 | stacking | 5 | paired | +0.06755 | +0.01366 |
| 7 | threshold | 5 | paired | +0.04528 | +0.00605 |
| 7 | top_k | 5 | paired | +0.04528 | +0.00605 |
| 8 | backward_elimination | 3 | paired | +0.01646 | +0.00358 |
| 8 | best_party | 3 | paired | +0.01646 | +0.00358 |
| 8 | cost_aware | 3 | paired | +0.01646 | +0.00358 |
| 8 | diversity_selection | 3 | paired | +0.01646 | +0.00358 |
| 8 | dynamic_selection | 3 | paired | -0.01848 | -0.00545 |
| 8 | equal_weights | 3 | paired | -0.01804 | -0.00518 |
| 8 | exhaustive_selection | 3 | paired | +0.01646 | +0.00358 |
| 8 | forward_selection | 3 | paired | +0.01646 | +0.00358 |
| 8 | learned_weights | 3 | paired | +0.01646 | +0.00358 |
| 8 | stacking | 3 | paired | +0.04838 | +0.01579 |
| 8 | threshold | 3 | paired | +0.01646 | +0.00358 |
| 8 | top_k | 3 | paired | +0.01646 | +0.00358 |
| 9 | backward_elimination | 6 | paired | +0.02369 | +0.00074 |
| 9 | best_party | 6 | paired | +0.02369 | +0.00074 |
| 9 | cost_aware | 6 | paired | +0.02369 | +0.00074 |
| 9 | diversity_selection | 6 | paired | +0.02369 | +0.00074 |
| 9 | dynamic_selection | 6 | paired | -0.02104 | -0.01624 |
| 9 | equal_weights | 6 | paired | -0.01371 | -0.00710 |
| 9 | exhaustive_selection | 6 | paired | +0.02369 | +0.00074 |
| 9 | forward_selection | 6 | paired | +0.02369 | +0.00074 |
| 9 | learned_weights | 6 | paired | +0.02369 | +0.00074 |
| 9 | stacking | 6 | paired | +0.05513 | +0.00952 |
| 9 | threshold | 6 | paired | +0.02369 | +0.00074 |
| 9 | top_k | 6 | paired | +0.02369 | +0.00074 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05702 | +0.01299 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01900 | -0.01146 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00669 | -0.01079 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01461 | -0.00563 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02848 | +0.00345 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1618 | 4.1796 | – | 3936256 | – |
| 2 | – | – | 0.2179 | 4.2618 | – | 4247552 | – |
| 3 | – | – | 10.8218 | 4.8654 | – | – | – |
| 4 | – | – | 0.3267 | 3.8961 | – | 2715648 | – |
| 5 | – | – | 11.5121 | 4.8413 | – | – | – |
| 6 | – | – | 11.8231 | 6.0175 | – | – | – |
| 7 | – | – | 16.7539 | – | backward_elimination 3.6650, best_party 3.2717, cost_aware 4.4803, diversity_selection 3.2418, dynamic_selection 6.4926, equal_weights 6.6942, exhaustive_selection 3.2892, forward_selection 3.3955, learned_weights 8.1359, stacking 7.8271, threshold 3.7160, top_k 3.6824 | 24940544 | – |
| 8 | – | – | 15.8478 | – | backward_elimination 3.3462, best_party 2.9090, cost_aware 3.8527, diversity_selection 4.5015, dynamic_selection 7.4523, equal_weights 6.5302, exhaustive_selection 3.2650, forward_selection 3.3804, learned_weights 6.4385, stacking 6.6787, threshold 2.9999, top_k 3.2591 | 24018944 | – |
| 9 | – | – | 17.1593 | – | backward_elimination 2.9709, best_party 2.7173, cost_aware 2.5417, diversity_selection 2.6014, dynamic_selection 5.9232, equal_weights 5.3190, exhaustive_selection 2.6174, forward_selection 2.5034, learned_weights 5.2671, stacking 5.1310, threshold 2.5250, top_k 2.7685 | 24154112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
