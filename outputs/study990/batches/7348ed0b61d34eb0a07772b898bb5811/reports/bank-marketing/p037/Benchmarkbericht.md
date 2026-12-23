# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60936 | 0.79830 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58652 | 0.87383 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62854 | 0.85668 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55932 | 0.88466 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65437 | 0.85525 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.63687 | 0.86995 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56407 | 0.88566 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64195 | 0.87394 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56174 | 0.88588 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.62117 | 0.87725 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.61225 | 0.81289 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.56568 | 0.88345 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.64662 | 0.87570 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55909 | 0.88510 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.58079 | 0.80858 |
| 9 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60936 | 0.79830 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 2 | best_party | 4 | paired | -0.03899 | -0.03959 |
| 2 | cost_aware | 4 | paired | +0.00602 | +0.01736 |
| 2 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | dynamic_selection | 4 | paired | -0.06183 | +0.03594 |
| 2 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 2 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | learned_weights | 4 | paired | -0.01981 | +0.01880 |
| 2 | stacking | 4 | paired | -0.08903 | +0.04678 |
| 2 | threshold | 4 | paired | +0.00602 | +0.01736 |
| 2 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 3 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 3 | best_party | 1 | paired | -0.02006 | +0.02566 |
| 3 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 3 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | dynamic_selection | 1 | paired | -0.09286 | +0.04136 |
| 3 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 3 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | learned_weights | 1 | paired | -0.01498 | +0.02964 |
| 3 | stacking | 1 | paired | -0.09519 | +0.04158 |
| 3 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 3 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 5 | – | 7 | paired | -0.04161 | +0.02897 |
| 6 | backward_elimination | 7 | paired | +0.00454 | +0.01526 |
| 6 | best_party | 7 | paired | -0.05053 | -0.03539 |
| 6 | cost_aware | 7 | paired | +0.00454 | +0.01526 |
| 6 | diversity_selection | 7 | paired | +0.00454 | +0.01526 |
| 6 | dynamic_selection | 7 | paired | -0.09710 | +0.03517 |
| 6 | equal_weights | 7 | paired | +0.00454 | +0.01526 |
| 6 | exhaustive_selection | 7 | paired | +0.00454 | +0.01526 |
| 6 | forward_selection | 7 | paired | +0.00454 | +0.01526 |
| 6 | learned_weights | 7 | paired | -0.01616 | +0.02742 |
| 6 | stacking | 7 | paired | -0.10369 | +0.03682 |
| 6 | threshold | 7 | paired | +0.00454 | +0.01526 |
| 6 | top_k | 7 | paired | +0.00454 | +0.01526 |
| 8 | – | 1 | paired | -0.07614 | -0.03572 |
| 9 | – | 4 | paired | -0.03899 | -0.03959 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05225 | -0.01544 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.01699 | +0.02529 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.09597 | +0.04173 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.03652 | -0.01644 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.08393 | +0.03749 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00510 | +0.01592 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2403 | 0.0807 | – | – | – |
| 2 | – | – | 0.1851 | – | backward_elimination 0.1172, best_party 0.1053, cost_aware 0.1188, diversity_selection 0.0968, dynamic_selection 0.1209, equal_weights 0.1089, exhaustive_selection 0.1113, forward_selection 0.1055, learned_weights 0.1003, stacking 0.0906, threshold 0.0941, top_k 0.1087 | 6299648 | – |
| 3 | – | – | 0.2104 | – | backward_elimination 0.1175, best_party 0.0613, cost_aware 0.1254, diversity_selection 0.1212, dynamic_selection 0.1246, equal_weights 0.1176, exhaustive_selection 0.1133, forward_selection 0.1137, learned_weights 0.1146, stacking 0.0870, threshold 0.1450, top_k 0.1017 | 6664192 | – |
| 4 | – | – | 0.2330 | 0.1235 | – | – | – |
| 5 | – | – | 0.0248 | 0.0625 | – | 53248 | – |
| 6 | – | – | 0.1863 | – | backward_elimination 0.1414, best_party 0.0511, cost_aware 0.1070, diversity_selection 0.1093, dynamic_selection 0.0795, equal_weights 0.0830, exhaustive_selection 0.1008, forward_selection 0.0954, learned_weights 0.0908, stacking 0.1079, threshold 0.1074, top_k 0.1088 | 5525504 | – |
| 7 | – | – | 0.2845 | 0.0819 | – | – | – |
| 8 | – | – | 0.0242 | 0.0654 | – | 180224 | – |
| 9 | – | – | 0.0271 | 0.0778 | – | 843776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
