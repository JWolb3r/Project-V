# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 2 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 3 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34096 | 0.51587 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35408 | 0.53727 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33165 | 0.54909 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34707 | 0.54579 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35180 | 0.54219 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33037 | 0.55500 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34707 | 0.54579 |
| 4 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.36519 | 0.52978 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35088 | 0.53327 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.32846 | 0.54394 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35053 | 0.54458 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35399 | 0.54017 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31792 | 0.55260 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35053 | 0.54458 |
| 6 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35786 | 0.52217 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35717 | 0.53818 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35681 | 0.52485 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35681 | 0.52485 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35717 | 0.53818 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.33030 | 0.54953 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34630 | 0.54198 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35717 | 0.53818 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35717 | 0.53818 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35700 | 0.54444 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.31945 | 0.55451 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34630 | 0.54198 |
| 8 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.35681 | 0.52485 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.34268 | 0.51238 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00226 | -0.00512 |
| 3 | – | 7 | paired | -0.03016 | -0.02359 |
| 4 | backward_elimination | 5 | paired | -0.00226 | -0.00512 |
| 4 | best_party | 5 | paired | -0.00226 | -0.00512 |
| 4 | cost_aware | 5 | paired | -0.00226 | -0.00512 |
| 4 | diversity_selection | 5 | paired | -0.01337 | +0.00236 |
| 4 | dynamic_selection | 5 | paired | -0.03579 | +0.01419 |
| 4 | equal_weights | 5 | paired | -0.02038 | +0.01089 |
| 4 | exhaustive_selection | 5 | paired | -0.00226 | -0.00512 |
| 4 | forward_selection | 5 | paired | -0.00226 | -0.00512 |
| 4 | learned_weights | 5 | paired | -0.01564 | +0.00729 |
| 4 | stacking | 5 | paired | -0.03708 | +0.02010 |
| 4 | threshold | 5 | paired | -0.02038 | +0.01089 |
| 4 | top_k | 5 | paired | -0.00226 | -0.00512 |
| 6 | backward_elimination | 2 | paired | -0.00998 | -0.01889 |
| 6 | best_party | 2 | paired | -0.00998 | -0.01889 |
| 6 | cost_aware | 2 | paired | -0.00998 | -0.01889 |
| 6 | diversity_selection | 2 | paired | -0.01697 | -0.00778 |
| 6 | dynamic_selection | 2 | paired | -0.03938 | +0.00289 |
| 6 | equal_weights | 2 | paired | -0.01732 | +0.00352 |
| 6 | exhaustive_selection | 2 | paired | -0.00998 | -0.01889 |
| 6 | forward_selection | 2 | paired | -0.00998 | -0.01889 |
| 6 | learned_weights | 2 | paired | -0.01386 | -0.00088 |
| 6 | stacking | 2 | paired | -0.04992 | +0.01155 |
| 6 | threshold | 2 | paired | -0.01732 | +0.00352 |
| 6 | top_k | 2 | paired | -0.00998 | -0.01889 |
| 8 | backward_elimination | 7 | paired | -0.01395 | -0.00128 |
| 8 | best_party | 7 | paired | -0.01430 | -0.01461 |
| 8 | cost_aware | 7 | paired | -0.01430 | -0.01461 |
| 8 | diversity_selection | 7 | paired | -0.01395 | -0.00128 |
| 8 | dynamic_selection | 7 | paired | -0.04082 | +0.01007 |
| 8 | equal_weights | 7 | paired | -0.02481 | +0.00252 |
| 8 | exhaustive_selection | 7 | paired | -0.01395 | -0.00128 |
| 8 | forward_selection | 7 | paired | -0.01395 | -0.00128 |
| 8 | learned_weights | 7 | paired | -0.01411 | +0.00498 |
| 8 | stacking | 7 | paired | -0.05167 | +0.01505 |
| 8 | threshold | 7 | paired | -0.02481 | +0.00252 |
| 8 | top_k | 7 | paired | -0.01430 | -0.01461 |
| 9 | – | 2 | paired | -0.02517 | -0.02867 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00885 | -0.01287 |
| knn | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00885 | -0.01287 |
| knn | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00873 | -0.00843 |
| knn | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02084 | +0.00564 |
| knn | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00885 | -0.01287 |
| knn | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03867 | +0.00905 |
| knn | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01919 | -0.01913 |
| knn | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04622 | +0.01557 |
| knn | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00873 | -0.00843 |
| knn | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02084 | +0.00564 |
| knn | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01454 | +0.00380 |
| knn | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00873 | -0.00843 |
| knn | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01476 | -0.00223 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2877 | 23.9467 | – | 15212544 | – |
| 2 | – | – | 3.2568 | 57.4227 | – | – | – |
| 3 | – | – | 0.2753 | 21.9898 | – | 13119488 | – |
| 4 | – | – | 2.2421 | – | backward_elimination 33.9814, best_party 32.0439, cost_aware 30.6941, diversity_selection 59.8464, dynamic_selection 88.4568, equal_weights 91.8397, exhaustive_selection 30.0116, forward_selection 31.5822, learned_weights 86.3304, stacking 84.0874, threshold 87.6469, top_k 27.7372 | 97599488 | – |
| 5 | – | – | 3.2152 | 57.6218 | – | – | – |
| 6 | – | – | 1.9255 | – | backward_elimination 28.1485, best_party 25.4158, cost_aware 28.6654, diversity_selection 50.7064, dynamic_selection 81.7497, equal_weights 85.8450, exhaustive_selection 29.7913, forward_selection 30.7707, learned_weights 84.4496, stacking 81.3872, threshold 82.4824, top_k 30.8182 | 102154240 | – |
| 7 | – | – | 3.2980 | 56.7658 | – | – | – |
| 8 | – | – | 1.6830 | – | backward_elimination 58.7407, best_party 24.6736, cost_aware 29.6886, diversity_selection 56.7625, dynamic_selection 78.5937, equal_weights 74.8395, exhaustive_selection 51.4056, forward_selection 50.4229, learned_weights 65.1385, stacking 80.0376, threshold 74.5865, top_k 27.5366 | 98430976 | – |
| 9 | – | – | 0.2807 | 22.0391 | – | 14114816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
