# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.80463 | 0.98638 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82732 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83180 | 0.98750 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82618 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82732 | 0.98738 |
| 1 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82389 | 0.98719 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.79801 | 0.98594 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82387 | 0.98725 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82330 | 0.98719 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83402 | 0.98762 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82387 | 0.98725 |
| 5 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82334 | 0.98706 |
| 6 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.84083 | 0.98775 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81748 | 0.98687 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.81748 | 0.98687 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.82152 | 0.98719 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83784 | 0.98781 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83722 | 0.98769 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 7 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83737 | 0.98787 |
| 8 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 9 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.83926 | 0.98769 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | -0.00631 | -0.00069 |
| 1 | best_party | 4 | paired | -0.00631 | -0.00069 |
| 1 | cost_aware | 4 | paired | -0.00631 | -0.00069 |
| 1 | diversity_selection | 4 | paired | -0.00631 | -0.00069 |
| 1 | dynamic_selection | 4 | paired | -0.04094 | -0.00200 |
| 1 | equal_weights | 4 | paired | -0.01825 | -0.00100 |
| 1 | exhaustive_selection | 4 | paired | -0.00631 | -0.00069 |
| 1 | forward_selection | 4 | paired | -0.00631 | -0.00069 |
| 1 | learned_weights | 4 | paired | -0.01377 | -0.00087 |
| 1 | stacking | 4 | paired | -0.01939 | -0.00100 |
| 1 | threshold | 4 | paired | -0.01825 | -0.00100 |
| 1 | top_k | 4 | paired | -0.00631 | -0.00069 |
| 3 | – | 2 | paired | -0.02414 | -0.00150 |
| 5 | backward_elimination | 2 | paired | -0.02469 | -0.00163 |
| 5 | best_party | 2 | paired | -0.02469 | -0.00163 |
| 5 | cost_aware | 2 | paired | -0.02469 | -0.00163 |
| 5 | diversity_selection | 2 | paired | -0.02469 | -0.00163 |
| 5 | dynamic_selection | 2 | paired | -0.05002 | -0.00275 |
| 5 | equal_weights | 2 | paired | -0.02415 | -0.00144 |
| 5 | exhaustive_selection | 2 | paired | -0.02469 | -0.00163 |
| 5 | forward_selection | 2 | paired | -0.02469 | -0.00163 |
| 5 | learned_weights | 2 | paired | -0.02472 | -0.00150 |
| 5 | stacking | 2 | paired | -0.01401 | -0.00106 |
| 5 | threshold | 2 | paired | -0.02415 | -0.00144 |
| 5 | top_k | 2 | paired | -0.02469 | -0.00163 |
| 6 | – | 8 | paired | +0.00003 | -0.00044 |
| 7 | backward_elimination | 8 | paired | -0.00342 | -0.00031 |
| 7 | best_party | 8 | paired | -0.02331 | -0.00131 |
| 7 | cost_aware | 8 | paired | -0.02331 | -0.00131 |
| 7 | diversity_selection | 8 | paired | -0.00342 | -0.00031 |
| 7 | dynamic_selection | 8 | paired | -0.01927 | -0.00100 |
| 7 | equal_weights | 8 | paired | -0.00342 | -0.00031 |
| 7 | exhaustive_selection | 8 | paired | -0.00342 | -0.00031 |
| 7 | forward_selection | 8 | paired | -0.00342 | -0.00031 |
| 7 | learned_weights | 8 | paired | -0.00295 | -0.00038 |
| 7 | stacking | 8 | paired | -0.00357 | -0.00050 |
| 7 | threshold | 8 | paired | -0.00342 | -0.00031 |
| 7 | top_k | 8 | paired | -0.00342 | -0.00031 |
| 9 | – | 4 | paired | -0.00631 | -0.00069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03674 | -0.00192 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01014 | -0.00087 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01810 | -0.00121 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01527 | -0.00092 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01527 | -0.00092 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01147 | -0.00088 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01382 | -0.00092 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01232 | -0.00085 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01810 | -0.00121 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.3363 | – | backward_elimination 0.0291, best_party 0.0281, cost_aware 0.0449, diversity_selection 0.0284, dynamic_selection 0.0572, equal_weights 0.0581, exhaustive_selection 0.0288, forward_selection 0.0290, learned_weights 0.0555, stacking 0.0554, threshold 0.0563, top_k 0.0278 | – | – |
| 2 | – | – | 37.8457 | 0.0632 | – | – | – |
| 3 | – | – | 0.0254 | 0.0367 | – | – | – |
| 4 | – | – | 40.8715 | 0.0792 | – | – | – |
| 5 | – | – | 8.6874 | – | backward_elimination 0.0290, best_party 0.0285, cost_aware 0.0281, diversity_selection 0.0283, dynamic_selection 0.0563, equal_weights 0.0549, exhaustive_selection 0.0288, forward_selection 0.0298, learned_weights 0.0555, stacking 0.0680, threshold 0.0534, top_k 0.0274 | – | – |
| 6 | – | – | 0.0098 | 0.0484 | – | – | – |
| 7 | – | – | 7.3489 | – | backward_elimination 0.0546, best_party 0.0285, cost_aware 0.0273, diversity_selection 0.0549, dynamic_selection 0.0557, equal_weights 0.0695, exhaustive_selection 0.0546, forward_selection 0.0539, learned_weights 0.0561, stacking 0.0553, threshold 0.0543, top_k 0.0539 | – | – |
| 8 | – | – | 38.6569 | 0.0646 | – | – | – |
| 9 | – | – | 0.0086 | 0.0360 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
