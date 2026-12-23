# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20186 | 0.47571 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20186 | 0.47571 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20745 | 0.52758 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19239 | 0.49829 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.23021 | 0.63833 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 1 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20212 | 0.51722 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19752 | 0.52354 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19752 | 0.52354 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.18991 | 0.52602 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19751 | 0.52352 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24994 | 0.63521 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20852 | 0.52562 |
| 3 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20186 | 0.47571 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 6 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19701 | 0.50646 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19701 | 0.50646 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19701 | 0.50646 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20264 | 0.51766 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19700 | 0.50647 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24920 | 0.63336 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.20076 | 0.51301 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.19099 | 0.44853 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.00978 | -0.00802 |
| 1 | best_party | 5 | paired | -0.01003 | -0.04953 |
| 1 | cost_aware | 5 | paired | -0.01003 | -0.04953 |
| 1 | diversity_selection | 5 | paired | -0.00978 | -0.00802 |
| 1 | dynamic_selection | 5 | paired | -0.00444 | +0.00234 |
| 1 | equal_weights | 5 | paired | -0.00978 | -0.00802 |
| 1 | exhaustive_selection | 5 | paired | -0.00978 | -0.00802 |
| 1 | forward_selection | 5 | paired | -0.00978 | -0.00802 |
| 1 | learned_weights | 5 | paired | -0.01951 | -0.02695 |
| 1 | stacking | 5 | paired | +0.01832 | +0.11310 |
| 1 | threshold | 5 | paired | -0.00978 | -0.00802 |
| 1 | top_k | 5 | paired | -0.00978 | -0.00802 |
| 2 | backward_elimination | 3 | paired | -0.00484 | -0.00011 |
| 2 | best_party | 3 | paired | -0.01584 | -0.00219 |
| 2 | cost_aware | 3 | paired | -0.01584 | -0.00219 |
| 2 | diversity_selection | 3 | paired | -0.00484 | -0.00011 |
| 2 | dynamic_selection | 3 | paired | -0.02345 | +0.00029 |
| 2 | equal_weights | 3 | paired | -0.00484 | -0.00011 |
| 2 | exhaustive_selection | 3 | paired | -0.00484 | -0.00011 |
| 2 | forward_selection | 3 | paired | -0.00484 | -0.00011 |
| 2 | learned_weights | 3 | paired | -0.01585 | -0.00221 |
| 2 | stacking | 3 | paired | +0.03658 | +0.10948 |
| 2 | threshold | 3 | paired | -0.00484 | -0.00011 |
| 2 | top_k | 3 | paired | -0.00484 | -0.00011 |
| 4 | – | 5 | paired | -0.01003 | -0.04953 |
| 6 | – | 9 | paired | -0.01428 | -0.02245 |
| 7 | backward_elimination | 9 | paired | -0.01053 | -0.01590 |
| 7 | best_party | 9 | paired | -0.01428 | -0.02245 |
| 7 | cost_aware | 9 | paired | -0.01428 | -0.02245 |
| 7 | diversity_selection | 9 | paired | -0.01053 | -0.01590 |
| 7 | dynamic_selection | 9 | paired | -0.00864 | -0.01125 |
| 7 | equal_weights | 9 | paired | -0.01053 | -0.01590 |
| 7 | exhaustive_selection | 9 | paired | -0.01053 | -0.01590 |
| 7 | forward_selection | 9 | paired | -0.01053 | -0.01590 |
| 7 | learned_weights | 9 | paired | -0.01429 | -0.02244 |
| 7 | stacking | 9 | paired | +0.03791 | +0.10445 |
| 7 | threshold | 9 | paired | -0.01053 | -0.01590 |
| 7 | top_k | 9 | paired | -0.01053 | -0.01590 |
| 8 | – | 3 | paired | -0.02237 | -0.07720 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03094 | +0.10901 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01218 | -0.00287 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01556 | -0.04972 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01655 | -0.01720 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00838 | -0.00801 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01338 | -0.02472 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01338 | -0.02472 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3128 | – | backward_elimination 9.0397, best_party 4.5847, cost_aware 5.5487, diversity_selection 9.7579, dynamic_selection 9.7287, equal_weights 10.6369, exhaustive_selection 11.3920, forward_selection 10.8468, learned_weights 10.7893, stacking 11.2642, threshold 11.2998, top_k 11.1806 | 24760320 | – |
| 2 | – | – | 1.3345 | – | backward_elimination 11.7293, best_party 5.0507, cost_aware 5.9842, diversity_selection 10.4175, dynamic_selection 10.2321, equal_weights 11.1510, exhaustive_selection 10.7223, forward_selection 9.8517, learned_weights 11.5978, stacking 11.6815, threshold 11.3937, top_k 10.6042 | 23412736 | – |
| 3 | – | – | 1.3045 | 9.9819 | – | – | – |
| 4 | – | – | 0.1031 | 5.6175 | – | 5066752 | – |
| 5 | – | – | 1.3749 | 10.2728 | – | – | – |
| 6 | – | – | 0.1397 | 6.3456 | – | 4165632 | – |
| 7 | – | – | 1.1467 | – | backward_elimination 10.4324, best_party 6.0716, cost_aware 4.9816, diversity_selection 10.8859, dynamic_selection 10.2106, equal_weights 12.4492, exhaustive_selection 9.7618, forward_selection 10.8481, learned_weights 8.8171, stacking 10.4209, threshold 9.7912, top_k 10.3073 | 25915392 | – |
| 8 | – | – | 0.2155 | 4.9777 | – | 3530752 | – |
| 9 | – | – | 1.1348 | 10.1017 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
