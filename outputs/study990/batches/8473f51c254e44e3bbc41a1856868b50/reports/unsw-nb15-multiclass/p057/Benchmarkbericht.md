# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.14532 | 0.31629 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.13343 | 0.29463 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16325 | 0.41573 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16942 | 0.41284 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16942 | 0.41284 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.17989 | 0.39830 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19210 | 0.51954 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16325 | 0.41573 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18713 | 0.50170 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18713 | 0.50170 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.17233 | 0.46611 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27170 | 0.65286 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18713 | 0.50170 |
| 5 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18713 | 0.50170 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18981 | 0.48159 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18981 | 0.48159 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18869 | 0.51053 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16258 | 0.39382 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.17912 | 0.42789 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.25292 | 0.63573 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19008 | 0.49605 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.04511 | 0.05674 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19124 | 0.49927 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18960 | 0.49756 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18960 | 0.49756 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19124 | 0.49927 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19491 | 0.51189 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.16892 | 0.43183 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19124 | 0.49927 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.19124 | 0.49927 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18970 | 0.49762 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.27736 | 0.64570 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18960 | 0.49756 |
| 8 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.18960 | 0.49756 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.06804 | -0.20944 |
| 3 | – | 4 | paired | -0.07847 | -0.23061 |
| 5 | backward_elimination | 9 | paired | -0.04804 | -0.11318 |
| 5 | best_party | 9 | paired | -0.04187 | -0.11608 |
| 5 | cost_aware | 9 | paired | -0.04187 | -0.11608 |
| 5 | diversity_selection | 9 | paired | -0.03140 | -0.13061 |
| 5 | dynamic_selection | 9 | paired | -0.01919 | -0.00938 |
| 5 | equal_weights | 9 | paired | -0.04804 | -0.11318 |
| 5 | exhaustive_selection | 9 | paired | -0.02415 | -0.02721 |
| 5 | forward_selection | 9 | paired | -0.02415 | -0.02721 |
| 5 | learned_weights | 9 | paired | -0.03896 | -0.06280 |
| 5 | stacking | 9 | paired | +0.06041 | +0.12395 |
| 5 | threshold | 9 | paired | -0.02415 | -0.02721 |
| 5 | top_k | 9 | paired | -0.02415 | -0.02721 |
| 6 | backward_elimination | 1 | paired | -0.02328 | -0.02968 |
| 6 | best_party | 1 | paired | -0.02355 | -0.04414 |
| 6 | cost_aware | 1 | paired | -0.02355 | -0.04414 |
| 6 | diversity_selection | 1 | paired | -0.02328 | -0.02968 |
| 6 | dynamic_selection | 1 | paired | -0.02467 | -0.01520 |
| 6 | equal_weights | 1 | paired | -0.05078 | -0.13191 |
| 6 | exhaustive_selection | 1 | paired | -0.02328 | -0.02968 |
| 6 | forward_selection | 1 | paired | -0.02328 | -0.02968 |
| 6 | learned_weights | 1 | paired | -0.03424 | -0.09784 |
| 6 | stacking | 1 | paired | +0.03956 | +0.11000 |
| 6 | threshold | 1 | paired | -0.02328 | -0.02968 |
| 6 | top_k | 1 | paired | -0.02328 | -0.02968 |
| 7 | – | 9 | paired | -0.16618 | -0.47217 |
| 8 | backward_elimination | 4 | paired | -0.02065 | -0.02596 |
| 8 | best_party | 4 | paired | -0.02230 | -0.02768 |
| 8 | cost_aware | 4 | paired | -0.02230 | -0.02768 |
| 8 | diversity_selection | 4 | paired | -0.02065 | -0.02596 |
| 8 | dynamic_selection | 4 | paired | -0.01699 | -0.01334 |
| 8 | equal_weights | 4 | paired | -0.04298 | -0.09341 |
| 8 | exhaustive_selection | 4 | paired | -0.02065 | -0.02596 |
| 8 | forward_selection | 4 | paired | -0.02065 | -0.02596 |
| 8 | learned_weights | 4 | paired | -0.02220 | -0.02761 |
| 8 | stacking | 4 | paired | +0.06546 | +0.12047 |
| 8 | threshold | 4 | paired | -0.02230 | -0.02768 |
| 8 | top_k | 4 | paired | -0.02230 | -0.02768 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02325 | -0.02819 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02270 | -0.02762 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02924 | -0.06263 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02325 | -0.02819 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02270 | -0.02762 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02028 | -0.01264 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03180 | -0.06275 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10423 | -0.30407 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02511 | -0.06208 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.02924 | -0.06263 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04727 | -0.11283 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.05514 | +0.11814 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03066 | -0.05627 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4754 | 8.0876 | – | – | – |
| 2 | – | – | 0.1155 | 2.4327 | – | 4640768 | – |
| 3 | – | – | 0.0565 | 3.1947 | – | 4493312 | – |
| 4 | – | – | 1.2204 | 7.8601 | – | – | – |
| 5 | – | – | 3.2975 | – | backward_elimination 14.0023, best_party 2.8508, cost_aware 2.5303, diversity_selection 5.9969, dynamic_selection 15.1033, equal_weights 14.3793, exhaustive_selection 5.5423, forward_selection 5.0052, learned_weights 13.2563, stacking 12.5945, threshold 5.1603, top_k 5.2963 | 25960448 | – |
| 6 | – | – | 2.3171 | – | backward_elimination 5.7350, best_party 2.7696, cost_aware 2.6699, diversity_selection 5.3721, dynamic_selection 11.6965, equal_weights 15.1816, exhaustive_selection 4.9591, forward_selection 4.8825, learned_weights 13.0236, stacking 13.8297, threshold 5.9137, top_k 4.5882 | 24662016 | – |
| 7 | – | – | 0.1482 | 2.6686 | – | 3084288 | – |
| 8 | – | – | 2.5426 | – | backward_elimination 5.5048, best_party 2.6681, cost_aware 2.8370, diversity_selection 5.2759, dynamic_selection 11.9706, equal_weights 13.6221, exhaustive_selection 6.1440, forward_selection 4.2022, learned_weights 14.0716, stacking 13.4081, threshold 2.6575, top_k 2.8281 | 21876736 | – |
| 9 | – | – | 0.9900 | 8.5805 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
