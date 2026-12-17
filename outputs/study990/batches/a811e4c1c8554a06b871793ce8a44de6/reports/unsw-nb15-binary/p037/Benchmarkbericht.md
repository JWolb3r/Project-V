# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.32782 | 0.37468 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.41216 | 0.43626 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.66749 | 0.66783 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24818 | 0.32293 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53479 | 0.53921 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67066 | 0.67106 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.53600 | 0.54031 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67397 | 0.67444 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24480 | 0.32104 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55646 | 0.55912 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.67427 | 0.67475 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.55651 | 0.55917 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65891 | 0.65908 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.24470 | 0.32097 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.65907 | 0.65924 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.60498 | 0.60536 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.29390 | -0.24712 |
| 3 | – | 9 | paired | -0.20957 | -0.18556 |
| 4 | backward_elimination | 1 | paired | -0.08606 | -0.08183 |
| 4 | best_party | 1 | paired | -0.08606 | -0.08183 |
| 4 | cost_aware | 1 | paired | -0.08606 | -0.08183 |
| 4 | diversity_selection | 1 | paired | -0.08606 | -0.08183 |
| 4 | dynamic_selection | 1 | paired | +0.04543 | +0.04569 |
| 4 | equal_weights | 1 | paired | -0.37388 | -0.29922 |
| 4 | exhaustive_selection | 1 | paired | -0.08606 | -0.08183 |
| 4 | forward_selection | 1 | paired | -0.08606 | -0.08183 |
| 4 | learned_weights | 1 | paired | -0.08728 | -0.08294 |
| 4 | stacking | 1 | paired | +0.04860 | +0.04892 |
| 4 | threshold | 1 | paired | -0.08606 | -0.08183 |
| 4 | top_k | 1 | paired | -0.08606 | -0.08183 |
| 5 | – | 1 | paired | -0.08606 | -0.08183 |
| 6 | backward_elimination | 9 | paired | -0.06523 | -0.06265 |
| 6 | best_party | 9 | paired | -0.06523 | -0.06265 |
| 6 | cost_aware | 9 | paired | -0.06523 | -0.06265 |
| 6 | diversity_selection | 9 | paired | -0.06523 | -0.06265 |
| 6 | dynamic_selection | 9 | paired | +0.05224 | +0.05262 |
| 6 | equal_weights | 9 | paired | -0.37693 | -0.30078 |
| 6 | exhaustive_selection | 9 | paired | -0.06523 | -0.06265 |
| 6 | forward_selection | 9 | paired | -0.06523 | -0.06265 |
| 6 | learned_weights | 9 | paired | -0.06528 | -0.06269 |
| 6 | stacking | 9 | paired | +0.05254 | +0.05293 |
| 6 | threshold | 9 | paired | -0.06523 | -0.06265 |
| 6 | top_k | 9 | paired | -0.06523 | -0.06265 |
| 7 | backward_elimination | 8 | paired | -0.01674 | -0.01644 |
| 7 | best_party | 8 | paired | -0.01674 | -0.01644 |
| 7 | cost_aware | 8 | paired | -0.01674 | -0.01644 |
| 7 | diversity_selection | 8 | paired | -0.01674 | -0.01644 |
| 7 | dynamic_selection | 8 | paired | +0.03719 | +0.03728 |
| 7 | equal_weights | 8 | paired | -0.37701 | -0.30083 |
| 7 | exhaustive_selection | 8 | paired | -0.01674 | -0.01644 |
| 7 | forward_selection | 8 | paired | -0.01674 | -0.01644 |
| 7 | learned_weights | 8 | paired | -0.01674 | -0.01644 |
| 7 | stacking | 8 | paired | +0.03735 | +0.03744 |
| 7 | threshold | 8 | paired | -0.01674 | -0.01644 |
| 7 | top_k | 8 | paired | -0.01674 | -0.01644 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04496 | +0.04520 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05643 | -0.05402 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.37594 | -0.30027 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.19651 | -0.17150 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04616 | +0.04643 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | -0.05601 | -0.05364 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0696 | 3.6289 | – | – | – |
| 2 | – | – | 0.0607 | 2.2856 | – | 4091904 | – |
| 3 | – | – | 0.0322 | 2.2088 | – | 4820992 | – |
| 4 | – | – | 0.7209 | – | backward_elimination 2.1502, best_party 2.0387, cost_aware 2.0733, diversity_selection 1.7326, dynamic_selection 4.0486, equal_weights 3.7547, exhaustive_selection 2.6351, forward_selection 2.0665, learned_weights 3.5146, stacking 4.7024, threshold 2.1517, top_k 2.0063 | 25124864 | – |
| 5 | – | – | 0.0390 | 2.1950 | – | 5447680 | – |
| 6 | – | – | 0.7356 | – | backward_elimination 2.3446, best_party 1.4289, cost_aware 1.9294, diversity_selection 2.6212, dynamic_selection 4.2273, equal_weights 4.3690, exhaustive_selection 2.0903, forward_selection 2.7510, learned_weights 3.9117, stacking 4.2072, threshold 2.0802, top_k 2.0786 | 25214976 | – |
| 7 | – | – | 0.9374 | – | backward_elimination 2.4360, best_party 1.9938, cost_aware 1.9962, diversity_selection 1.9260, dynamic_selection 3.8124, equal_weights 3.8742, exhaustive_selection 1.7750, forward_selection 2.1178, learned_weights 4.7146, stacking 4.0141, threshold 2.1118, top_k 2.1896 | 24150016 | – |
| 8 | – | – | 1.0474 | 3.3349 | – | – | – |
| 9 | – | – | 0.8724 | 2.6491 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
