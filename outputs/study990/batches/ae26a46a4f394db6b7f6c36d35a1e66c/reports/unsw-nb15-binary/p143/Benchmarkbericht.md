# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89893 | 0.90711 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88456 | 0.89297 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88456 | 0.89297 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88771 | 0.89620 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89527 | 0.90352 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89931 | 0.90776 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89893 | 0.90711 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89893 | 0.90711 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88458 | 0.89300 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89481 | 0.90308 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89456 | 0.90271 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89456 | 0.90271 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41953 | 0.67691 |
| 5 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.40533 | 0.68072 |
| 6 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 7 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.85182 | 0.86437 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90464 | 0.91288 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88948 | 0.89774 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88948 | 0.89774 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89173 | 0.90006 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89835 | 0.90643 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90464 | 0.91288 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90464 | 0.91288 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89173 | 0.90006 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88948 | 0.89774 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89746 | 0.90564 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89649 | 0.90457 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.90464 | 0.91288 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89843 | 0.90652 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88327 | 0.89159 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88327 | 0.89159 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88650 | 0.89488 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89313 | 0.90137 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89774 | 0.90610 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89843 | 0.90652 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89843 | 0.90652 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.88337 | 0.89169 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89461 | 0.90282 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89355 | 0.90164 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.89355 | 0.90164 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00899 | +0.00894 |
| 2 | best_party | 6 | paired | -0.00539 | -0.00519 |
| 2 | cost_aware | 6 | paired | -0.00539 | -0.00519 |
| 2 | diversity_selection | 6 | paired | -0.00223 | -0.00197 |
| 2 | dynamic_selection | 6 | paired | +0.00533 | +0.00536 |
| 2 | equal_weights | 6 | paired | +0.00936 | +0.00960 |
| 2 | exhaustive_selection | 6 | paired | +0.00899 | +0.00894 |
| 2 | forward_selection | 6 | paired | +0.00899 | +0.00894 |
| 2 | learned_weights | 6 | paired | -0.00536 | -0.00517 |
| 2 | stacking | 6 | paired | +0.00487 | +0.00492 |
| 2 | threshold | 6 | paired | +0.00462 | +0.00455 |
| 2 | top_k | 6 | paired | +0.00462 | +0.00455 |
| 4 | – | 1 | paired | -0.47128 | -0.22205 |
| 5 | – | 6 | paired | -0.48462 | -0.21744 |
| 7 | – | 3 | paired | -0.03846 | -0.03413 |
| 8 | backward_elimination | 1 | paired | +0.01382 | +0.01392 |
| 8 | best_party | 1 | paired | -0.00133 | -0.00122 |
| 8 | cost_aware | 1 | paired | -0.00133 | -0.00122 |
| 8 | diversity_selection | 1 | paired | +0.00092 | +0.00110 |
| 8 | dynamic_selection | 1 | paired | +0.00753 | +0.00747 |
| 8 | equal_weights | 1 | paired | +0.01382 | +0.01392 |
| 8 | exhaustive_selection | 1 | paired | +0.01382 | +0.01392 |
| 8 | forward_selection | 1 | paired | +0.00092 | +0.00110 |
| 8 | learned_weights | 1 | paired | -0.00133 | -0.00122 |
| 8 | stacking | 1 | paired | +0.00664 | +0.00668 |
| 8 | threshold | 1 | paired | +0.00568 | +0.00561 |
| 8 | top_k | 1 | paired | +0.01382 | +0.01392 |
| 9 | backward_elimination | 3 | paired | +0.00815 | +0.00803 |
| 9 | best_party | 3 | paired | -0.00701 | -0.00690 |
| 9 | cost_aware | 3 | paired | -0.00701 | -0.00690 |
| 9 | diversity_selection | 3 | paired | -0.00379 | -0.00361 |
| 9 | dynamic_selection | 3 | paired | +0.00284 | +0.00287 |
| 9 | equal_weights | 3 | paired | +0.00745 | +0.00760 |
| 9 | exhaustive_selection | 3 | paired | +0.00815 | +0.00803 |
| 9 | forward_selection | 3 | paired | +0.00815 | +0.00803 |
| 9 | learned_weights | 3 | paired | -0.00691 | -0.00680 |
| 9 | stacking | 3 | paired | +0.00433 | +0.00432 |
| 9 | threshold | 3 | paired | +0.00327 | +0.00315 |
| 9 | top_k | 3 | paired | +0.00327 | +0.00315 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00170 | -0.00149 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00454 | -0.00440 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00523 | +0.00523 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01032 | +0.01030 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00458 | -0.00444 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00602 | +0.00602 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00452 | +0.00443 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00458 | -0.00444 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01021 | +0.01037 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00724 | +0.00721 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00528 | +0.00531 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33145 | -0.15787 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01032 | +0.01030 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0632 | 2.3300 | – | – | – |
| 2 | – | – | 7.3767 | – | backward_elimination 4.4566, best_party 1.4785, cost_aware 1.2587, diversity_selection 2.3999, dynamic_selection 8.0242, equal_weights 7.2145, exhaustive_selection 4.0837, forward_selection 3.8955, learned_weights 6.7281, stacking 7.9435, threshold 2.9557, top_k 2.8185 | 25788416 | – |
| 3 | – | – | 5.1320 | 2.0912 | – | – | – |
| 4 | – | – | 0.1688 | 1.4337 | – | 3854336 | – |
| 5 | – | – | 0.0866 | 1.7131 | – | 4104192 | – |
| 6 | – | – | 6.0396 | 2.2860 | – | – | – |
| 7 | – | – | 0.1313 | 1.7505 | – | 3948544 | – |
| 8 | – | – | 4.5784 | – | backward_elimination 7.4472, best_party 1.6145, cost_aware 1.1846, diversity_selection 3.4672, dynamic_selection 5.5046, equal_weights 5.6584, exhaustive_selection 5.4833, forward_selection 2.5733, learned_weights 6.6702, stacking 7.5361, threshold 3.1774, top_k 7.7881 | 23724032 | – |
| 9 | – | – | 6.1973 | – | backward_elimination 4.5293, best_party 1.4878, cost_aware 1.4416, diversity_selection 2.8032, dynamic_selection 5.9598, equal_weights 9.0665, exhaustive_selection 4.3198, forward_selection 6.2930, learned_weights 7.8079, stacking 7.5440, threshold 3.1100, top_k 2.9563 | 25108480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
