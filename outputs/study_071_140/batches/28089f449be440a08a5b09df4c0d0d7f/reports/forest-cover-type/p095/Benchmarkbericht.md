# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31321 | 0.68091 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38118 | 0.69636 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37042 | 0.68732 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32037 | 0.68175 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51114 | 0.70917 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.43637 | 0.58875 |
| 4 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 5 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 6 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.32286 | 0.68120 |
| 7 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39000 | 0.66796 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34446 | 0.66329 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38350 | 0.68330 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.50889 | 0.70749 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.39089 | 0.68595 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36123 | 0.67075 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35837 | 0.66440 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31403 | 0.68129 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51468 | 0.71117 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |
| 9 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.44570 | 0.63835 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.18154 | -0.03400 |
| 3 | backward_elimination | 1 | paired | -0.06075 | -0.12547 |
| 3 | best_party | 1 | paired | -0.06075 | -0.12547 |
| 3 | cost_aware | 1 | paired | -0.06075 | -0.12547 |
| 3 | diversity_selection | 1 | paired | -0.06075 | -0.12547 |
| 3 | dynamic_selection | 1 | paired | -0.11595 | -0.01786 |
| 3 | equal_weights | 1 | paired | -0.12670 | -0.02689 |
| 3 | exhaustive_selection | 1 | paired | -0.06075 | -0.12547 |
| 3 | forward_selection | 1 | paired | -0.06075 | -0.12547 |
| 3 | learned_weights | 1 | paired | -0.17675 | -0.03247 |
| 3 | stacking | 1 | paired | +0.01402 | -0.00504 |
| 3 | threshold | 1 | paired | -0.06075 | -0.12547 |
| 3 | top_k | 1 | paired | -0.06075 | -0.12547 |
| 4 | – | 5 | paired | -0.11013 | -0.02620 |
| 6 | – | 1 | paired | -0.17426 | -0.03302 |
| 8 | backward_elimination | 5 | paired | -0.11013 | -0.02620 |
| 8 | best_party | 5 | paired | -0.11013 | -0.02620 |
| 8 | cost_aware | 5 | paired | -0.11013 | -0.02620 |
| 8 | diversity_selection | 5 | paired | -0.11013 | -0.02620 |
| 8 | dynamic_selection | 5 | paired | -0.11102 | -0.04420 |
| 8 | equal_weights | 5 | paired | -0.15656 | -0.04887 |
| 8 | exhaustive_selection | 5 | paired | -0.11013 | -0.02620 |
| 8 | forward_selection | 5 | paired | -0.11013 | -0.02620 |
| 8 | learned_weights | 5 | paired | -0.11752 | -0.02885 |
| 8 | stacking | 5 | paired | +0.00787 | -0.00467 |
| 8 | threshold | 5 | paired | -0.11013 | -0.02620 |
| 8 | top_k | 5 | paired | -0.11013 | -0.02620 |
| 9 | backward_elimination | 7 | paired | -0.04904 | -0.07656 |
| 9 | best_party | 7 | paired | -0.04904 | -0.07656 |
| 9 | cost_aware | 7 | paired | -0.04904 | -0.07656 |
| 9 | diversity_selection | 7 | paired | -0.04904 | -0.07656 |
| 9 | dynamic_selection | 7 | paired | -0.13351 | -0.04416 |
| 9 | equal_weights | 7 | paired | -0.13637 | -0.05052 |
| 9 | exhaustive_selection | 7 | paired | -0.04904 | -0.07656 |
| 9 | forward_selection | 7 | paired | -0.04904 | -0.07656 |
| 9 | learned_weights | 7 | paired | -0.18071 | -0.03362 |
| 9 | stacking | 7 | paired | +0.01994 | -0.00374 |
| 9 | threshold | 7 | paired | -0.04904 | -0.07656 |
| 9 | top_k | 7 | paired | -0.04904 | -0.07656 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01394 | -0.00449 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15833 | -0.03165 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13988 | -0.04209 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.15531 | -0.03107 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12016 | -0.03541 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 95.8543 | 0.1705 | – | – | – |
| 2 | – | – | 0.0320 | 0.1430 | – | – | – |
| 3 | – | – | 43.7101 | – | backward_elimination 0.1022, best_party 0.0852, cost_aware 0.0792, diversity_selection 0.0805, dynamic_selection 0.1674, equal_weights 0.1549, exhaustive_selection 0.0801, forward_selection 0.0785, learned_weights 0.1524, stacking 0.1603, threshold 0.0862, top_k 0.0822 | – | – |
| 4 | – | – | 0.0688 | 0.2712 | – | – | – |
| 5 | – | – | 178.4975 | 0.3400 | – | – | – |
| 6 | – | – | 0.0250 | 0.1562 | – | – | – |
| 7 | – | – | 183.3464 | 0.4352 | – | – | – |
| 8 | – | – | 90.4184 | – | backward_elimination 0.0856, best_party 0.0802, cost_aware 0.0807, diversity_selection 0.0804, dynamic_selection 0.1637, equal_weights 0.1529, exhaustive_selection 0.0996, forward_selection 0.0854, learned_weights 0.1529, stacking 0.1711, threshold 0.0898, top_k 0.0822 | – | – |
| 9 | – | – | 27.0584 | – | backward_elimination 0.1003, best_party 0.0935, cost_aware 0.0949, diversity_selection 0.0818, dynamic_selection 0.1647, equal_weights 0.1582, exhaustive_selection 0.0853, forward_selection 0.0796, learned_weights 0.1542, stacking 0.1587, threshold 0.0796, top_k 0.0842 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
