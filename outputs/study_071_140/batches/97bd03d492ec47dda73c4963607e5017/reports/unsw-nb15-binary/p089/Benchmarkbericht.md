# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89199 | 0.90029 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89538 | 0.90533 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88885 | 0.89905 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89137 | 0.89970 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 1 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 2 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89219 | 0.90034 |
| 3 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89308 | 0.90127 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89730 | 0.90573 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89567 | 0.90552 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88751 | 0.89757 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89280 | 0.90102 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 4 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 5 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89859 | 0.90699 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89859 | 0.90699 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89410 | 0.90253 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89643 | 0.90502 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88915 | 0.89764 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89793 | 0.90624 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.90136 | 0.90978 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 6 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89714 | 0.90542 |
| 7 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88995 | 0.89808 |
| 8 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88876 | 0.89701 |
| 9 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89296 | 0.90115 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.00432 | -0.00425 |
| 1 | best_party | 3 | paired | -0.00432 | -0.00425 |
| 1 | cost_aware | 3 | paired | -0.00432 | -0.00425 |
| 1 | diversity_selection | 3 | paired | -0.00109 | -0.00098 |
| 1 | dynamic_selection | 3 | paired | +0.00231 | +0.00406 |
| 1 | equal_weights | 3 | paired | -0.00423 | -0.00221 |
| 1 | exhaustive_selection | 3 | paired | -0.00432 | -0.00425 |
| 1 | forward_selection | 3 | paired | -0.00432 | -0.00425 |
| 1 | learned_weights | 3 | paired | -0.00432 | -0.00425 |
| 1 | stacking | 3 | paired | -0.00171 | -0.00156 |
| 1 | threshold | 3 | paired | -0.00432 | -0.00425 |
| 1 | top_k | 3 | paired | -0.00432 | -0.00425 |
| 4 | backward_elimination | 9 | paired | -0.00301 | -0.00307 |
| 4 | best_party | 9 | paired | -0.00301 | -0.00307 |
| 4 | cost_aware | 9 | paired | -0.00301 | -0.00307 |
| 4 | diversity_selection | 9 | paired | +0.00434 | +0.00458 |
| 4 | dynamic_selection | 9 | paired | +0.00271 | +0.00436 |
| 4 | equal_weights | 9 | paired | -0.00544 | -0.00358 |
| 4 | exhaustive_selection | 9 | paired | -0.00301 | -0.00307 |
| 4 | forward_selection | 9 | paired | -0.00301 | -0.00307 |
| 4 | learned_weights | 9 | paired | -0.00301 | -0.00307 |
| 4 | stacking | 9 | paired | -0.00015 | -0.00014 |
| 4 | threshold | 9 | paired | -0.00301 | -0.00307 |
| 4 | top_k | 9 | paired | -0.00301 | -0.00307 |
| 5 | – | 2 | paired | +0.00640 | +0.00665 |
| 6 | backward_elimination | 2 | paired | +0.00494 | +0.00508 |
| 6 | best_party | 2 | paired | +0.00640 | +0.00665 |
| 6 | cost_aware | 2 | paired | +0.00494 | +0.00508 |
| 6 | diversity_selection | 2 | paired | +0.00191 | +0.00219 |
| 6 | dynamic_selection | 2 | paired | +0.00424 | +0.00468 |
| 6 | equal_weights | 2 | paired | -0.00304 | -0.00270 |
| 6 | exhaustive_selection | 2 | paired | +0.00494 | +0.00508 |
| 6 | forward_selection | 2 | paired | +0.00494 | +0.00508 |
| 6 | learned_weights | 2 | paired | +0.00573 | +0.00590 |
| 6 | stacking | 2 | paired | +0.00917 | +0.00944 |
| 6 | threshold | 2 | paired | +0.00494 | +0.00508 |
| 6 | top_k | 2 | paired | +0.00494 | +0.00508 |
| 7 | – | 9 | paired | -0.00301 | -0.00307 |
| 8 | – | 3 | paired | -0.00432 | -0.00425 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00424 | -0.00283 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00053 | -0.00047 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00172 | +0.00193 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00031 | -0.00022 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00244 | +0.00258 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00031 | -0.00022 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00079 | -0.00075 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00308 | +0.00437 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.3275 | – | backward_elimination 0.7032, best_party 0.6637, cost_aware 0.6589, diversity_selection 1.3162, dynamic_selection 3.5462, equal_weights 3.4265, exhaustive_selection 0.6562, forward_selection 0.6384, learned_weights 3.4397, stacking 3.4053, threshold 0.6382, top_k 0.6765 | – | – |
| 2 | – | – | 3.5941 | 0.7673 | – | – | – |
| 3 | – | – | 3.4747 | 0.8420 | – | – | – |
| 4 | – | – | 10.2657 | – | backward_elimination 0.6874, best_party 0.7076, cost_aware 0.7086, diversity_selection 1.2523, dynamic_selection 3.2582, equal_weights 3.1660, exhaustive_selection 0.6958, forward_selection 0.7284, learned_weights 3.1580, stacking 3.3828, threshold 0.6977, top_k 0.6986 | – | – |
| 5 | – | – | 0.0384 | 0.7860 | – | – | – |
| 6 | – | – | 10.8489 | – | backward_elimination 1.4875, best_party 0.7103, cost_aware 1.4005, diversity_selection 2.2310, dynamic_selection 3.5379, equal_weights 3.6273, exhaustive_selection 1.4801, forward_selection 1.4304, learned_weights 3.5086, stacking 3.7126, threshold 1.4461, top_k 1.4650 | – | – |
| 7 | – | – | 0.0257 | 0.7372 | – | – | – |
| 8 | – | – | 0.0245 | 0.7115 | – | – | – |
| 9 | – | – | 3.6924 | 0.8092 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
