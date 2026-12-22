# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49443 | 0.66686 |
| 2 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56414 | 0.72018 |
| 2 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54634 | 0.71081 |
| 2 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49900 | 0.67259 |
| 2 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66257 | 0.75000 |
| 2 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49443 | 0.66686 |
| 2 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55145 | 0.71218 |
| 3 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 3 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48993 | 0.66467 |
| 3 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.53520 | 0.70338 |
| 3 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 3 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56167 | 0.71921 |
| 3 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 3 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 3 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 3 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49588 | 0.67154 |
| 3 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65529 | 0.74887 |
| 3 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48993 | 0.66467 |
| 3 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48993 | 0.66467 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 6 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49726 | 0.66532 |
| 6 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 6 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 6 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56261 | 0.72027 |
| 6 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54968 | 0.71420 |
| 6 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 6 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 6 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50329 | 0.67162 |
| 6 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65405 | 0.75283 |
| 6 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49726 | 0.66532 |
| 6 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49726 | 0.66532 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49443 | 0.66686 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.11940 | -0.04533 |
| 2 | best_party | 5 | paired | -0.17642 | -0.09066 |
| 2 | cost_aware | 5 | paired | -0.11940 | -0.04533 |
| 2 | diversity_selection | 5 | paired | -0.11940 | -0.04533 |
| 2 | dynamic_selection | 5 | paired | -0.10671 | -0.03733 |
| 2 | equal_weights | 5 | paired | -0.12451 | -0.04670 |
| 2 | exhaustive_selection | 5 | paired | -0.11940 | -0.04533 |
| 2 | forward_selection | 5 | paired | -0.11940 | -0.04533 |
| 2 | learned_weights | 5 | paired | -0.17186 | -0.08492 |
| 2 | stacking | 5 | paired | -0.00829 | -0.00751 |
| 2 | threshold | 5 | paired | -0.17642 | -0.09066 |
| 2 | top_k | 5 | paired | -0.11940 | -0.04533 |
| 3 | backward_elimination | 1 | paired | -0.11697 | -0.04064 |
| 3 | best_party | 1 | paired | -0.17435 | -0.08751 |
| 3 | cost_aware | 1 | paired | -0.12908 | -0.04880 |
| 3 | diversity_selection | 1 | paired | -0.11697 | -0.04064 |
| 3 | dynamic_selection | 1 | paired | -0.10262 | -0.03297 |
| 3 | equal_weights | 1 | paired | -0.11697 | -0.04064 |
| 3 | exhaustive_selection | 1 | paired | -0.11697 | -0.04064 |
| 3 | forward_selection | 1 | paired | -0.11697 | -0.04064 |
| 3 | learned_weights | 1 | paired | -0.16840 | -0.08064 |
| 3 | stacking | 1 | paired | -0.00899 | -0.00331 |
| 3 | threshold | 1 | paired | -0.17435 | -0.08751 |
| 3 | top_k | 1 | paired | -0.11697 | -0.04064 |
| 4 | – | 1 | paired | -0.17435 | -0.08751 |
| 6 | backward_elimination | 8 | paired | -0.11354 | -0.05406 |
| 6 | best_party | 8 | paired | -0.16505 | -0.08937 |
| 6 | cost_aware | 8 | paired | -0.11354 | -0.05406 |
| 6 | diversity_selection | 8 | paired | -0.11354 | -0.05406 |
| 6 | dynamic_selection | 8 | paired | -0.09971 | -0.03442 |
| 6 | equal_weights | 8 | paired | -0.11264 | -0.04048 |
| 6 | exhaustive_selection | 8 | paired | -0.11354 | -0.05406 |
| 6 | forward_selection | 8 | paired | -0.11354 | -0.05406 |
| 6 | learned_weights | 8 | paired | -0.15902 | -0.08306 |
| 6 | stacking | 8 | paired | -0.00826 | -0.00186 |
| 6 | threshold | 8 | paired | -0.16505 | -0.08937 |
| 6 | top_k | 8 | paired | -0.11354 | -0.05406 |
| 7 | – | 8 | paired | -0.16505 | -0.08937 |
| 9 | – | 5 | paired | -0.17642 | -0.09066 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10301 | -0.03491 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.16643 | -0.08288 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12067 | -0.04940 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11804 | -0.04261 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00851 | -0.00423 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0639 | 0.0441 | – | – | – |
| 2 | – | – | 7.4133 | – | backward_elimination 0.0337, best_party 0.0163, cost_aware 0.0319, diversity_selection 0.0313, dynamic_selection 0.0485, equal_weights 0.0464, exhaustive_selection 0.0319, forward_selection 0.0338, learned_weights 0.0483, stacking 0.0490, threshold 0.0177, top_k 0.0329 | – | – |
| 3 | – | – | 7.8268 | – | backward_elimination 0.0491, best_party 0.0171, cost_aware 0.0332, diversity_selection 0.0475, dynamic_selection 0.0494, equal_weights 0.0495, exhaustive_selection 0.0485, forward_selection 0.0478, learned_weights 0.0484, stacking 0.0496, threshold 0.0169, top_k 0.0480 | – | – |
| 4 | – | – | 0.0060 | 0.0280 | – | – | – |
| 5 | – | – | 11.6723 | 0.0419 | – | – | – |
| 6 | – | – | 7.4084 | – | backward_elimination 0.0323, best_party 0.0168, cost_aware 0.0328, diversity_selection 0.0330, dynamic_selection 0.0495, equal_weights 0.0464, exhaustive_selection 0.0319, forward_selection 0.0318, learned_weights 0.0470, stacking 0.0478, threshold 0.0171, top_k 0.0313 | – | – |
| 7 | – | – | 0.0052 | 0.0268 | – | – | – |
| 8 | – | – | 12.4283 | 0.0426 | – | – | – |
| 9 | – | – | 0.0052 | 0.0255 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
