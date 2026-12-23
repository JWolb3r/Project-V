# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.52300 | 0.99019 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54678 | 0.98190 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58655 | 0.98996 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 2 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58682 | 0.98999 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56676 | 0.99038 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57315 | 0.98808 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57355 | 0.98815 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56490 | 0.98773 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55217 | 0.98418 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54673 | 0.98188 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 5 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55377 | 0.98439 |
| 6 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.50073 | 0.96947 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.03308 | +0.00906 |
| 2 | backward_elimination | 9 | paired | +0.04634 | +0.01090 |
| 2 | best_party | 9 | paired | +0.04634 | +0.01090 |
| 2 | cost_aware | 9 | paired | +0.04634 | +0.01090 |
| 2 | diversity_selection | 9 | paired | +0.04634 | +0.01090 |
| 2 | dynamic_selection | 9 | paired | -0.01748 | +0.01110 |
| 2 | equal_weights | 9 | paired | +0.00630 | +0.00281 |
| 2 | exhaustive_selection | 9 | paired | +0.04634 | +0.01090 |
| 2 | forward_selection | 9 | paired | +0.04634 | +0.01090 |
| 2 | learned_weights | 9 | paired | +0.04608 | +0.01087 |
| 2 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 9 | paired | +0.04634 | +0.01090 |
| 2 | top_k | 9 | paired | +0.04634 | +0.01090 |
| 3 | backward_elimination | 6 | paired | +0.03308 | +0.00906 |
| 3 | best_party | 6 | paired | +0.03308 | +0.00906 |
| 3 | cost_aware | 6 | paired | +0.03308 | +0.00906 |
| 3 | diversity_selection | 6 | paired | +0.03308 | +0.00906 |
| 3 | dynamic_selection | 6 | paired | +0.02629 | +0.01129 |
| 3 | equal_weights | 6 | paired | +0.00625 | +0.00279 |
| 3 | exhaustive_selection | 6 | paired | +0.03308 | +0.00906 |
| 3 | forward_selection | 6 | paired | +0.03308 | +0.00906 |
| 3 | learned_weights | 6 | paired | +0.03268 | +0.00899 |
| 3 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 6 | paired | +0.00625 | +0.00279 |
| 3 | top_k | 6 | paired | +0.03308 | +0.00906 |
| 4 | backward_elimination | 7 | paired | +0.01330 | +0.00530 |
| 4 | best_party | 7 | paired | +0.01330 | +0.00530 |
| 4 | cost_aware | 7 | paired | +0.01330 | +0.00530 |
| 4 | diversity_selection | 7 | paired | +0.01330 | +0.00530 |
| 4 | dynamic_selection | 7 | paired | +0.02442 | +0.00864 |
| 4 | equal_weights | 7 | paired | +0.00625 | +0.00279 |
| 4 | exhaustive_selection | 7 | paired | +0.01330 | +0.00530 |
| 4 | forward_selection | 7 | paired | +0.01330 | +0.00530 |
| 4 | learned_weights | 7 | paired | +0.01169 | +0.00509 |
| 4 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 7 | paired | +0.00625 | +0.00279 |
| 4 | top_k | 7 | paired | +0.01330 | +0.00530 |
| 5 | – | 7 | paired | +0.01330 | +0.00530 |
| 8 | – | 9 | paired | -0.03975 | -0.00962 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03015 | +0.00832 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00221 | +0.00158 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00627 | +0.00280 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01961 | +0.00549 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01107 | +0.01034 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03090 | +0.00842 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0539 | 0.2344 | – | 7634944 | – |
| 2 | – | – | 0.7808 | – | backward_elimination 0.1006, best_party 0.0958, cost_aware 0.1347, diversity_selection 0.1380, dynamic_selection 0.2720, equal_weights 0.3031, exhaustive_selection 0.1327, forward_selection 0.1334, learned_weights 0.2842, stacking 0.2657, threshold 0.1116, top_k 0.1323 | 10924032 | – |
| 3 | – | – | 0.7318 | – | backward_elimination 0.1049, best_party 0.1315, cost_aware 0.1242, diversity_selection 0.1262, dynamic_selection 0.2768, equal_weights 0.2579, exhaustive_selection 0.1533, forward_selection 0.1358, learned_weights 0.2672, stacking 0.2807, threshold 0.2292, top_k 0.1078 | 9793536 | – |
| 4 | – | – | 0.6532 | – | backward_elimination 0.1207, best_party 0.1302, cost_aware 0.1097, diversity_selection 0.0992, dynamic_selection 0.2662, equal_weights 0.2427, exhaustive_selection 0.1216, forward_selection 0.1371, learned_weights 0.2150, stacking 0.2443, threshold 0.2016, top_k 0.1353 | 10747904 | – |
| 5 | – | – | 0.0400 | 0.2416 | – | 8208384 | – |
| 6 | – | – | 0.6706 | 0.2582 | – | – | – |
| 7 | – | – | 0.6838 | 0.2396 | – | – | – |
| 8 | – | – | 0.0505 | 0.3178 | – | 12492800 | – |
| 9 | – | – | 0.7894 | 0.2855 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
