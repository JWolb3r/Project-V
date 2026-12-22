# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | xgboost | 123 | central | identity / 1 | 0.52052 | 0.76090 |
| 2 | unsw-nb15-multiclass | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40844 | 0.71018 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38766 | 0.73376 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47173 | 0.76475 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 3 | unsw-nb15-multiclass | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51934 | 0.75991 |
| 4 | unsw-nb15-multiclass | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42869 | 0.75362 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.41881 | 0.74236 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44034 | 0.76058 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49045 | 0.76809 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47751 | 0.77525 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 5 | unsw-nb15-multiclass | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50434 | 0.76321 |
| 6 | unsw-nb15-multiclass | xgboost | 456 | central | identity / 1 | 0.52135 | 0.76126 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40721 | 0.72222 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.42796 | 0.73719 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46115 | 0.76279 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 7 | unsw-nb15-multiclass | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |
| 8 | unsw-nb15-multiclass | xgboost | 42 | central | identity / 1 | 0.51517 | 0.76206 |
| 9 | unsw-nb15-multiclass | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51379 | 0.75994 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.00202 | -0.00135 |
| 3 | backward_elimination | 6 | paired | -0.00202 | -0.00135 |
| 3 | best_party | 6 | paired | -0.00202 | -0.00135 |
| 3 | cost_aware | 6 | paired | -0.00202 | -0.00135 |
| 3 | diversity_selection | 6 | paired | -0.00202 | -0.00135 |
| 3 | dynamic_selection | 6 | paired | -0.11291 | -0.05108 |
| 3 | equal_weights | 6 | paired | -0.13369 | -0.02750 |
| 3 | exhaustive_selection | 6 | paired | -0.00202 | -0.00135 |
| 3 | forward_selection | 6 | paired | -0.00202 | -0.00135 |
| 3 | learned_weights | 6 | paired | -0.00202 | -0.00135 |
| 3 | stacking | 6 | paired | -0.04962 | +0.00349 |
| 3 | threshold | 6 | paired | -0.00202 | -0.00135 |
| 3 | top_k | 6 | paired | -0.00202 | -0.00135 |
| 4 | – | 8 | paired | -0.08648 | -0.00845 |
| 5 | backward_elimination | 8 | paired | -0.01083 | +0.00115 |
| 5 | best_party | 8 | paired | -0.01083 | +0.00115 |
| 5 | cost_aware | 8 | paired | -0.01083 | +0.00115 |
| 5 | diversity_selection | 8 | paired | -0.01083 | +0.00115 |
| 5 | dynamic_selection | 8 | paired | -0.09636 | -0.01970 |
| 5 | equal_weights | 8 | paired | -0.07483 | -0.00148 |
| 5 | exhaustive_selection | 8 | paired | -0.01083 | +0.00115 |
| 5 | forward_selection | 8 | paired | -0.01083 | +0.00115 |
| 5 | learned_weights | 8 | paired | -0.02473 | +0.00602 |
| 5 | stacking | 8 | paired | -0.03766 | +0.01319 |
| 5 | threshold | 8 | paired | -0.01083 | +0.00115 |
| 5 | top_k | 8 | paired | -0.01083 | +0.00115 |
| 7 | backward_elimination | 1 | paired | -0.00673 | -0.00096 |
| 7 | best_party | 1 | paired | -0.00673 | -0.00096 |
| 7 | cost_aware | 1 | paired | -0.00673 | -0.00096 |
| 7 | diversity_selection | 1 | paired | -0.00673 | -0.00096 |
| 7 | dynamic_selection | 1 | paired | -0.11331 | -0.03868 |
| 7 | equal_weights | 1 | paired | -0.09256 | -0.02371 |
| 7 | exhaustive_selection | 1 | paired | -0.00673 | -0.00096 |
| 7 | forward_selection | 1 | paired | -0.00673 | -0.00096 |
| 7 | learned_weights | 1 | paired | -0.00673 | -0.00096 |
| 7 | stacking | 1 | paired | -0.05937 | +0.00189 |
| 7 | threshold | 1 | paired | -0.00673 | -0.00096 |
| 7 | top_k | 1 | paired | -0.00673 | -0.00096 |
| 9 | – | 1 | paired | -0.00673 | -0.00096 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10036 | -0.01757 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10753 | -0.03649 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01116 | +0.00124 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03174 | -0.00359 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04888 | +0.00619 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00653 | -0.00039 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 17.3387 | 1.7328 | – | – | – |
| 2 | – | – | 0.0148 | 1.3709 | – | – | – |
| 3 | – | – | 13.9909 | – | backward_elimination 1.3416, best_party 1.3134, cost_aware 1.3150, diversity_selection 1.3153, dynamic_selection 3.8352, equal_weights 3.8257, exhaustive_selection 1.2993, forward_selection 1.3015, learned_weights 3.9193, stacking 3.8662, threshold 1.3003, top_k 1.3060 | – | – |
| 4 | – | – | 0.0192 | 1.8946 | – | – | – |
| 5 | – | – | 19.3484 | – | backward_elimination 1.2814, best_party 1.2423, cost_aware 1.2721, diversity_selection 1.2738, dynamic_selection 3.8141, equal_weights 3.7950, exhaustive_selection 1.2965, forward_selection 1.2644, learned_weights 3.7609, stacking 3.7564, threshold 1.2804, top_k 1.2763 | – | – |
| 6 | – | – | 14.0138 | 1.4407 | – | – | – |
| 7 | – | – | 15.6645 | – | backward_elimination 1.2979, best_party 1.2843, cost_aware 1.2911, diversity_selection 1.3136, dynamic_selection 3.7890, equal_weights 3.7836, exhaustive_selection 1.2810, forward_selection 1.2933, learned_weights 3.7489, stacking 3.7948, threshold 1.2859, top_k 1.2955 | – | – |
| 8 | – | – | 18.8140 | 1.9261 | – | – | – |
| 9 | – | – | 0.0154 | 1.4029 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
