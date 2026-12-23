# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89496 | 0.90309 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89621 | 0.90434 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89496 | 0.90309 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89593 | 0.90404 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89496 | 0.90309 |
| 1 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90268 | 0.91094 |
| 4 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89299 | 0.90110 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88533 | 0.89362 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88533 | 0.89362 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89733 | 0.90542 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88943 | 0.89759 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89889 | 0.90706 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89599 | 0.90405 |
| 6 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 7 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.90685 | 0.91507 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88666 | 0.89544 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88666 | 0.89544 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89701 | 0.90514 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88821 | 0.89688 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89815 | 0.90648 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 8 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89637 | 0.90441 |
| 9 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00305 | +0.00293 |
| 1 | best_party | 9 | paired | +0.00305 | +0.00293 |
| 1 | cost_aware | 9 | paired | +0.00305 | +0.00293 |
| 1 | diversity_selection | 9 | paired | +0.00502 | +0.00492 |
| 1 | dynamic_selection | 9 | paired | +0.00627 | +0.00618 |
| 1 | equal_weights | 9 | paired | +0.00502 | +0.00492 |
| 1 | exhaustive_selection | 9 | paired | +0.00305 | +0.00293 |
| 1 | forward_selection | 9 | paired | +0.00305 | +0.00293 |
| 1 | learned_weights | 9 | paired | +0.00305 | +0.00293 |
| 1 | stacking | 9 | paired | +0.00598 | +0.00588 |
| 1 | threshold | 9 | paired | +0.00502 | +0.00492 |
| 1 | top_k | 9 | paired | +0.00305 | +0.00293 |
| 3 | – | 6 | paired | +0.01239 | +0.01245 |
| 4 | – | 9 | paired | +0.00305 | +0.00293 |
| 5 | backward_elimination | 2 | paired | +0.00517 | +0.00509 |
| 5 | best_party | 2 | paired | -0.00549 | -0.00534 |
| 5 | cost_aware | 2 | paired | -0.00549 | -0.00534 |
| 5 | diversity_selection | 2 | paired | +0.00517 | +0.00509 |
| 5 | dynamic_selection | 2 | paired | +0.00651 | +0.00646 |
| 5 | equal_weights | 2 | paired | +0.00517 | +0.00509 |
| 5 | exhaustive_selection | 2 | paired | +0.00517 | +0.00509 |
| 5 | forward_selection | 2 | paired | +0.00517 | +0.00509 |
| 5 | learned_weights | 2 | paired | -0.00138 | -0.00137 |
| 5 | stacking | 2 | paired | +0.00807 | +0.00809 |
| 5 | threshold | 2 | paired | +0.00517 | +0.00509 |
| 5 | top_k | 2 | paired | +0.00517 | +0.00509 |
| 7 | – | 2 | paired | +0.01604 | +0.01611 |
| 8 | backward_elimination | 6 | paired | +0.00608 | +0.00592 |
| 8 | best_party | 6 | paired | -0.00363 | -0.00305 |
| 8 | cost_aware | 6 | paired | -0.00363 | -0.00305 |
| 8 | diversity_selection | 6 | paired | +0.00608 | +0.00592 |
| 8 | dynamic_selection | 6 | paired | +0.00673 | +0.00665 |
| 8 | equal_weights | 6 | paired | +0.00608 | +0.00592 |
| 8 | exhaustive_selection | 6 | paired | +0.00608 | +0.00592 |
| 8 | forward_selection | 6 | paired | +0.00608 | +0.00592 |
| 8 | learned_weights | 6 | paired | -0.00207 | -0.00162 |
| 8 | stacking | 6 | paired | +0.00787 | +0.00798 |
| 8 | threshold | 6 | paired | +0.00608 | +0.00592 |
| 8 | top_k | 6 | paired | +0.00608 | +0.00592 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00543 | +0.00531 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00202 | -0.00182 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00477 | +0.00465 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00477 | +0.00465 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00731 | +0.00732 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00014 | -0.00002 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00477 | +0.00465 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00543 | +0.00531 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00650 | +0.00643 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00477 | +0.00465 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00543 | +0.00531 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01049 | +0.01050 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00202 | -0.00182 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.1957 | – | backward_elimination 0.4800, best_party 0.4407, cost_aware 0.4371, diversity_selection 0.8728, dynamic_selection 0.9147, equal_weights 0.8621, exhaustive_selection 0.4107, forward_selection 0.4411, learned_weights 0.8884, stacking 0.8860, threshold 0.8457, top_k 0.4417 | – | – |
| 2 | – | – | 2.4737 | 0.6108 | – | – | – |
| 3 | – | – | 0.0104 | 0.5270 | – | – | – |
| 4 | – | – | 0.0101 | 0.5191 | – | – | – |
| 5 | – | – | 2.2595 | – | backward_elimination 0.9788, best_party 0.4386, cost_aware 0.4026, diversity_selection 0.8530, dynamic_selection 0.8555, equal_weights 0.8364, exhaustive_selection 0.8514, forward_selection 0.9037, learned_weights 0.8241, stacking 0.8172, threshold 0.8188, top_k 0.8291 | – | – |
| 6 | – | – | 2.4813 | 0.5961 | – | – | – |
| 7 | – | – | 0.0113 | 0.5418 | – | – | – |
| 8 | – | – | 2.1979 | – | backward_elimination 0.8097, best_party 0.4030, cost_aware 0.4025, diversity_selection 0.8209, dynamic_selection 0.8345, equal_weights 0.8403, exhaustive_selection 0.8073, forward_selection 0.8197, learned_weights 0.8095, stacking 0.8051, threshold 0.8331, top_k 0.8529 | – | – |
| 9 | – | – | 2.4037 | 0.5318 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
