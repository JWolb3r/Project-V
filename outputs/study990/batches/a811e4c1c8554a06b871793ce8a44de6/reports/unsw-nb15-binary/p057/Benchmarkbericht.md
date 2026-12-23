# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24991 | 0.32415 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64769 | 0.64774 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24389 | 0.32048 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69635 | 0.69750 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53679 | 0.54103 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60758 | 0.60791 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24343 | 0.32020 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69567 | 0.69680 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.60554 | 0.60592 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.39998 | 0.42675 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28305 | 0.34492 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54187 | 0.54566 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24359 | 0.32030 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70105 | 0.70237 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53937 | 0.54338 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27202 | 0.33791 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28305 | 0.34492 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.37180 | -0.29765 |
| 2 | best_party | 8 | paired | -0.08493 | -0.08077 |
| 2 | cost_aware | 8 | paired | -0.08493 | -0.08077 |
| 2 | diversity_selection | 8 | paired | -0.08493 | -0.08077 |
| 2 | dynamic_selection | 8 | paired | +0.02597 | +0.02594 |
| 2 | equal_weights | 8 | paired | -0.37782 | -0.30132 |
| 2 | exhaustive_selection | 8 | paired | -0.08493 | -0.08077 |
| 2 | forward_selection | 8 | paired | -0.08493 | -0.08077 |
| 2 | learned_weights | 8 | paired | -0.08493 | -0.08077 |
| 2 | stacking | 8 | paired | +0.07463 | +0.07570 |
| 2 | threshold | 8 | paired | -0.08493 | -0.08077 |
| 2 | top_k | 8 | paired | -0.08493 | -0.08077 |
| 3 | backward_elimination | 9 | paired | -0.01619 | -0.01590 |
| 3 | best_party | 9 | paired | -0.01619 | -0.01590 |
| 3 | cost_aware | 9 | paired | -0.01619 | -0.01590 |
| 3 | diversity_selection | 9 | paired | -0.01619 | -0.01590 |
| 3 | dynamic_selection | 9 | paired | -0.01415 | -0.01391 |
| 3 | equal_weights | 9 | paired | -0.37830 | -0.30161 |
| 3 | exhaustive_selection | 9 | paired | -0.01619 | -0.01590 |
| 3 | forward_selection | 9 | paired | -0.01619 | -0.01590 |
| 3 | learned_weights | 9 | paired | -0.01619 | -0.01590 |
| 3 | stacking | 9 | paired | +0.07394 | +0.07499 |
| 3 | threshold | 9 | paired | -0.01619 | -0.01590 |
| 3 | top_k | 9 | paired | -0.01619 | -0.01590 |
| 4 | – | 8 | paired | -0.22174 | -0.19505 |
| 5 | backward_elimination | 1 | paired | -0.33901 | -0.27722 |
| 5 | best_party | 1 | paired | -0.08270 | -0.07877 |
| 5 | cost_aware | 1 | paired | -0.08270 | -0.07877 |
| 5 | diversity_selection | 1 | paired | -0.08270 | -0.07877 |
| 5 | dynamic_selection | 1 | paired | -0.08019 | -0.07648 |
| 5 | equal_weights | 1 | paired | -0.37847 | -0.30184 |
| 5 | exhaustive_selection | 1 | paired | -0.08270 | -0.07877 |
| 5 | forward_selection | 1 | paired | -0.08270 | -0.07877 |
| 5 | learned_weights | 1 | paired | -0.08270 | -0.07877 |
| 5 | stacking | 1 | paired | +0.07899 | +0.08023 |
| 5 | threshold | 1 | paired | -0.08270 | -0.07877 |
| 5 | top_k | 1 | paired | -0.08270 | -0.07877 |
| 6 | – | 9 | paired | -0.34971 | -0.28391 |
| 7 | – | 1 | paired | -0.33901 | -0.27722 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.30349 | -0.25206 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02279 | -0.02148 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.37820 | -0.30159 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.07585 | +0.07697 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.24233 | -0.19692 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.06127 | -0.05848 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8445 | 3.1993 | – | – | – |
| 2 | – | – | 1.2859 | – | backward_elimination 3.7414, best_party 1.2348, cost_aware 1.3519, diversity_selection 1.1981, dynamic_selection 7.6633, equal_weights 6.9830, exhaustive_selection 1.4085, forward_selection 1.5670, learned_weights 7.2294, stacking 7.2547, threshold 1.9904, top_k 1.4839 | 24567808 | – |
| 3 | – | – | 1.6465 | – | backward_elimination 1.3319, best_party 1.6109, cost_aware 1.3400, diversity_selection 1.4612, dynamic_selection 6.5886, equal_weights 6.3056, exhaustive_selection 1.1900, forward_selection 1.4592, learned_weights 8.6551, stacking 6.4331, threshold 2.0231, top_k 1.4152 | 26173440 | – |
| 4 | – | – | 0.0711 | 1.9671 | – | 4939776 | – |
| 5 | – | – | 1.5654 | – | backward_elimination 1.4906, best_party 1.3579, cost_aware 1.3305, diversity_selection 1.2721, dynamic_selection 7.7663, equal_weights 6.8916, exhaustive_selection 1.3999, forward_selection 1.4035, learned_weights 6.8822, stacking 6.1547, threshold 1.2472, top_k 1.4301 | 25952256 | – |
| 6 | – | – | 0.0549 | 1.4620 | – | 3928064 | – |
| 7 | – | – | 0.0479 | 1.5797 | – | 3096576 | – |
| 8 | – | – | 1.3670 | 3.5458 | – | – | – |
| 9 | – | – | 0.9503 | 3.2611 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
