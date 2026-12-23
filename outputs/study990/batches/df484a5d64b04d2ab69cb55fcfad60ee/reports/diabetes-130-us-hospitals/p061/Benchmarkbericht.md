# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25545 | 0.54968 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.26603 | 0.55333 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.27522 | 0.55594 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38346 | 0.58500 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 2 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30882 | 0.56520 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24503 | 0.54130 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25212 | 0.54521 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25551 | 0.54668 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38711 | 0.58730 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30721 | 0.56503 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24079 | 0.54410 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24379 | 0.54573 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25617 | 0.54943 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38302 | 0.58600 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32504 | 0.57297 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.27622 | 0.55387 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.01317 | +0.00379 |
| 2 | best_party | 1 | paired | +0.01317 | +0.00379 |
| 2 | cost_aware | 1 | paired | +0.01317 | +0.00379 |
| 2 | diversity_selection | 1 | paired | +0.01317 | +0.00379 |
| 2 | dynamic_selection | 1 | paired | -0.04020 | -0.01172 |
| 2 | equal_weights | 1 | paired | -0.02962 | -0.00808 |
| 2 | exhaustive_selection | 1 | paired | +0.01317 | +0.00379 |
| 2 | forward_selection | 1 | paired | +0.01317 | +0.00379 |
| 2 | learned_weights | 1 | paired | -0.02044 | -0.00547 |
| 2 | stacking | 1 | paired | +0.08781 | +0.02360 |
| 2 | threshold | 1 | paired | +0.01317 | +0.00379 |
| 2 | top_k | 1 | paired | +0.01317 | +0.00379 |
| 3 | – | 8 | paired | -0.06123 | -0.02305 |
| 5 | backward_elimination | 8 | paired | +0.00095 | +0.00069 |
| 5 | best_party | 8 | paired | +0.00095 | +0.00069 |
| 5 | cost_aware | 8 | paired | +0.00095 | +0.00069 |
| 5 | diversity_selection | 8 | paired | +0.00095 | +0.00069 |
| 5 | dynamic_selection | 8 | paired | -0.05414 | -0.01913 |
| 5 | equal_weights | 8 | paired | -0.05075 | -0.01766 |
| 5 | exhaustive_selection | 8 | paired | +0.00095 | +0.00069 |
| 5 | forward_selection | 8 | paired | +0.00095 | +0.00069 |
| 5 | learned_weights | 8 | paired | +0.00095 | +0.00069 |
| 5 | stacking | 8 | paired | +0.08085 | +0.02295 |
| 5 | threshold | 8 | paired | +0.00095 | +0.00069 |
| 5 | top_k | 8 | paired | +0.00095 | +0.00069 |
| 6 | – | 4 | paired | -0.07225 | -0.02591 |
| 7 | backward_elimination | 4 | paired | +0.01200 | +0.00296 |
| 7 | best_party | 4 | paired | +0.01200 | +0.00296 |
| 7 | cost_aware | 4 | paired | +0.01200 | +0.00296 |
| 7 | diversity_selection | 4 | paired | +0.01200 | +0.00296 |
| 7 | dynamic_selection | 4 | paired | -0.06925 | -0.02428 |
| 7 | equal_weights | 4 | paired | -0.05687 | -0.02058 |
| 7 | exhaustive_selection | 4 | paired | +0.01200 | +0.00296 |
| 7 | forward_selection | 4 | paired | +0.01200 | +0.00296 |
| 7 | learned_weights | 4 | paired | +0.01200 | +0.00296 |
| 7 | stacking | 4 | paired | +0.06998 | +0.01599 |
| 7 | threshold | 4 | paired | +0.01200 | +0.00296 |
| 7 | top_k | 4 | paired | +0.01200 | +0.00296 |
| 9 | – | 1 | paired | -0.01944 | -0.00754 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05097 | -0.01883 |
| random_forest | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00250 | -0.00061 |
| random_forest | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04575 | -0.01544 |
| random_forest | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05453 | -0.01838 |
| random_forest | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07955 | +0.02085 |
| random_forest | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |
| random_forest | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00870 | +0.00248 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.4880 | 0.8350 | – | – | – |
| 2 | – | – | 16.0740 | – | backward_elimination 0.6660, best_party 0.6637, cost_aware 0.7553, diversity_selection 0.6423, dynamic_selection 1.3974, equal_weights 1.4770, exhaustive_selection 0.7619, forward_selection 0.6682, learned_weights 1.5490, stacking 1.4642, threshold 0.7614, top_k 0.6526 | 93126656 | – |
| 3 | – | – | 0.1537 | 1.1372 | – | 13541376 | – |
| 4 | – | – | 16.8798 | 0.8577 | – | – | – |
| 5 | – | – | 17.4536 | – | backward_elimination 0.7058, best_party 0.8128, cost_aware 0.7422, diversity_selection 0.7032, dynamic_selection 1.3510, equal_weights 1.4035, exhaustive_selection 0.7799, forward_selection 0.7477, learned_weights 1.3579, stacking 1.4368, threshold 0.7821, top_k 0.8653 | 99098624 | – |
| 6 | – | – | 0.1275 | 0.6532 | – | 12443648 | – |
| 7 | – | – | 18.3548 | – | backward_elimination 0.6424, best_party 0.6977, cost_aware 0.7292, diversity_selection 0.6559, dynamic_selection 1.5353, equal_weights 1.4258, exhaustive_selection 0.6263, forward_selection 0.6749, learned_weights 1.2476, stacking 1.3841, threshold 0.7356, top_k 0.6881 | 91795456 | – |
| 8 | – | – | 15.9228 | 1.0013 | – | – | – |
| 9 | – | – | 0.0993 | 0.6668 | – | 14454784 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
