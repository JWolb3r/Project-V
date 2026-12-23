# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.39675 | 0.42428 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24391 | 0.32050 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61785 | 0.61798 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24391 | 0.32050 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61840 | 0.61852 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69846 | 0.69970 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61848 | 0.61860 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32389 | 0.37162 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27006 | 0.33656 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24930 | 0.32377 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62667 | 0.62670 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24392 | 0.32050 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62695 | 0.62698 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69684 | 0.69801 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62699 | 0.62702 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 8 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24390 | 0.32049 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65186 | 0.65195 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24390 | 0.32049 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.69566 | 0.69680 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.54420 | 0.54780 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.22499 | -0.19754 |
| 3 | backward_elimination | 1 | paired | -0.37815 | -0.30165 |
| 3 | best_party | 1 | paired | -0.00358 | -0.00354 |
| 3 | cost_aware | 1 | paired | -0.00358 | -0.00354 |
| 3 | diversity_selection | 1 | paired | -0.00358 | -0.00354 |
| 3 | dynamic_selection | 1 | paired | -0.00421 | -0.00416 |
| 3 | equal_weights | 1 | paired | -0.37815 | -0.30165 |
| 3 | exhaustive_selection | 1 | paired | -0.00358 | -0.00354 |
| 3 | forward_selection | 1 | paired | -0.00358 | -0.00354 |
| 3 | learned_weights | 1 | paired | -0.00366 | -0.00362 |
| 3 | stacking | 1 | paired | +0.07639 | +0.07756 |
| 3 | threshold | 1 | paired | -0.00358 | -0.00354 |
| 3 | top_k | 1 | paired | -0.00358 | -0.00354 |
| 4 | – | 7 | paired | -0.29783 | -0.25018 |
| 5 | – | 1 | paired | -0.35200 | -0.28558 |
| 6 | backward_elimination | 7 | paired | -0.37242 | -0.29802 |
| 6 | best_party | 7 | paired | +0.00528 | +0.00522 |
| 6 | cost_aware | 7 | paired | +0.00528 | +0.00522 |
| 6 | diversity_selection | 7 | paired | +0.00528 | +0.00522 |
| 6 | dynamic_selection | 7 | paired | +0.00496 | +0.00490 |
| 6 | equal_weights | 7 | paired | -0.37779 | -0.30130 |
| 6 | exhaustive_selection | 7 | paired | +0.00528 | +0.00522 |
| 6 | forward_selection | 7 | paired | +0.00528 | +0.00522 |
| 6 | learned_weights | 7 | paired | +0.00524 | +0.00518 |
| 6 | stacking | 7 | paired | +0.07512 | +0.07621 |
| 6 | threshold | 7 | paired | +0.00528 | +0.00522 |
| 6 | top_k | 7 | paired | +0.00528 | +0.00522 |
| 9 | backward_elimination | 8 | paired | -0.37783 | -0.30133 |
| 9 | best_party | 8 | paired | -0.07753 | -0.07402 |
| 9 | cost_aware | 8 | paired | -0.07753 | -0.07402 |
| 9 | diversity_selection | 8 | paired | -0.07753 | -0.07402 |
| 9 | dynamic_selection | 8 | paired | +0.03013 | +0.03014 |
| 9 | equal_weights | 8 | paired | -0.37783 | -0.30133 |
| 9 | exhaustive_selection | 8 | paired | -0.07753 | -0.07402 |
| 9 | forward_selection | 8 | paired | -0.07753 | -0.07402 |
| 9 | learned_weights | 8 | paired | -0.07753 | -0.07402 |
| 9 | stacking | 8 | paired | +0.07392 | +0.07499 |
| 9 | threshold | 8 | paired | -0.07753 | -0.07402 |
| 9 | top_k | 8 | paired | -0.07753 | -0.07402 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29161 | -0.24443 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37613 | -0.30033 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37792 | -0.30142 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01029 | +0.01029 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07515 | +0.07625 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02528 | -0.02411 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02532 | -0.02415 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9960 | 3.1240 | – | – | – |
| 2 | – | – | 0.0495 | 1.5904 | – | 2576384 | – |
| 3 | – | – | 1.4625 | – | backward_elimination 6.4425, best_party 1.3883, cost_aware 1.0965, diversity_selection 1.2582, dynamic_selection 6.2458, equal_weights 8.1434, exhaustive_selection 1.1985, forward_selection 1.2478, learned_weights 7.4432, stacking 7.1669, threshold 1.2332, top_k 1.5690 | 25018368 | – |
| 4 | – | – | 0.0565 | 1.4909 | – | 3878912 | – |
| 5 | – | – | 0.0596 | 2.5771 | – | 3493888 | – |
| 6 | – | – | 1.6872 | – | backward_elimination 3.5852, best_party 1.3049, cost_aware 1.7115, diversity_selection 1.1880, dynamic_selection 6.8098, equal_weights 6.5534, exhaustive_selection 1.1970, forward_selection 1.3166, learned_weights 7.4725, stacking 7.3820, threshold 1.2959, top_k 1.3961 | 25169920 | – |
| 7 | – | – | 1.6959 | 2.8244 | – | – | – |
| 8 | – | – | 1.1046 | 2.6264 | – | – | – |
| 9 | – | – | 1.4340 | – | backward_elimination 6.0576, best_party 1.5470, cost_aware 1.3157, diversity_selection 1.5982, dynamic_selection 6.1626, equal_weights 6.4622, exhaustive_selection 2.0017, forward_selection 1.4722, learned_weights 7.6037, stacking 6.7444, threshold 1.5464, top_k 1.4416 | 25968640 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
