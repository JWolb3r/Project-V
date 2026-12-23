# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61371 | 0.61391 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64502 | 0.72922 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61371 | 0.61391 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64874 | 0.72835 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65943 | 0.73519 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61371 | 0.61391 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.63530 | 0.73122 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61316 | 0.61337 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79983 | 0.84228 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.46413 | 0.47797 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79534 | 0.83770 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.80062 | 0.84267 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.79268 | 0.83619 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61316 | 0.61337 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61316 | 0.61337 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65290 | 0.65322 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.44444 | 0.45944 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65694 | 0.65736 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61316 | 0.61337 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61325 | 0.61346 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.01357 | +0.10940 |
| 1 | best_party | 9 | paired | +0.01357 | +0.10940 |
| 1 | cost_aware | 9 | paired | +0.01357 | +0.10940 |
| 1 | diversity_selection | 9 | paired | -0.00802 | -0.00790 |
| 1 | dynamic_selection | 9 | paired | +0.02329 | +0.10741 |
| 1 | equal_weights | 9 | paired | -0.00802 | -0.00790 |
| 1 | exhaustive_selection | 9 | paired | +0.01357 | +0.10940 |
| 1 | forward_selection | 9 | paired | +0.01357 | +0.10940 |
| 1 | learned_weights | 9 | paired | +0.02701 | +0.10654 |
| 1 | stacking | 9 | paired | +0.03770 | +0.11337 |
| 1 | threshold | 9 | paired | -0.00802 | -0.00790 |
| 1 | top_k | 9 | paired | +0.01357 | +0.10940 |
| 3 | – | 9 | paired | +0.01357 | +0.10940 |
| 4 | – | 8 | paired | -0.00856 | -0.00843 |
| 5 | – | 2 | paired | +0.17062 | +0.21405 |
| 6 | backward_elimination | 2 | paired | +0.17062 | +0.21405 |
| 6 | best_party | 2 | paired | +0.17062 | +0.21405 |
| 6 | cost_aware | 2 | paired | +0.17062 | +0.21405 |
| 6 | diversity_selection | 2 | paired | +0.17062 | +0.21405 |
| 6 | dynamic_selection | 2 | paired | +0.17777 | +0.22014 |
| 6 | equal_weights | 2 | paired | -0.15793 | -0.14417 |
| 6 | exhaustive_selection | 2 | paired | +0.17062 | +0.21405 |
| 6 | forward_selection | 2 | paired | +0.17062 | +0.21405 |
| 6 | learned_weights | 2 | paired | +0.17328 | +0.21556 |
| 6 | stacking | 2 | paired | +0.17856 | +0.22052 |
| 6 | threshold | 2 | paired | +0.17062 | +0.21405 |
| 6 | top_k | 2 | paired | +0.17062 | +0.21405 |
| 7 | backward_elimination | 8 | paired | -0.00846 | -0.00834 |
| 7 | best_party | 8 | paired | -0.00856 | -0.00843 |
| 7 | cost_aware | 8 | paired | -0.00856 | -0.00843 |
| 7 | diversity_selection | 8 | paired | -0.00846 | -0.00834 |
| 7 | dynamic_selection | 8 | paired | +0.03119 | +0.03142 |
| 7 | equal_weights | 8 | paired | -0.00846 | -0.00834 |
| 7 | exhaustive_selection | 8 | paired | -0.00846 | -0.00834 |
| 7 | forward_selection | 8 | paired | -0.00846 | -0.00834 |
| 7 | learned_weights | 8 | paired | -0.17728 | -0.16236 |
| 7 | stacking | 8 | paired | +0.03523 | +0.03556 |
| 7 | threshold | 8 | paired | -0.00856 | -0.00843 |
| 7 | top_k | 8 | paired | -0.00846 | -0.00834 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05854 | +0.10501 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05857 | +0.10504 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05854 | +0.10501 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05857 | +0.10504 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.08383 | +0.12315 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05138 | +0.06594 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00767 | +0.05324 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.05814 | -0.05347 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05135 | +0.06591 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05854 | +0.10501 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.07741 | +0.11965 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05857 | +0.10504 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.05857 | +0.10504 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8102 | – | backward_elimination 0.8088, best_party 0.7254, cost_aware 0.5545, diversity_selection 3.2016, dynamic_selection 3.1997, equal_weights 2.8849, exhaustive_selection 0.5596, forward_selection 0.7682, learned_weights 3.8477, stacking 3.7466, threshold 3.3317, top_k 0.7611 | 25407488 | – |
| 2 | – | – | 1.1196 | 2.9742 | – | – | – |
| 3 | – | – | 0.0329 | 1.0087 | – | 2756608 | – |
| 4 | – | – | 0.0541 | 2.2485 | – | 3567616 | – |
| 5 | – | – | 0.0402 | 0.9224 | – | 3354624 | – |
| 6 | – | – | 0.7454 | – | backward_elimination 0.8047, best_party 0.5903, cost_aware 0.6992, diversity_selection 0.5592, dynamic_selection 3.2470, equal_weights 3.9382, exhaustive_selection 0.7030, forward_selection 0.7293, learned_weights 3.3378, stacking 3.5068, threshold 0.6601, top_k 1.0319 | 23560192 | – |
| 7 | – | – | 0.8842 | – | backward_elimination 3.4435, best_party 2.3664, cost_aware 2.3564, diversity_selection 2.9725, dynamic_selection 3.8537, equal_weights 2.8624, exhaustive_selection 2.8612, forward_selection 2.9064, learned_weights 2.5362, stacking 3.0622, threshold 2.6922, top_k 3.1692 | 24686592 | – |
| 8 | – | – | 1.0848 | 3.2139 | – | – | – |
| 9 | – | – | 0.8893 | 3.3637 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
