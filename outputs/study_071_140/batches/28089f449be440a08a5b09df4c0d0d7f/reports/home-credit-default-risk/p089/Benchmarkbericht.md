# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | random_forest | 42 | central | identity / 1 | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51091 | 0.91893 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50839 | 0.91885 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47958 | 0.91930 |
| 5 | home-credit-default-risk | random_forest | 456 | central | identity / 1 | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | random_forest | 123 | central | identity / 1 | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51114 | 0.91901 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47917 | 0.91929 |
| 9 | home-credit-default-risk | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | +0.00061 | +0.00003 |
| 3 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 3 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 3 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 3 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 3 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 3 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 3 | stacking | 5 | paired | +0.03194 | -0.00034 |
| 3 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 3 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 4 | backward_elimination | 1 | paired | +0.00061 | +0.00003 |
| 4 | best_party | 1 | paired | +0.00061 | +0.00003 |
| 4 | cost_aware | 1 | paired | +0.00061 | +0.00003 |
| 4 | diversity_selection | 1 | paired | +0.00061 | +0.00003 |
| 4 | dynamic_selection | 1 | paired | +0.00000 | +0.00000 |
| 4 | equal_weights | 1 | paired | +0.00000 | +0.00000 |
| 4 | exhaustive_selection | 1 | paired | +0.00061 | +0.00003 |
| 4 | forward_selection | 1 | paired | +0.00061 | +0.00003 |
| 4 | learned_weights | 1 | paired | +0.00061 | +0.00003 |
| 4 | stacking | 1 | paired | +0.02942 | -0.00042 |
| 4 | threshold | 1 | paired | +0.00000 | +0.00000 |
| 4 | top_k | 1 | paired | +0.00061 | +0.00003 |
| 7 | – | 6 | paired | +0.00021 | +0.00002 |
| 8 | backward_elimination | 6 | paired | +0.00021 | +0.00002 |
| 8 | best_party | 6 | paired | +0.00021 | +0.00002 |
| 8 | cost_aware | 6 | paired | +0.00021 | +0.00002 |
| 8 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | +0.00021 | +0.00002 |
| 8 | forward_selection | 6 | paired | +0.00021 | +0.00002 |
| 8 | learned_weights | 6 | paired | +0.00021 | +0.00002 |
| 8 | stacking | 6 | paired | +0.03217 | -0.00026 |
| 8 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 6 | paired | +0.00021 | +0.00002 |
| 9 | – | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00020 | +0.00001 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00027 | +0.00002 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00000 | +0.00000 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03118 | -0.00034 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 21.6799 | 0.6164 | – | – | – |
| 2 | – | – | 0.0522 | 0.4741 | – | – | – |
| 3 | – | – | 49.3497 | – | backward_elimination 0.4719, best_party 0.4716, cost_aware 0.4768, diversity_selection 0.4721, dynamic_selection 1.7701, equal_weights 1.7629, exhaustive_selection 0.4699, forward_selection 0.4712, learned_weights 1.7653, stacking 1.7432, threshold 1.7147, top_k 0.4669 | – | – |
| 4 | – | – | 47.1439 | – | backward_elimination 0.4137, best_party 0.4202, cost_aware 0.4212, diversity_selection 0.4181, dynamic_selection 1.7326, equal_weights 1.7402, exhaustive_selection 0.4123, forward_selection 0.4183, learned_weights 1.7503, stacking 1.7266, threshold 1.7467, top_k 0.4157 | – | – |
| 5 | – | – | 21.5679 | 0.6233 | – | – | – |
| 6 | – | – | 21.6493 | 0.9068 | – | – | – |
| 7 | – | – | 0.0528 | 0.5733 | – | – | – |
| 8 | – | – | 48.7483 | – | backward_elimination 0.4708, best_party 0.4441, cost_aware 0.4633, diversity_selection 0.7612, dynamic_selection 1.6761, equal_weights 1.6855, exhaustive_selection 0.4592, forward_selection 0.4684, learned_weights 1.7202, stacking 1.8416, threshold 1.9727, top_k 0.5300 | – | – |
| 9 | – | – | 0.0569 | 0.5355 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
