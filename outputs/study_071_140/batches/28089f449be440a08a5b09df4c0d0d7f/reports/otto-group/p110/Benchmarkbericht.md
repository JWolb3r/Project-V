# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 1 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49443 | 0.66686 |
| 1 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 1 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 1 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56414 | 0.72018 |
| 1 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54634 | 0.71081 |
| 1 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 1 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 1 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49900 | 0.67259 |
| 1 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66257 | 0.75000 |
| 1 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49443 | 0.66686 |
| 1 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55145 | 0.71218 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48993 | 0.66467 |
| 4 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48993 | 0.66467 |
| 4 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53520 | 0.70338 |
| 4 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56167 | 0.71921 |
| 4 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 4 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49588 | 0.67154 |
| 4 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65529 | 0.74887 |
| 4 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48993 | 0.66467 |
| 4 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54731 | 0.71154 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49443 | 0.66686 |
| 7 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49726 | 0.66532 |
| 7 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56261 | 0.72027 |
| 7 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54968 | 0.71420 |
| 7 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 7 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50329 | 0.67162 |
| 7 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65405 | 0.75283 |
| 7 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49726 | 0.66532 |
| 7 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54878 | 0.70063 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49726 | 0.66532 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.11940 | -0.04533 |
| 1 | best_party | 5 | paired | -0.17642 | -0.09066 |
| 1 | cost_aware | 5 | paired | -0.11940 | -0.04533 |
| 1 | diversity_selection | 5 | paired | -0.11940 | -0.04533 |
| 1 | dynamic_selection | 5 | paired | -0.10671 | -0.03733 |
| 1 | equal_weights | 5 | paired | -0.12451 | -0.04670 |
| 1 | exhaustive_selection | 5 | paired | -0.11940 | -0.04533 |
| 1 | forward_selection | 5 | paired | -0.11940 | -0.04533 |
| 1 | learned_weights | 5 | paired | -0.17186 | -0.08492 |
| 1 | stacking | 5 | paired | -0.00829 | -0.00751 |
| 1 | threshold | 5 | paired | -0.17642 | -0.09066 |
| 1 | top_k | 5 | paired | -0.11940 | -0.04533 |
| 3 | – | 2 | paired | -0.17435 | -0.08751 |
| 4 | backward_elimination | 2 | paired | -0.11697 | -0.04064 |
| 4 | best_party | 2 | paired | -0.17435 | -0.08751 |
| 4 | cost_aware | 2 | paired | -0.12908 | -0.04880 |
| 4 | diversity_selection | 2 | paired | -0.11697 | -0.04064 |
| 4 | dynamic_selection | 2 | paired | -0.10262 | -0.03297 |
| 4 | equal_weights | 2 | paired | -0.11697 | -0.04064 |
| 4 | exhaustive_selection | 2 | paired | -0.11697 | -0.04064 |
| 4 | forward_selection | 2 | paired | -0.11697 | -0.04064 |
| 4 | learned_weights | 2 | paired | -0.16840 | -0.08064 |
| 4 | stacking | 2 | paired | -0.00899 | -0.00331 |
| 4 | threshold | 2 | paired | -0.17435 | -0.08751 |
| 4 | top_k | 2 | paired | -0.11697 | -0.04064 |
| 6 | – | 5 | paired | -0.17642 | -0.09066 |
| 7 | backward_elimination | 8 | paired | -0.11354 | -0.05406 |
| 7 | best_party | 8 | paired | -0.16505 | -0.08937 |
| 7 | cost_aware | 8 | paired | -0.11354 | -0.05406 |
| 7 | diversity_selection | 8 | paired | -0.11354 | -0.05406 |
| 7 | dynamic_selection | 8 | paired | -0.09971 | -0.03442 |
| 7 | equal_weights | 8 | paired | -0.11264 | -0.04048 |
| 7 | exhaustive_selection | 8 | paired | -0.11354 | -0.05406 |
| 7 | forward_selection | 8 | paired | -0.11354 | -0.05406 |
| 7 | learned_weights | 8 | paired | -0.15902 | -0.08306 |
| 7 | stacking | 8 | paired | -0.00826 | -0.00186 |
| 7 | threshold | 8 | paired | -0.16505 | -0.08937 |
| 7 | top_k | 8 | paired | -0.11354 | -0.05406 |
| 9 | – | 8 | paired | -0.16505 | -0.08937 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.10301 | -0.03491 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00851 | -0.00423 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11804 | -0.04261 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.12067 | -0.04940 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.16643 | -0.08288 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11664 | -0.04668 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.17194 | -0.08918 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3649 | – | backward_elimination 0.0355, best_party 0.0175, cost_aware 0.0329, diversity_selection 0.0329, dynamic_selection 0.0507, equal_weights 0.0488, exhaustive_selection 0.0331, forward_selection 0.0476, learned_weights 0.0476, stacking 0.0502, threshold 0.0168, top_k 0.0323 | – | – |
| 2 | – | – | 13.2221 | 0.0393 | – | – | – |
| 3 | – | – | 0.0053 | 0.0280 | – | – | – |
| 4 | – | – | 7.9588 | – | backward_elimination 0.0485, best_party 0.0168, cost_aware 0.0315, diversity_selection 0.0479, dynamic_selection 0.0506, equal_weights 0.0529, exhaustive_selection 0.0491, forward_selection 0.0480, learned_weights 0.0476, stacking 0.0472, threshold 0.0167, top_k 0.0465 | – | – |
| 5 | – | – | 11.7417 | 0.0401 | – | – | – |
| 6 | – | – | 0.0054 | 0.0280 | – | – | – |
| 7 | – | – | 7.3558 | – | backward_elimination 0.0326, best_party 0.0160, cost_aware 0.0316, diversity_selection 0.0319, dynamic_selection 0.0500, equal_weights 0.0470, exhaustive_selection 0.0313, forward_selection 0.0342, learned_weights 0.0473, stacking 0.0492, threshold 0.0172, top_k 0.0332 | – | – |
| 8 | – | – | 12.6232 | 0.0423 | – | – | – |
| 9 | – | – | 0.0058 | 0.0286 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
