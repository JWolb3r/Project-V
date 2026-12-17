# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19780 | 0.50091 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17839 | 0.50338 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17839 | 0.50338 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19903 | 0.52471 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17839 | 0.50338 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.22725 | 0.63864 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19990 | 0.51549 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17286 | 0.37397 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17286 | 0.37397 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19768 | 0.51708 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19800 | 0.50116 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24817 | 0.63058 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.19162 | 0.51042 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20452 | 0.51836 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20452 | 0.51836 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.18603 | 0.51576 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20455 | 0.51846 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24115 | 0.64456 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20452 | 0.51836 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.20165 | 0.52425 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.17260 | 0.33305 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.16348 | 0.35414 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.01349 | -0.02800 |
| 3 | backward_elimination | 7 | paired | -0.01200 | -0.00975 |
| 3 | best_party | 7 | paired | -0.03351 | -0.02185 |
| 3 | cost_aware | 7 | paired | -0.03351 | -0.02185 |
| 3 | diversity_selection | 7 | paired | -0.01200 | -0.00975 |
| 3 | dynamic_selection | 7 | paired | -0.01287 | -0.00052 |
| 3 | equal_weights | 7 | paired | -0.01200 | -0.00975 |
| 3 | exhaustive_selection | 7 | paired | -0.01200 | -0.00975 |
| 3 | forward_selection | 7 | paired | -0.01200 | -0.00975 |
| 3 | learned_weights | 7 | paired | -0.03351 | -0.02185 |
| 3 | stacking | 7 | paired | +0.01535 | +0.11340 |
| 3 | threshold | 7 | paired | -0.01200 | -0.00975 |
| 3 | top_k | 7 | paired | -0.01200 | -0.00975 |
| 4 | backward_elimination | 9 | paired | -0.01967 | -0.01849 |
| 4 | best_party | 9 | paired | -0.03843 | -0.15494 |
| 4 | cost_aware | 9 | paired | -0.03843 | -0.15494 |
| 4 | diversity_selection | 9 | paired | -0.01967 | -0.01849 |
| 4 | dynamic_selection | 9 | paired | -0.01360 | -0.01183 |
| 4 | equal_weights | 9 | paired | -0.01967 | -0.01849 |
| 4 | exhaustive_selection | 9 | paired | -0.01967 | -0.01849 |
| 4 | forward_selection | 9 | paired | -0.01967 | -0.01849 |
| 4 | learned_weights | 9 | paired | -0.01329 | -0.02775 |
| 4 | stacking | 9 | paired | +0.03689 | +0.10167 |
| 4 | threshold | 9 | paired | -0.01967 | -0.01849 |
| 4 | top_k | 9 | paired | -0.01967 | -0.01849 |
| 5 | backward_elimination | 1 | paired | -0.01171 | -0.00148 |
| 5 | best_party | 1 | paired | -0.00884 | -0.00737 |
| 5 | cost_aware | 1 | paired | -0.00884 | -0.00737 |
| 5 | diversity_selection | 1 | paired | -0.01171 | -0.00148 |
| 5 | dynamic_selection | 1 | paired | -0.02732 | -0.00997 |
| 5 | equal_weights | 1 | paired | -0.01171 | -0.00148 |
| 5 | exhaustive_selection | 1 | paired | -0.01171 | -0.00148 |
| 5 | forward_selection | 1 | paired | -0.01171 | -0.00148 |
| 5 | learned_weights | 1 | paired | -0.00881 | -0.00727 |
| 5 | stacking | 1 | paired | +0.02779 | +0.11883 |
| 5 | threshold | 1 | paired | -0.00884 | -0.00737 |
| 5 | top_k | 1 | paired | -0.01171 | -0.00148 |
| 6 | – | 7 | paired | -0.03930 | -0.19219 |
| 8 | – | 1 | paired | -0.04987 | -0.17159 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01793 | -0.00744 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01350 | -0.01187 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01854 | -0.01896 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02693 | -0.06139 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.02667 | +0.11130 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01446 | -0.00991 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03422 | -0.13059 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.02693 | -0.06139 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9881 | 8.8579 | – | – | – |
| 2 | – | – | 0.0742 | 5.6855 | – | 4460544 | – |
| 3 | – | – | 1.0231 | – | backward_elimination 9.9412, best_party 5.8867, cost_aware 5.8534, diversity_selection 10.8473, dynamic_selection 10.9979, equal_weights 11.0278, exhaustive_selection 11.4280, forward_selection 10.4620, learned_weights 11.5251, stacking 10.9839, threshold 10.9720, top_k 10.1478 | 22917120 | – |
| 4 | – | – | 1.4956 | – | backward_elimination 11.0660, best_party 5.7497, cost_aware 4.9815, diversity_selection 10.4793, dynamic_selection 11.0995, equal_weights 10.8376, exhaustive_selection 10.9972, forward_selection 10.8004, learned_weights 10.5361, stacking 9.8823, threshold 10.7068, top_k 11.4639 | 26255360 | – |
| 5 | – | – | 1.2097 | – | backward_elimination 10.2007, best_party 3.9246, cost_aware 5.1264, diversity_selection 11.4874, dynamic_selection 11.4346, equal_weights 9.1875, exhaustive_selection 10.5262, forward_selection 10.9861, learned_weights 9.8468, stacking 10.5434, threshold 4.8232, top_k 10.5843 | 24682496 | – |
| 6 | – | – | 0.1105 | 5.3252 | – | 4825088 | – |
| 7 | – | – | 0.9997 | 9.8938 | – | – | – |
| 8 | – | – | 0.0778 | 5.1060 | – | 5001216 | – |
| 9 | – | – | 1.0712 | 8.1224 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
