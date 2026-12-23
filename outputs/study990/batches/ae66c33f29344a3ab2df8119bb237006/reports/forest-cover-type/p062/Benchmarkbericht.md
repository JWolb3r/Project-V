# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.64943 | 0.78233 |
| 2 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59202 | 0.75981 |
| 2 | forest-cover-type | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54147 | 0.75766 |
| 2 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.71593 | 0.77666 |
| 2 | forest-cover-type | random_forest | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 2 | forest-cover-type | random_forest | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.64956 | 0.78485 |
| 4 | forest-cover-type | random_forest | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57768 | 0.74567 |
| 5 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53319 | 0.71673 |
| 5 | forest-cover-type | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63434 | 0.76170 |
| 5 | forest-cover-type | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53875 | 0.71997 |
| 5 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.74152 | 0.78563 |
| 5 | forest-cover-type | random_forest | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 5 | forest-cover-type | random_forest | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57163 | 0.76435 |
| 6 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55317 | 0.68294 |
| 6 | forest-cover-type | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55317 | 0.68294 |
| 6 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63547 | 0.76732 |
| 6 | forest-cover-type | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50987 | 0.73124 |
| 6 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.73555 | 0.77834 |
| 6 | forest-cover-type | random_forest | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 6 | forest-cover-type | random_forest | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55486 | 0.75995 |
| 7 | forest-cover-type | random_forest | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55317 | 0.68294 |
| 8 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65320 | 0.77863 |
| 9 | forest-cover-type | random_forest | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.53319 | 0.71673 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.07188 | -0.03918 |
| 2 | best_party | 3 | paired | -0.07188 | -0.03918 |
| 2 | cost_aware | 3 | paired | -0.07188 | -0.03918 |
| 2 | diversity_selection | 3 | paired | -0.07188 | -0.03918 |
| 2 | dynamic_selection | 3 | paired | -0.05754 | -0.02504 |
| 2 | equal_weights | 3 | paired | -0.10809 | -0.02719 |
| 2 | exhaustive_selection | 3 | paired | -0.07188 | -0.03918 |
| 2 | forward_selection | 3 | paired | -0.07188 | -0.03918 |
| 2 | learned_weights | 3 | paired | -0.07188 | -0.03918 |
| 2 | stacking | 3 | paired | +0.06637 | -0.00819 |
| 2 | threshold | 3 | paired | -0.07188 | -0.03918 |
| 2 | top_k | 3 | paired | -0.07188 | -0.03918 |
| 4 | – | 3 | paired | -0.07188 | -0.03918 |
| 5 | backward_elimination | 8 | paired | -0.08158 | -0.01428 |
| 5 | best_party | 8 | paired | -0.12001 | -0.06190 |
| 5 | cost_aware | 8 | paired | -0.08158 | -0.01428 |
| 5 | diversity_selection | 8 | paired | -0.08158 | -0.01428 |
| 5 | dynamic_selection | 8 | paired | -0.01886 | -0.01693 |
| 5 | equal_weights | 8 | paired | -0.08158 | -0.01428 |
| 5 | exhaustive_selection | 8 | paired | -0.08158 | -0.01428 |
| 5 | forward_selection | 8 | paired | -0.08158 | -0.01428 |
| 5 | learned_weights | 8 | paired | -0.11445 | -0.05866 |
| 5 | stacking | 8 | paired | +0.08832 | +0.00700 |
| 5 | threshold | 8 | paired | -0.08158 | -0.01428 |
| 5 | top_k | 8 | paired | -0.08158 | -0.01428 |
| 6 | backward_elimination | 1 | paired | -0.09457 | -0.02238 |
| 6 | best_party | 1 | paired | -0.09625 | -0.09939 |
| 6 | cost_aware | 1 | paired | -0.09625 | -0.09939 |
| 6 | diversity_selection | 1 | paired | -0.09457 | -0.02238 |
| 6 | dynamic_selection | 1 | paired | -0.01396 | -0.01501 |
| 6 | equal_weights | 1 | paired | -0.09457 | -0.02238 |
| 6 | exhaustive_selection | 1 | paired | -0.09457 | -0.02238 |
| 6 | forward_selection | 1 | paired | -0.09457 | -0.02238 |
| 6 | learned_weights | 1 | paired | -0.13956 | -0.05109 |
| 6 | stacking | 1 | paired | +0.08612 | -0.00398 |
| 6 | threshold | 1 | paired | -0.09457 | -0.02238 |
| 6 | top_k | 1 | paired | -0.09457 | -0.02238 |
| 7 | – | 1 | paired | -0.09625 | -0.09939 |
| 9 | – | 8 | paired | -0.12001 | -0.06190 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08324 | -0.05095 |
| random_forest | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09605 | -0.06682 |
| random_forest | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08027 | -0.00173 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10863 | -0.04964 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09475 | -0.02128 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09605 | -0.06682 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03012 | -0.01899 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08267 | -0.02528 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 58.6456 | 2.7368 | – | – | – |
| 2 | – | – | 84.8013 | – | backward_elimination 1.7657, best_party 1.7577, cost_aware 1.8167, diversity_selection 1.6445, dynamic_selection 3.4503, equal_weights 3.8371, exhaustive_selection 1.6739, forward_selection 1.8399, learned_weights 2.9849, stacking 3.4879, threshold 1.5777, top_k 1.6452 | 19599360 | – |
| 3 | – | – | 59.0709 | 2.5499 | – | – | – |
| 4 | – | – | 0.3559 | 1.8876 | – | 20709376 | – |
| 5 | – | – | 102.1807 | – | backward_elimination 3.3543, best_party 1.9387, cost_aware 3.0769, diversity_selection 4.1237, dynamic_selection 4.3408, equal_weights 3.8209, exhaustive_selection 3.9280, forward_selection 3.4487, learned_weights 3.6387, stacking 3.5447, threshold 3.7838, top_k 4.2210 | 19902464 | – |
| 6 | – | – | 88.4864 | – | backward_elimination 3.6099, best_party 1.8198, cost_aware 1.7277, diversity_selection 3.3660, dynamic_selection 3.3822, equal_weights 3.3416, exhaustive_selection 3.1108, forward_selection 3.1045, learned_weights 3.0763, stacking 3.2118, threshold 3.3904, top_k 2.9955 | 18366464 | – |
| 7 | – | – | 0.5911 | 2.3896 | – | 13418496 | – |
| 8 | – | – | 64.9177 | 2.6361 | – | – | – |
| 9 | – | – | 0.5217 | 2.5423 | – | 18780160 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
