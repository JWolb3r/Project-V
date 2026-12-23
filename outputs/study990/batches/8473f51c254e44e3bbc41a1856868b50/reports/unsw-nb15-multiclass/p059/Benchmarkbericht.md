# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24318 | 0.51631 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22667 | 0.52728 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.12369 | 0.25590 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24827 | 0.51763 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25813 | 0.64980 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 2 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 3 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.21674 | 0.48623 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.20630 | 0.51727 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.07685 | 0.21581 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22424 | 0.48537 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26206 | 0.65307 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 4 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 5 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24828 | 0.51762 |
| 6 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22054 | 0.51781 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.21346 | 0.51938 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.03804 | 0.08183 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22054 | 0.51781 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22054 | 0.51781 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22027 | 0.52152 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26064 | 0.64694 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 7 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22028 | 0.52153 |
| 8 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.22474 | 0.48542 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.03492 | -0.00811 |
| 2 | best_party | 1 | paired | +0.03492 | -0.00811 |
| 2 | cost_aware | 1 | paired | +0.03492 | -0.00811 |
| 2 | diversity_selection | 1 | paired | +0.02982 | -0.00942 |
| 2 | dynamic_selection | 1 | paired | +0.01331 | +0.00155 |
| 2 | equal_weights | 1 | paired | -0.08967 | -0.26983 |
| 2 | exhaustive_selection | 1 | paired | +0.03492 | -0.00811 |
| 2 | forward_selection | 1 | paired | +0.03492 | -0.00811 |
| 2 | learned_weights | 1 | paired | +0.03491 | -0.00810 |
| 2 | stacking | 1 | paired | +0.04477 | +0.12407 |
| 2 | threshold | 1 | paired | +0.03492 | -0.00811 |
| 2 | top_k | 1 | paired | +0.03492 | -0.00811 |
| 4 | backward_elimination | 9 | paired | +0.01345 | -0.04349 |
| 4 | best_party | 9 | paired | +0.01345 | -0.04349 |
| 4 | cost_aware | 9 | paired | +0.01345 | -0.04349 |
| 4 | diversity_selection | 9 | paired | +0.00546 | -0.04268 |
| 4 | dynamic_selection | 9 | paired | -0.00499 | -0.01164 |
| 4 | equal_weights | 9 | paired | -0.13443 | -0.31310 |
| 4 | exhaustive_selection | 9 | paired | +0.01345 | -0.04349 |
| 4 | forward_selection | 9 | paired | +0.01345 | -0.04349 |
| 4 | learned_weights | 9 | paired | +0.01295 | -0.04354 |
| 4 | stacking | 9 | paired | +0.05078 | +0.12416 |
| 4 | threshold | 9 | paired | +0.01345 | -0.04349 |
| 4 | top_k | 9 | paired | +0.01345 | -0.04349 |
| 5 | – | 1 | paired | +0.03492 | -0.00811 |
| 6 | – | 3 | paired | +0.00838 | -0.00371 |
| 7 | backward_elimination | 3 | paired | +0.00838 | -0.00371 |
| 7 | best_party | 3 | paired | +0.00838 | -0.00371 |
| 7 | cost_aware | 3 | paired | +0.00838 | -0.00371 |
| 7 | diversity_selection | 3 | paired | +0.00864 | -0.00742 |
| 7 | dynamic_selection | 3 | paired | +0.00156 | -0.00585 |
| 7 | equal_weights | 3 | paired | -0.17386 | -0.44340 |
| 7 | exhaustive_selection | 3 | paired | +0.00864 | -0.00742 |
| 7 | forward_selection | 3 | paired | +0.00864 | -0.00742 |
| 7 | learned_weights | 3 | paired | +0.00837 | -0.00371 |
| 7 | stacking | 3 | paired | +0.04874 | +0.12171 |
| 7 | threshold | 3 | paired | +0.00838 | -0.00371 |
| 7 | top_k | 3 | paired | +0.00838 | -0.00371 |
| 8 | – | 9 | paired | +0.01345 | -0.04349 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13265 | -0.34211 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01900 | -0.01967 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04809 | +0.12331 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01900 | -0.01967 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01875 | -0.01845 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01464 | -0.01984 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | -0.01844 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00329 | -0.00532 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0328 | 9.0929 | – | – | – |
| 2 | – | – | 2.5917 | – | backward_elimination 4.0824, best_party 3.2535, cost_aware 3.0943, diversity_selection 4.7875, dynamic_selection 12.9831, equal_weights 12.3567, exhaustive_selection 4.2017, forward_selection 2.7554, learned_weights 13.1604, stacking 13.6580, threshold 3.0164, top_k 2.8929 | 23949312 | – |
| 3 | – | – | 1.1819 | 7.2172 | – | – | – |
| 4 | – | – | 2.3731 | – | backward_elimination 2.9259, best_party 3.2955, cost_aware 2.5609, diversity_selection 4.8923, dynamic_selection 12.7550, equal_weights 12.8173, exhaustive_selection 2.5489, forward_selection 2.5178, learned_weights 12.6385, stacking 13.0211, threshold 2.9463, top_k 2.9267 | 25616384 | – |
| 5 | – | – | 0.0517 | 2.5305 | – | 4812800 | – |
| 6 | – | – | 0.1869 | 3.1120 | – | 3522560 | – |
| 7 | – | – | 2.3644 | – | backward_elimination 2.8026, best_party 2.4227, cost_aware 2.1021, diversity_selection 6.0889, dynamic_selection 13.1362, equal_weights 11.8281, exhaustive_selection 5.0291, forward_selection 4.3217, learned_weights 11.7196, stacking 12.5921, threshold 2.2182, top_k 2.6400 | 23728128 | – |
| 8 | – | – | 0.3201 | 3.1485 | – | 3715072 | – |
| 9 | – | – | 1.4390 | 9.5384 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
