# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 2 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36463 | 0.73662 |
| 2 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.34496 | 0.73349 |
| 2 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.37993 | 0.73522 |
| 2 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49500 | 0.75590 |
| 2 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 2 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 3 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.38004 | 0.73524 |
| 4 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27134 | 0.60024 |
| 4 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.23203 | 0.59506 |
| 4 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27834 | 0.60322 |
| 4 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.29133 | 0.60236 |
| 4 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 4 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27886 | 0.60321 |
| 5 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 6 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 7 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.45523 | 0.73895 |
| 7 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.44066 | 0.74328 |
| 7 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47367 | 0.73824 |
| 7 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54039 | 0.75069 |
| 7 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 7 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.47523 | 0.73725 |
| 8 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 9 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.09365 | 0.48760 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.01005 | -0.06897 |
| 2 | backward_elimination | 8 | paired | +0.28638 | +0.24764 |
| 2 | best_party | 8 | paired | +0.28638 | +0.24764 |
| 2 | cost_aware | 8 | paired | +0.28638 | +0.24764 |
| 2 | diversity_selection | 8 | paired | +0.28638 | +0.24764 |
| 2 | dynamic_selection | 8 | paired | +0.27098 | +0.24902 |
| 2 | equal_weights | 8 | paired | +0.25131 | +0.24589 |
| 2 | exhaustive_selection | 8 | paired | +0.28638 | +0.24764 |
| 2 | forward_selection | 8 | paired | +0.28638 | +0.24764 |
| 2 | learned_weights | 8 | paired | +0.28628 | +0.24762 |
| 2 | stacking | 8 | paired | +0.40134 | +0.26830 |
| 2 | threshold | 8 | paired | +0.28638 | +0.24764 |
| 2 | top_k | 8 | paired | +0.28638 | +0.24764 |
| 3 | – | 8 | paired | +0.28638 | +0.24764 |
| 4 | backward_elimination | 5 | paired | -0.06650 | -0.14246 |
| 4 | best_party | 5 | paired | -0.06650 | -0.14246 |
| 4 | cost_aware | 5 | paired | -0.06650 | -0.14246 |
| 4 | diversity_selection | 5 | paired | -0.06650 | -0.14246 |
| 4 | dynamic_selection | 5 | paired | -0.07402 | -0.14543 |
| 4 | equal_weights | 5 | paired | -0.11333 | -0.15061 |
| 4 | exhaustive_selection | 5 | paired | -0.06650 | -0.14246 |
| 4 | forward_selection | 5 | paired | -0.06650 | -0.14246 |
| 4 | learned_weights | 5 | paired | -0.06701 | -0.14245 |
| 4 | stacking | 5 | paired | -0.05402 | -0.14331 |
| 4 | threshold | 5 | paired | -0.06650 | -0.14246 |
| 4 | top_k | 5 | paired | -0.06650 | -0.14246 |
| 7 | backward_elimination | 6 | paired | +0.01005 | -0.06897 |
| 7 | best_party | 6 | paired | +0.01005 | -0.06897 |
| 7 | cost_aware | 6 | paired | +0.01005 | -0.06897 |
| 7 | diversity_selection | 6 | paired | +0.01005 | -0.06897 |
| 7 | dynamic_selection | 6 | paired | -0.00995 | -0.06728 |
| 7 | equal_weights | 6 | paired | -0.02452 | -0.06295 |
| 7 | exhaustive_selection | 6 | paired | +0.01005 | -0.06897 |
| 7 | forward_selection | 6 | paired | +0.01005 | -0.06897 |
| 7 | learned_weights | 6 | paired | +0.00849 | -0.06798 |
| 7 | stacking | 6 | paired | +0.07521 | -0.05554 |
| 7 | threshold | 6 | paired | +0.01005 | -0.06897 |
| 7 | top_k | 6 | paired | +0.01005 | -0.06897 |
| 9 | – | 5 | paired | -0.25170 | -0.25807 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07592 | +0.01239 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03782 | +0.01078 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.14084 | +0.02315 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01491 | -0.02647 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.06234 | +0.01211 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.07665 | +0.01207 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1969 | 0.7701 | – | 12165120 | – |
| 2 | – | – | 1035.1021 | – | backward_elimination 0.5609, best_party 0.3966, cost_aware 0.4842, diversity_selection 0.5013, dynamic_selection 0.8988, equal_weights 1.1793, exhaustive_selection 0.4454, forward_selection 0.5425, learned_weights 0.8801, stacking 0.7799, threshold 0.3865, top_k 0.3554 | 18313216 | – |
| 3 | – | – | 0.1641 | 0.9863 | – | 15757312 | – |
| 4 | – | – | 553.0318 | – | backward_elimination 0.4603, best_party 0.4504, cost_aware 0.4672, diversity_selection 0.4877, dynamic_selection 0.7174, equal_weights 0.6707, exhaustive_selection 0.3329, forward_selection 0.4080, learned_weights 1.0025, stacking 0.7791, threshold 0.4771, top_k 0.4271 | 18886656 | – |
| 5 | – | – | 547.0380 | 0.8701 | – | – | – |
| 6 | – | – | 579.1123 | 0.9159 | – | – | – |
| 7 | – | – | 1055.2830 | – | backward_elimination 0.4119, best_party 0.4596, cost_aware 0.4759, diversity_selection 0.3733, dynamic_selection 0.8311, equal_weights 0.8639, exhaustive_selection 0.4595, forward_selection 0.4162, learned_weights 0.8456, stacking 0.8886, threshold 0.4184, top_k 0.3884 | 19861504 | – |
| 8 | – | – | 22.5546 | 1.1808 | – | – | – |
| 9 | – | – | 0.1810 | 0.7416 | – | 12099584 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
