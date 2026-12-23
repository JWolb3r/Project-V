# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88761 | 0.99942 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.70188 | 0.99902 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.86961 | 0.99946 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / learned_weights (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.91596 | 0.99960 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89218 | 0.99951 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 1 | credit-card-fraud | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.90730 | 0.99956 |
| 2 | credit-card-fraud | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.72990 | 0.99856 |
| 3 | credit-card-fraud | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.85443 | 0.99928 |
| 4 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 5 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87666 | 0.99940 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.57377 | 0.99879 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.82125 | 0.99930 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87390 | 0.99942 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89188 | 0.99953 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88268 | 0.99947 |
| 6 | credit-card-fraud | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88448 | 0.99947 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87586 | 0.99946 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / best_party (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.74220 | 0.99910 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.84730 | 0.99937 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.88877 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 7 | credit-card-fraud | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.89988 | 0.99951 |
| 8 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 9 | credit-card-fraud | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.87666 | 0.99940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.00264 | -0.00002 |
| 1 | best_party | 5 | paired | -0.01705 | -0.00016 |
| 1 | cost_aware | 5 | paired | +0.00264 | -0.00002 |
| 1 | diversity_selection | 5 | paired | +0.00264 | -0.00002 |
| 1 | dynamic_selection | 5 | paired | -0.20277 | -0.00056 |
| 1 | equal_weights | 5 | paired | -0.03504 | -0.00012 |
| 1 | exhaustive_selection | 5 | paired | +0.00264 | -0.00002 |
| 1 | forward_selection | 5 | paired | +0.00264 | -0.00002 |
| 1 | learned_weights | 5 | paired | +0.01130 | +0.00002 |
| 1 | stacking | 5 | paired | -0.01247 | -0.00007 |
| 1 | threshold | 5 | paired | +0.00264 | -0.00002 |
| 1 | top_k | 5 | paired | +0.00264 | -0.00002 |
| 2 | – | 5 | paired | -0.17475 | -0.00102 |
| 3 | – | 8 | paired | -0.05260 | -0.00026 |
| 6 | backward_elimination | 4 | paired | +0.00053 | +0.00009 |
| 6 | best_party | 4 | paired | -0.00729 | +0.00002 |
| 6 | cost_aware | 4 | paired | +0.00053 | +0.00009 |
| 6 | diversity_selection | 4 | paired | +0.00053 | +0.00009 |
| 6 | dynamic_selection | 4 | paired | -0.31018 | -0.00060 |
| 6 | equal_weights | 4 | paired | -0.06270 | -0.00009 |
| 6 | exhaustive_selection | 4 | paired | +0.00053 | +0.00009 |
| 6 | forward_selection | 4 | paired | +0.00053 | +0.00009 |
| 6 | learned_weights | 4 | paired | -0.01005 | +0.00004 |
| 6 | stacking | 4 | paired | +0.00793 | +0.00014 |
| 6 | threshold | 4 | paired | -0.00127 | +0.00009 |
| 6 | top_k | 4 | paired | +0.00053 | +0.00009 |
| 7 | backward_elimination | 8 | paired | -0.03116 | -0.00009 |
| 7 | best_party | 8 | paired | -0.00715 | -0.00004 |
| 7 | cost_aware | 8 | paired | -0.00715 | -0.00004 |
| 7 | diversity_selection | 8 | paired | -0.00715 | -0.00004 |
| 7 | dynamic_selection | 8 | paired | -0.16483 | -0.00044 |
| 7 | equal_weights | 8 | paired | -0.05973 | -0.00018 |
| 7 | exhaustive_selection | 8 | paired | -0.00715 | -0.00004 |
| 7 | forward_selection | 8 | paired | -0.00715 | -0.00004 |
| 7 | learned_weights | 8 | paired | -0.00715 | -0.00004 |
| 7 | stacking | 8 | paired | -0.01826 | -0.00004 |
| 7 | threshold | 8 | paired | -0.00715 | -0.00004 |
| 7 | top_k | 8 | paired | -0.00715 | -0.00004 |
| 9 | – | 4 | paired | -0.00729 | +0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05249 | -0.00013 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00197 | +0.00001 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00933 | -0.00001 |
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07821 | -0.00042 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00193 | +0.00001 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00760 | +0.00001 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01050 | -0.00006 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.22593 | -0.00053 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00133 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 711.6295 | – | backward_elimination 0.1842, best_party 0.0948, cost_aware 0.1741, diversity_selection 0.1831, dynamic_selection 0.4257, equal_weights 0.3573, exhaustive_selection 0.1737, forward_selection 0.1532, learned_weights 0.3684, stacking 0.4603, threshold 0.1516, top_k 0.1393 | 9871360 | – |
| 2 | – | – | 0.0425 | 0.2932 | – | 6737920 | – |
| 3 | – | – | 0.0547 | 0.3393 | – | 5955584 | – |
| 4 | – | – | 10.7951 | 0.2039 | – | – | – |
| 5 | – | – | 17.1259 | 0.3371 | – | – | – |
| 6 | – | – | 476.8280 | – | backward_elimination 0.1735, best_party 0.0730, cost_aware 0.1670, diversity_selection 0.1762, dynamic_selection 0.4656, equal_weights 0.3867, exhaustive_selection 0.1404, forward_selection 0.1420, learned_weights 0.4327, stacking 0.3603, threshold 0.2179, top_k 0.1766 | 10039296 | – |
| 7 | – | – | 638.0019 | – | backward_elimination 0.2367, best_party 0.0737, cost_aware 0.1002, diversity_selection 0.0911, dynamic_selection 0.4308, equal_weights 0.4569, exhaustive_selection 0.0968, forward_selection 0.0905, learned_weights 0.4368, stacking 0.4391, threshold 0.0895, top_k 0.1092 | 10383360 | – |
| 8 | – | – | 34.9570 | 0.2219 | – | – | – |
| 9 | – | – | 0.0247 | 0.1738 | – | 6905856 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
