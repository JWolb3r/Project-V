# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | xgboost | 123 | central | identity / 1 | 0.74786 | 0.81273 |
| 2 | forest-cover-type | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 3 | forest-cover-type | xgboost | 42 | central | identity / 1 | 0.75257 | 0.80842 |
| 4 | forest-cover-type | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66366 | 0.78563 |
| 4 | forest-cover-type | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.56780 | 0.75557 |
| 4 | forest-cover-type | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73723 | 0.79501 |
| 4 | forest-cover-type | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 4 | forest-cover-type | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |
| 5 | forest-cover-type | xgboost | 456 | central | identity / 1 | 0.75084 | 0.81108 |
| 6 | forest-cover-type | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62607 | 0.75432 |
| 7 | forest-cover-type | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52982 | 0.72838 |
| 7 | forest-cover-type | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68954 | 0.76382 |
| 7 | forest-cover-type | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 7 | forest-cover-type | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64055 | 0.73852 |
| 8 | forest-cover-type | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68137 | 0.79171 |
| 8 | forest-cover-type | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54581 | 0.76470 |
| 8 | forest-cover-type | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.76272 | 0.80449 |
| 8 | forest-cover-type | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 8 | forest-cover-type | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.73547 | 0.80094 |
| 9 | forest-cover-type | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69031 | 0.78535 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.01536 | -0.01014 |
| 4 | backward_elimination | 1 | paired | -0.05755 | -0.02738 |
| 4 | best_party | 1 | paired | -0.05755 | -0.02738 |
| 4 | cost_aware | 1 | paired | -0.05755 | -0.02738 |
| 4 | diversity_selection | 1 | paired | -0.05755 | -0.02738 |
| 4 | dynamic_selection | 1 | paired | -0.08420 | -0.02711 |
| 4 | equal_weights | 1 | paired | -0.18005 | -0.05717 |
| 4 | exhaustive_selection | 1 | paired | -0.05755 | -0.02738 |
| 4 | forward_selection | 1 | paired | -0.05755 | -0.02738 |
| 4 | learned_weights | 1 | paired | -0.05755 | -0.02738 |
| 4 | stacking | 1 | paired | -0.01063 | -0.01772 |
| 4 | threshold | 1 | paired | -0.05755 | -0.02738 |
| 4 | top_k | 1 | paired | -0.05755 | -0.02738 |
| 6 | – | 3 | paired | -0.11202 | -0.06990 |
| 7 | backward_elimination | 3 | paired | -0.11202 | -0.06990 |
| 7 | best_party | 3 | paired | -0.11202 | -0.06990 |
| 7 | cost_aware | 3 | paired | -0.11202 | -0.06990 |
| 7 | diversity_selection | 3 | paired | -0.11202 | -0.06990 |
| 7 | dynamic_selection | 3 | paired | -0.12650 | -0.05410 |
| 7 | equal_weights | 3 | paired | -0.22275 | -0.08004 |
| 7 | exhaustive_selection | 3 | paired | -0.11202 | -0.06990 |
| 7 | forward_selection | 3 | paired | -0.11202 | -0.06990 |
| 7 | learned_weights | 3 | paired | -0.11202 | -0.06990 |
| 7 | stacking | 3 | paired | -0.06303 | -0.04460 |
| 7 | threshold | 3 | paired | -0.11202 | -0.06990 |
| 7 | top_k | 3 | paired | -0.11202 | -0.06990 |
| 8 | backward_elimination | 5 | paired | -0.01536 | -0.01014 |
| 8 | best_party | 5 | paired | -0.01536 | -0.01014 |
| 8 | cost_aware | 5 | paired | -0.01536 | -0.01014 |
| 8 | diversity_selection | 5 | paired | -0.01536 | -0.01014 |
| 8 | dynamic_selection | 5 | paired | -0.06947 | -0.01937 |
| 8 | equal_weights | 5 | paired | -0.20503 | -0.04638 |
| 8 | exhaustive_selection | 5 | paired | -0.01536 | -0.01014 |
| 8 | forward_selection | 5 | paired | -0.01536 | -0.01014 |
| 8 | learned_weights | 5 | paired | -0.01536 | -0.01014 |
| 8 | stacking | 5 | paired | +0.01188 | -0.00659 |
| 8 | threshold | 5 | paired | -0.01536 | -0.01014 |
| 8 | top_k | 5 | paired | -0.01536 | -0.01014 |
| 9 | – | 1 | paired | -0.05755 | -0.02738 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02059 | -0.02297 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09339 | -0.03353 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06164 | -0.03581 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.20261 | -0.06119 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 15.5557 | 0.7223 | – | – | – |
| 2 | – | – | 0.0420 | 0.6885 | – | – | – |
| 3 | – | – | 15.5304 | 0.7288 | – | – | – |
| 4 | – | – | 19.5687 | – | backward_elimination 0.6183, best_party 0.6015, cost_aware 0.5902, diversity_selection 0.6146, dynamic_selection 1.7501, equal_weights 1.7178, exhaustive_selection 0.6292, forward_selection 0.6047, learned_weights 1.7376, stacking 1.6607, threshold 0.5467, top_k 0.5595 | – | – |
| 5 | – | – | 15.3941 | 0.7467 | – | – | – |
| 6 | – | – | 0.0423 | 0.6895 | – | – | – |
| 7 | – | – | 21.7715 | – | backward_elimination 0.5665, best_party 0.5573, cost_aware 0.5495, diversity_selection 0.5487, dynamic_selection 1.6284, equal_weights 1.6226, exhaustive_selection 0.5691, forward_selection 0.5718, learned_weights 1.6455, stacking 1.5838, threshold 0.5530, top_k 0.5542 | – | – |
| 8 | – | – | 18.8419 | – | backward_elimination 0.5555, best_party 0.5644, cost_aware 0.5484, diversity_selection 0.5591, dynamic_selection 1.5407, equal_weights 1.5337, exhaustive_selection 0.5563, forward_selection 0.5625, learned_weights 1.5094, stacking 1.5237, threshold 0.5634, top_k 0.5564 | – | – |
| 9 | – | – | 0.0414 | 0.6865 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
