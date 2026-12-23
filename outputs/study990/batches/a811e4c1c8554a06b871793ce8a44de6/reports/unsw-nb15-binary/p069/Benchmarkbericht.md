# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 2 | unsw-nb15-binary | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89719 | 0.90548 |
| 3 | unsw-nb15-binary | random_forest | 42 | central | identity / 1 | 0.89298 | 0.90116 |
| 4 | unsw-nb15-binary | random_forest | 123 | central | identity / 1 | 0.89240 | 0.90054 |
| 5 | unsw-nb15-binary | random_forest | 456 | central | identity / 1 | 0.89281 | 0.90101 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89622 | 0.90481 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89622 | 0.90481 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89836 | 0.90660 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89586 | 0.90407 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89948 | 0.90775 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 6 | unsw-nb15-binary | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89658 | 0.90478 |
| 7 | unsw-nb15-binary | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89717 | 0.90610 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89308 | 0.90144 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89587 | 0.90421 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89308 | 0.90144 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89615 | 0.90436 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89308 | 0.90144 |
| 8 | unsw-nb15-binary | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89286 | 0.90095 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88714 | 0.89600 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88714 | 0.89600 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89691 | 0.90540 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89492 | 0.90340 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89785 | 0.90632 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |
| 9 | unsw-nb15-binary | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89494 | 0.90338 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00013 | -0.00021 |
| 2 | – | 5 | paired | +0.00438 | +0.00447 |
| 6 | backward_elimination | 5 | paired | +0.00377 | +0.00377 |
| 6 | best_party | 5 | paired | +0.00341 | +0.00380 |
| 6 | cost_aware | 5 | paired | +0.00341 | +0.00380 |
| 6 | diversity_selection | 5 | paired | +0.00377 | +0.00377 |
| 6 | dynamic_selection | 5 | paired | +0.00555 | +0.00559 |
| 6 | equal_weights | 5 | paired | +0.00377 | +0.00377 |
| 6 | exhaustive_selection | 5 | paired | +0.00377 | +0.00377 |
| 6 | forward_selection | 5 | paired | +0.00377 | +0.00377 |
| 6 | learned_weights | 5 | paired | +0.00305 | +0.00306 |
| 6 | stacking | 5 | paired | +0.00667 | +0.00674 |
| 6 | threshold | 5 | paired | +0.00377 | +0.00377 |
| 6 | top_k | 5 | paired | +0.00377 | +0.00377 |
| 7 | – | 4 | paired | +0.00477 | +0.00556 |
| 8 | backward_elimination | 3 | paired | -0.00013 | -0.00021 |
| 8 | best_party | 3 | paired | -0.00013 | -0.00021 |
| 8 | cost_aware | 3 | paired | -0.00013 | -0.00021 |
| 8 | diversity_selection | 3 | paired | +0.00010 | +0.00027 |
| 8 | dynamic_selection | 3 | paired | +0.00288 | +0.00305 |
| 8 | equal_weights | 3 | paired | +0.00010 | +0.00027 |
| 8 | exhaustive_selection | 3 | paired | -0.00013 | -0.00021 |
| 8 | forward_selection | 3 | paired | -0.00013 | -0.00021 |
| 8 | learned_weights | 3 | paired | -0.00013 | -0.00021 |
| 8 | stacking | 3 | paired | +0.00317 | +0.00319 |
| 8 | threshold | 3 | paired | +0.00010 | +0.00027 |
| 8 | top_k | 3 | paired | -0.00013 | -0.00021 |
| 9 | backward_elimination | 4 | paired | +0.00254 | +0.00284 |
| 9 | best_party | 4 | paired | -0.00525 | -0.00453 |
| 9 | cost_aware | 4 | paired | -0.00525 | -0.00453 |
| 9 | diversity_selection | 4 | paired | +0.00254 | +0.00284 |
| 9 | dynamic_selection | 4 | paired | +0.00451 | +0.00486 |
| 9 | equal_weights | 4 | paired | +0.00254 | +0.00284 |
| 9 | exhaustive_selection | 4 | paired | +0.00254 | +0.00284 |
| 9 | forward_selection | 4 | paired | +0.00254 | +0.00284 |
| 9 | learned_weights | 4 | paired | +0.00253 | +0.00286 |
| 9 | stacking | 4 | paired | +0.00546 | +0.00578 |
| 9 | threshold | 4 | paired | +0.00254 | +0.00284 |
| 9 | top_k | 4 | paired | +0.00254 | +0.00284 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00214 | +0.00229 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00214 | +0.00229 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00066 | -0.00032 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00301 | +0.00327 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00432 | +0.00450 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00206 | +0.00213 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00066 | -0.00032 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00206 | +0.00213 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00214 | +0.00229 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00181 | +0.00190 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.00524 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00206 | +0.00213 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00206 | +0.00213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1290 | 2.8741 | – | 3604480 | – |
| 2 | – | – | 0.1197 | 2.3250 | – | 4726784 | – |
| 3 | – | – | 11.6102 | 3.9612 | – | – | – |
| 4 | – | – | 11.5880 | 3.1113 | – | – | – |
| 5 | – | – | 10.3344 | 3.4882 | – | – | – |
| 6 | – | – | 14.2501 | – | backward_elimination 4.8754, best_party 2.3407, cost_aware 2.1892, diversity_selection 4.2035, dynamic_selection 4.4123, equal_weights 4.5241, exhaustive_selection 4.4671, forward_selection 4.5255, learned_weights 4.3997, stacking 4.3190, threshold 4.3784, top_k 4.0627 | 23838720 | – |
| 7 | – | – | 0.1564 | 3.0751 | – | 3837952 | – |
| 8 | – | – | 15.7564 | – | backward_elimination 2.1875, best_party 2.0250, cost_aware 2.0135, diversity_selection 3.9866, dynamic_selection 4.2254, equal_weights 4.1442, exhaustive_selection 1.9951, forward_selection 1.9678, learned_weights 4.0382, stacking 4.2347, threshold 4.0243, top_k 2.0513 | 24690688 | – |
| 9 | – | – | 16.9575 | – | backward_elimination 4.3836, best_party 2.1065, cost_aware 2.0918, diversity_selection 3.7738, dynamic_selection 3.6500, equal_weights 3.5499, exhaustive_selection 3.3661, forward_selection 2.9725, learned_weights 2.9148, stacking 2.6947, threshold 2.7326, top_k 2.7030 | 24600576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
