# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24405 | 0.70175 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23670 | 0.66518 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23670 | 0.66518 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23670 | 0.66518 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22571 | 0.65922 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24335 | 0.69936 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28140 | 0.71204 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23670 | 0.66518 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24968 | 0.71010 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33631 | 0.73175 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24433 | 0.70063 |
| 2 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23670 | 0.66518 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23640 | 0.67470 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.04899 | 0.31971 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.67994 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23194 | 0.66737 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23194 | 0.66737 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22533 | 0.65043 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21331 | 0.62504 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22592 | 0.65180 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.67994 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.67994 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23907 | 0.68426 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31382 | 0.71373 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.67994 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.67994 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23640 | 0.67470 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23640 | 0.67470 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.22848 | 0.66395 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24173 | 0.69627 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24569 | 0.70601 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33148 | 0.73056 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 8 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24562 | 0.70436 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23174 | 0.66800 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.00094 | +0.00078 |
| 2 | best_party | 6 | paired | -0.00828 | -0.03580 |
| 2 | cost_aware | 6 | paired | -0.00828 | -0.03580 |
| 2 | diversity_selection | 6 | paired | -0.00828 | -0.03580 |
| 2 | dynamic_selection | 6 | paired | -0.01928 | -0.04176 |
| 2 | equal_weights | 6 | paired | -0.00164 | -0.00161 |
| 2 | exhaustive_selection | 6 | paired | +0.03641 | +0.01106 |
| 2 | forward_selection | 6 | paired | -0.00828 | -0.03580 |
| 2 | learned_weights | 6 | paired | +0.00469 | +0.00912 |
| 2 | stacking | 6 | paired | +0.09132 | +0.03077 |
| 2 | threshold | 6 | paired | -0.00066 | -0.00035 |
| 2 | top_k | 6 | paired | -0.00828 | -0.03580 |
| 3 | – | 1 | paired | -0.09993 | -0.06226 |
| 5 | – | 4 | paired | -0.21691 | -0.39655 |
| 7 | backward_elimination | 4 | paired | -0.02986 | -0.03632 |
| 7 | best_party | 4 | paired | -0.03396 | -0.04889 |
| 7 | cost_aware | 4 | paired | -0.03396 | -0.04889 |
| 7 | diversity_selection | 4 | paired | -0.04058 | -0.06583 |
| 7 | dynamic_selection | 4 | paired | -0.05260 | -0.09122 |
| 7 | equal_weights | 4 | paired | -0.03998 | -0.06446 |
| 7 | exhaustive_selection | 4 | paired | -0.02986 | -0.03632 |
| 7 | forward_selection | 4 | paired | -0.02986 | -0.03632 |
| 7 | learned_weights | 4 | paired | -0.02684 | -0.03201 |
| 7 | stacking | 4 | paired | +0.04791 | -0.00253 |
| 7 | threshold | 4 | paired | -0.02986 | -0.03632 |
| 7 | top_k | 4 | paired | -0.02986 | -0.03632 |
| 8 | backward_elimination | 1 | paired | -0.09071 | -0.03260 |
| 8 | best_party | 1 | paired | -0.09993 | -0.06226 |
| 8 | cost_aware | 1 | paired | -0.09993 | -0.06226 |
| 8 | diversity_selection | 1 | paired | -0.09071 | -0.03260 |
| 8 | dynamic_selection | 1 | paired | -0.10785 | -0.07301 |
| 8 | equal_weights | 1 | paired | -0.09460 | -0.04069 |
| 8 | exhaustive_selection | 1 | paired | -0.09071 | -0.03260 |
| 8 | forward_selection | 1 | paired | -0.09071 | -0.03260 |
| 8 | learned_weights | 1 | paired | -0.09064 | -0.03095 |
| 8 | stacking | 1 | paired | -0.00485 | -0.00640 |
| 8 | threshold | 1 | paired | -0.09071 | -0.03260 |
| 8 | top_k | 1 | paired | -0.09071 | -0.03260 |
| 9 | – | 6 | paired | -0.01325 | -0.03298 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04295 | -0.03491 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04652 | -0.04474 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02805 | -0.01928 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04739 | -0.04898 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04739 | -0.04898 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04541 | -0.03559 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05991 | -0.06866 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04295 | -0.03491 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04041 | -0.02309 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11003 | -0.16393 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04479 | +0.00728 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03760 | -0.01795 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04050 | -0.02271 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 182.7972 | 2.3077 | – | – | – |
| 2 | – | – | 457.4356 | – | backward_elimination 2.3395, best_party 0.7667, cost_aware 0.7877, diversity_selection 0.7869, dynamic_selection 3.9313, equal_weights 3.7148, exhaustive_selection 1.5522, forward_selection 0.9291, learned_weights 3.7580, stacking 4.0000, threshold 2.5673, top_k 0.6000 | 23896064 | – |
| 3 | – | – | 0.0778 | 1.0589 | – | 3452928 | – |
| 4 | – | – | 132.5547 | 1.5812 | – | – | – |
| 5 | – | – | 0.0285 | 0.9072 | – | 4001792 | – |
| 6 | – | – | 177.4633 | 1.9324 | – | – | – |
| 7 | – | – | 364.9097 | – | backward_elimination 1.8037, best_party 0.5793, cost_aware 0.6125, diversity_selection 2.3699, dynamic_selection 2.9956, equal_weights 3.0703, exhaustive_selection 1.7975, forward_selection 1.7248, learned_weights 2.8034, stacking 2.8571, threshold 1.7465, top_k 1.6738 | 25247744 | – |
| 8 | – | – | 671.0661 | – | backward_elimination 2.3808, best_party 0.5669, cost_aware 0.5661, diversity_selection 2.1070, dynamic_selection 2.6940, equal_weights 2.7095, exhaustive_selection 2.1437, forward_selection 2.1707, learned_weights 2.6900, stacking 2.7383, threshold 2.1942, top_k 2.1472 | 25456640 | – |
| 9 | – | – | 0.0285 | 1.1887 | – | 3997696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
