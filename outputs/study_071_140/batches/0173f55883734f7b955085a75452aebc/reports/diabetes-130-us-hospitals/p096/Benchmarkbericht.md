# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.28617 | 0.55831 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32560 | 0.56976 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32822 | 0.56976 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38802 | 0.58294 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32560 | 0.56976 |
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34420 | 0.56912 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32709 | 0.56003 |
| 5 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 6 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.29580 | 0.56318 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32633 | 0.57249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.33929 | 0.57609 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.39483 | 0.58535 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32633 | 0.57249 |
| 7 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.57510 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.28515 | 0.55529 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31949 | 0.56704 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32071 | 0.56738 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.38980 | 0.58280 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31949 | 0.56704 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34710 | 0.56988 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.32184 | 0.55743 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.02286 | -0.00844 |
| 1 | best_party | 3 | paired | -0.02286 | -0.00844 |
| 1 | cost_aware | 3 | paired | -0.02286 | -0.00844 |
| 1 | diversity_selection | 3 | paired | -0.02286 | -0.00844 |
| 1 | dynamic_selection | 3 | paired | -0.08089 | -0.01925 |
| 1 | equal_weights | 3 | paired | -0.04146 | -0.00780 |
| 1 | exhaustive_selection | 3 | paired | -0.02286 | -0.00844 |
| 1 | forward_selection | 3 | paired | -0.02286 | -0.00844 |
| 1 | learned_weights | 3 | paired | -0.03884 | -0.00780 |
| 1 | stacking | 3 | paired | +0.02096 | +0.00538 |
| 1 | threshold | 3 | paired | -0.04146 | -0.00780 |
| 1 | top_k | 3 | paired | -0.02286 | -0.00844 |
| 2 | – | 5 | paired | -0.01943 | -0.01032 |
| 4 | – | 6 | paired | -0.03581 | -0.02138 |
| 7 | backward_elimination | 6 | paired | -0.01790 | -0.00631 |
| 7 | best_party | 6 | paired | -0.01790 | -0.00631 |
| 7 | cost_aware | 6 | paired | -0.01790 | -0.00631 |
| 7 | diversity_selection | 6 | paired | -0.01790 | -0.00631 |
| 7 | dynamic_selection | 6 | paired | -0.06711 | -0.01823 |
| 7 | equal_weights | 6 | paired | -0.03658 | -0.00892 |
| 7 | exhaustive_selection | 6 | paired | -0.01790 | -0.00631 |
| 7 | forward_selection | 6 | paired | -0.01790 | -0.00631 |
| 7 | learned_weights | 6 | paired | -0.02362 | -0.00532 |
| 7 | stacking | 6 | paired | +0.03192 | +0.00394 |
| 7 | threshold | 6 | paired | -0.03658 | -0.00892 |
| 7 | top_k | 6 | paired | -0.01790 | -0.00631 |
| 8 | backward_elimination | 5 | paired | -0.01943 | -0.01032 |
| 8 | best_party | 5 | paired | -0.01943 | -0.01032 |
| 8 | cost_aware | 5 | paired | -0.01943 | -0.01032 |
| 8 | diversity_selection | 5 | paired | -0.01943 | -0.01032 |
| 8 | dynamic_selection | 5 | paired | -0.08137 | -0.02491 |
| 8 | equal_weights | 5 | paired | -0.04704 | -0.01316 |
| 8 | exhaustive_selection | 5 | paired | -0.01943 | -0.01032 |
| 8 | forward_selection | 5 | paired | -0.01943 | -0.01032 |
| 8 | learned_weights | 5 | paired | -0.04581 | -0.01282 |
| 8 | stacking | 5 | paired | +0.02328 | +0.00259 |
| 8 | threshold | 5 | paired | -0.04704 | -0.01316 |
| 8 | top_k | 5 | paired | -0.01943 | -0.01032 |
| 9 | – | 3 | paired | -0.04522 | -0.02014 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04169 | -0.00996 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07646 | -0.02079 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03349 | -0.01728 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04169 | -0.00996 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02539 | +0.00397 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03609 | -0.00865 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02006 | -0.00836 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.6284 | – | backward_elimination 0.1104, best_party 0.0954, cost_aware 0.0928, diversity_selection 0.0925, dynamic_selection 0.1839, equal_weights 0.1725, exhaustive_selection 0.0922, forward_selection 0.0907, learned_weights 0.1673, stacking 0.1776, threshold 0.1805, top_k 0.0932 | – | – |
| 2 | – | – | 0.0198 | 0.1884 | – | – | – |
| 3 | – | – | 25.6965 | 0.3020 | – | – | – |
| 4 | – | – | 0.0095 | 0.1042 | – | – | – |
| 5 | – | – | 21.0460 | 0.2748 | – | – | – |
| 6 | – | – | 21.9165 | 0.1958 | – | – | – |
| 7 | – | – | 10.6130 | – | backward_elimination 0.0918, best_party 0.0803, cost_aware 0.0839, diversity_selection 0.0842, dynamic_selection 0.1858, equal_weights 0.1960, exhaustive_selection 0.0836, forward_selection 0.0857, learned_weights 0.1713, stacking 0.1773, threshold 0.1732, top_k 0.0834 | – | – |
| 8 | – | – | 13.1334 | – | backward_elimination 0.1031, best_party 0.0968, cost_aware 0.0924, diversity_selection 0.0937, dynamic_selection 0.1785, equal_weights 0.1900, exhaustive_selection 0.1072, forward_selection 0.1207, learned_weights 0.2220, stacking 0.2082, threshold 0.1888, top_k 0.1014 | – | – |
| 9 | – | – | 0.0091 | 0.1019 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
