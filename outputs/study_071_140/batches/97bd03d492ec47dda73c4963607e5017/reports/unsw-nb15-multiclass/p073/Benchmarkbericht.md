# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33864 | 0.70576 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27440 | 0.64187 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43423 | 0.75739 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 2 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.39032 | 0.74560 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.42195 | 0.74844 |
| 4 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37543 | 0.74472 |
| 5 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38605 | 0.74375 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.33122 | 0.70375 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.32342 | 0.72109 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43011 | 0.75375 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38141 | 0.73899 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30020 | 0.67706 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27495 | 0.65301 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.43004 | 0.75608 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.41638 | 0.74839 |
| 8 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.19071 | 0.57099 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.05182 | 0.32092 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.03590 | +0.00469 |
| 1 | best_party | 5 | paired | +0.03590 | +0.00469 |
| 1 | cost_aware | 5 | paired | +0.03590 | +0.00469 |
| 1 | diversity_selection | 5 | paired | +0.03590 | +0.00469 |
| 1 | dynamic_selection | 5 | paired | -0.04741 | -0.03798 |
| 1 | equal_weights | 5 | paired | -0.11165 | -0.10187 |
| 1 | exhaustive_selection | 5 | paired | +0.03590 | +0.00469 |
| 1 | forward_selection | 5 | paired | +0.03590 | +0.00469 |
| 1 | learned_weights | 5 | paired | +0.03590 | +0.00469 |
| 1 | stacking | 5 | paired | +0.04818 | +0.01365 |
| 1 | threshold | 5 | paired | +0.03590 | +0.00469 |
| 1 | top_k | 5 | paired | +0.03590 | +0.00469 |
| 3 | – | 5 | paired | +0.03590 | +0.00469 |
| 6 | backward_elimination | 2 | paired | -0.00891 | -0.00661 |
| 6 | best_party | 2 | paired | -0.00891 | -0.00661 |
| 6 | cost_aware | 2 | paired | -0.00891 | -0.00661 |
| 6 | diversity_selection | 2 | paired | -0.00891 | -0.00661 |
| 6 | dynamic_selection | 2 | paired | -0.05910 | -0.04185 |
| 6 | equal_weights | 2 | paired | -0.06690 | -0.02451 |
| 6 | exhaustive_selection | 2 | paired | -0.00891 | -0.00661 |
| 6 | forward_selection | 2 | paired | -0.00891 | -0.00661 |
| 6 | learned_weights | 2 | paired | -0.00891 | -0.00661 |
| 6 | stacking | 2 | paired | +0.03979 | +0.00816 |
| 6 | threshold | 2 | paired | -0.00891 | -0.00661 |
| 6 | top_k | 2 | paired | -0.00891 | -0.00661 |
| 7 | backward_elimination | 4 | paired | +0.04095 | +0.00367 |
| 7 | best_party | 4 | paired | +0.04095 | +0.00367 |
| 7 | cost_aware | 4 | paired | +0.04095 | +0.00367 |
| 7 | diversity_selection | 4 | paired | +0.04095 | +0.00367 |
| 7 | dynamic_selection | 4 | paired | -0.07523 | -0.06766 |
| 7 | equal_weights | 4 | paired | -0.10048 | -0.09171 |
| 7 | exhaustive_selection | 4 | paired | +0.04095 | +0.00367 |
| 7 | forward_selection | 4 | paired | +0.04095 | +0.00367 |
| 7 | learned_weights | 4 | paired | +0.04095 | +0.00367 |
| 7 | stacking | 4 | paired | +0.05461 | +0.01136 |
| 7 | threshold | 4 | paired | +0.04095 | +0.00367 |
| 7 | top_k | 4 | paired | +0.04095 | +0.00367 |
| 8 | – | 4 | paired | -0.18472 | -0.17373 |
| 9 | – | 2 | paired | -0.33850 | -0.42468 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.16244 | -0.19790 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09301 | -0.07270 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02265 | +0.00059 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06058 | -0.04917 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04753 | +0.01105 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.8192 | – | backward_elimination 1.1960, best_party 1.1016, cost_aware 1.0677, diversity_selection 1.0534, dynamic_selection 2.1198, equal_weights 2.1089, exhaustive_selection 1.0580, forward_selection 1.0576, learned_weights 2.1412, stacking 2.1722, threshold 1.1324, top_k 1.0846 | – | – |
| 2 | – | – | 5.5295 | 1.1869 | – | – | – |
| 3 | – | – | 0.0513 | 1.1743 | – | – | – |
| 4 | – | – | 5.4002 | 1.1594 | – | – | – |
| 5 | – | – | 5.4074 | 1.1695 | – | – | – |
| 6 | – | – | 10.3399 | – | backward_elimination 1.1099, best_party 1.0891, cost_aware 1.0510, diversity_selection 1.0332, dynamic_selection 2.4970, equal_weights 2.5428, exhaustive_selection 1.0163, forward_selection 1.0134, learned_weights 2.4197, stacking 2.4729, threshold 1.0042, top_k 0.9945 | – | – |
| 7 | – | – | 9.1783 | – | backward_elimination 1.0379, best_party 1.0600, cost_aware 0.9987, diversity_selection 1.0185, dynamic_selection 2.5036, equal_weights 2.4515, exhaustive_selection 1.0464, forward_selection 1.0295, learned_weights 2.3246, stacking 2.3196, threshold 0.9988, top_k 0.9765 | – | – |
| 8 | – | – | 0.0304 | 0.8817 | – | – | – |
| 9 | – | – | 0.0166 | 0.7752 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
