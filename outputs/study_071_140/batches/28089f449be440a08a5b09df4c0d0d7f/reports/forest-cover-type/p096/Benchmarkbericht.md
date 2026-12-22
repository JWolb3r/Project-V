# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36123 | 0.67075 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.35837 | 0.66440 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31403 | 0.68129 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51468 | 0.71117 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 1 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44570 | 0.63835 |
| 2 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 3 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 4 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32286 | 0.68120 |
| 5 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31321 | 0.68091 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38118 | 0.69636 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.37042 | 0.68732 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32037 | 0.68175 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.51114 | 0.70917 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 6 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.43637 | 0.58875 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39000 | 0.66796 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34446 | 0.66329 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38350 | 0.68330 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.50889 | 0.70749 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39089 | 0.68595 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.04904 | -0.07656 |
| 1 | best_party | 9 | paired | -0.04904 | -0.07656 |
| 1 | cost_aware | 9 | paired | -0.04904 | -0.07656 |
| 1 | diversity_selection | 9 | paired | -0.04904 | -0.07656 |
| 1 | dynamic_selection | 9 | paired | -0.13351 | -0.04416 |
| 1 | equal_weights | 9 | paired | -0.13637 | -0.05052 |
| 1 | exhaustive_selection | 9 | paired | -0.04904 | -0.07656 |
| 1 | forward_selection | 9 | paired | -0.04904 | -0.07656 |
| 1 | learned_weights | 9 | paired | -0.18071 | -0.03362 |
| 1 | stacking | 9 | paired | +0.01994 | -0.00374 |
| 1 | threshold | 9 | paired | -0.04904 | -0.07656 |
| 1 | top_k | 9 | paired | -0.04904 | -0.07656 |
| 3 | – | 7 | paired | -0.11013 | -0.02620 |
| 4 | – | 2 | paired | -0.17426 | -0.03302 |
| 5 | – | 9 | paired | -0.18154 | -0.03400 |
| 6 | backward_elimination | 2 | paired | -0.06075 | -0.12547 |
| 6 | best_party | 2 | paired | -0.06075 | -0.12547 |
| 6 | cost_aware | 2 | paired | -0.06075 | -0.12547 |
| 6 | diversity_selection | 2 | paired | -0.06075 | -0.12547 |
| 6 | dynamic_selection | 2 | paired | -0.11595 | -0.01786 |
| 6 | equal_weights | 2 | paired | -0.12670 | -0.02689 |
| 6 | exhaustive_selection | 2 | paired | -0.06075 | -0.12547 |
| 6 | forward_selection | 2 | paired | -0.06075 | -0.12547 |
| 6 | learned_weights | 2 | paired | -0.17675 | -0.03247 |
| 6 | stacking | 2 | paired | +0.01402 | -0.00504 |
| 6 | threshold | 2 | paired | -0.06075 | -0.12547 |
| 6 | top_k | 2 | paired | -0.06075 | -0.12547 |
| 8 | backward_elimination | 7 | paired | -0.11013 | -0.02620 |
| 8 | best_party | 7 | paired | -0.11013 | -0.02620 |
| 8 | cost_aware | 7 | paired | -0.11013 | -0.02620 |
| 8 | diversity_selection | 7 | paired | -0.11013 | -0.02620 |
| 8 | dynamic_selection | 7 | paired | -0.11102 | -0.04420 |
| 8 | equal_weights | 7 | paired | -0.15656 | -0.04887 |
| 8 | exhaustive_selection | 7 | paired | -0.11013 | -0.02620 |
| 8 | forward_selection | 7 | paired | -0.11013 | -0.02620 |
| 8 | learned_weights | 7 | paired | -0.11752 | -0.02885 |
| 8 | stacking | 7 | paired | +0.00787 | -0.00467 |
| 8 | threshold | 7 | paired | -0.11013 | -0.02620 |
| 8 | top_k | 7 | paired | -0.11013 | -0.02620 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13988 | -0.04209 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15531 | -0.03107 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12016 | -0.03541 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01394 | -0.00449 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07331 | -0.07608 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.15833 | -0.03165 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 27.2092 | – | backward_elimination 0.0911, best_party 0.0889, cost_aware 0.0896, diversity_selection 0.0828, dynamic_selection 0.1836, equal_weights 0.1531, exhaustive_selection 0.0791, forward_selection 0.0814, learned_weights 0.1533, stacking 0.1601, threshold 0.0801, top_k 0.0802 | – | – |
| 2 | – | – | 96.0242 | 0.1668 | – | – | – |
| 3 | – | – | 0.0757 | 0.2969 | – | – | – |
| 4 | – | – | 0.0329 | 0.1597 | – | – | – |
| 5 | – | – | 0.0347 | 0.1496 | – | – | – |
| 6 | – | – | 43.6029 | – | backward_elimination 0.0877, best_party 0.0793, cost_aware 0.0839, diversity_selection 0.0850, dynamic_selection 0.1607, equal_weights 0.1526, exhaustive_selection 0.0805, forward_selection 0.0804, learned_weights 0.1520, stacking 0.1576, threshold 0.0799, top_k 0.0826 | – | – |
| 7 | – | – | 178.0525 | 0.4060 | – | – | – |
| 8 | – | – | 91.9689 | – | backward_elimination 0.0881, best_party 0.0836, cost_aware 0.0890, diversity_selection 0.0929, dynamic_selection 0.1713, equal_weights 0.1516, exhaustive_selection 0.0798, forward_selection 0.0868, learned_weights 0.1521, stacking 0.1591, threshold 0.0806, top_k 0.0829 | – | – |
| 9 | – | – | 183.2287 | 0.4635 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
