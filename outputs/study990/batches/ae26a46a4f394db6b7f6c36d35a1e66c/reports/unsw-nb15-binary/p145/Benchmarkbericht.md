# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90042 | 0.90841 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89397 | 0.90227 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89397 | 0.90227 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90042 | 0.90841 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90676 | 0.91497 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90586 | 0.91394 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90042 | 0.90841 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90042 | 0.90841 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89527 | 0.90351 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90594 | 0.91397 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90586 | 0.91394 |
| 2 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90042 | 0.90841 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.87381 | 0.88404 |
| 4 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.88074 | 0.88972 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89883 | 0.90692 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89317 | 0.90161 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89780 | 0.90612 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89883 | 0.90692 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90541 | 0.91376 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90524 | 0.91355 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89883 | 0.90692 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89883 | 0.90692 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89731 | 0.90546 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90597 | 0.91417 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90524 | 0.91355 |
| 6 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89883 | 0.90692 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89992 | 0.90839 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89407 | 0.90233 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89407 | 0.90233 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89992 | 0.90839 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90491 | 0.91349 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90454 | 0.91300 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89992 | 0.90839 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89992 | 0.90839 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89414 | 0.90240 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90156 | 0.90988 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.90454 | 0.91300 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89786 | 0.90611 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.89407 | 0.90233 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00961 | +0.00944 |
| 2 | best_party | 1 | paired | +0.00315 | +0.00331 |
| 2 | cost_aware | 1 | paired | +0.00315 | +0.00331 |
| 2 | diversity_selection | 1 | paired | +0.00961 | +0.00944 |
| 2 | dynamic_selection | 1 | paired | +0.01594 | +0.01601 |
| 2 | equal_weights | 1 | paired | +0.01504 | +0.01498 |
| 2 | exhaustive_selection | 1 | paired | +0.00961 | +0.00944 |
| 2 | forward_selection | 1 | paired | +0.00961 | +0.00944 |
| 2 | learned_weights | 1 | paired | +0.00446 | +0.00455 |
| 2 | stacking | 1 | paired | +0.01512 | +0.01501 |
| 2 | threshold | 1 | paired | +0.01504 | +0.01498 |
| 2 | top_k | 1 | paired | +0.00961 | +0.00944 |
| 3 | – | 5 | paired | -0.01647 | -0.01446 |
| 4 | – | 1 | paired | -0.01008 | -0.00924 |
| 6 | backward_elimination | 5 | paired | +0.00855 | +0.00843 |
| 6 | best_party | 5 | paired | +0.00288 | +0.00312 |
| 6 | cost_aware | 5 | paired | +0.00751 | +0.00763 |
| 6 | diversity_selection | 5 | paired | +0.00855 | +0.00843 |
| 6 | dynamic_selection | 5 | paired | +0.01513 | +0.01526 |
| 6 | equal_weights | 5 | paired | +0.01496 | +0.01505 |
| 6 | exhaustive_selection | 5 | paired | +0.00855 | +0.00843 |
| 6 | forward_selection | 5 | paired | +0.00855 | +0.00843 |
| 6 | learned_weights | 5 | paired | +0.00702 | +0.00696 |
| 6 | stacking | 5 | paired | +0.01569 | +0.01567 |
| 6 | threshold | 5 | paired | +0.01496 | +0.01505 |
| 6 | top_k | 5 | paired | +0.00855 | +0.00843 |
| 8 | backward_elimination | 7 | paired | +0.00997 | +0.01023 |
| 8 | best_party | 7 | paired | +0.00412 | +0.00416 |
| 8 | cost_aware | 7 | paired | +0.00412 | +0.00416 |
| 8 | diversity_selection | 7 | paired | +0.00997 | +0.01023 |
| 8 | dynamic_selection | 7 | paired | +0.01497 | +0.01532 |
| 8 | equal_weights | 7 | paired | +0.01460 | +0.01483 |
| 8 | exhaustive_selection | 7 | paired | +0.00997 | +0.01023 |
| 8 | forward_selection | 7 | paired | +0.00997 | +0.01023 |
| 8 | learned_weights | 7 | paired | +0.00419 | +0.00423 |
| 8 | stacking | 7 | paired | +0.01161 | +0.01172 |
| 8 | threshold | 7 | paired | +0.01460 | +0.01483 |
| 8 | top_k | 7 | paired | +0.00792 | +0.00795 |
| 9 | – | 7 | paired | +0.00412 | +0.00416 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01534 | +0.01553 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01414 | +0.01413 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00493 | +0.00503 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01487 | +0.01495 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00747 | -0.00651 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00937 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00869 | +0.00861 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00937 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00937 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00938 | +0.00937 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01487 | +0.01495 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00339 | +0.00353 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00522 | +0.00525 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4697 | 2.1057 | – | – | – |
| 2 | – | – | 6.9198 | – | backward_elimination 4.0922, best_party 1.1873, cost_aware 1.4514, diversity_selection 3.9844, dynamic_selection 7.6833, equal_weights 8.6731, exhaustive_selection 4.7972, forward_selection 4.1479, learned_weights 7.6673, stacking 7.0663, threshold 7.3659, top_k 3.7639 | 22765568 | – |
| 3 | – | – | 0.1259 | 1.8228 | – | 4345856 | – |
| 4 | – | – | 0.0924 | 1.6213 | – | 3571712 | – |
| 5 | – | – | 5.2039 | 1.6090 | – | – | – |
| 6 | – | – | 7.1960 | – | backward_elimination 3.7015, best_party 1.1092, cost_aware 2.0198, diversity_selection 3.3879, dynamic_selection 5.8214, equal_weights 6.8575, exhaustive_selection 5.4679, forward_selection 4.9399, learned_weights 8.4487, stacking 6.4499, threshold 7.2742, top_k 3.6277 | 25382912 | – |
| 7 | – | – | 6.7480 | 2.8071 | – | – | – |
| 8 | – | – | 8.1769 | – | backward_elimination 2.3923, best_party 1.9439, cost_aware 1.6984, diversity_selection 2.8268, dynamic_selection 7.7167, equal_weights 7.6660, exhaustive_selection 3.0501, forward_selection 2.8108, learned_weights 6.5141, stacking 6.7750, threshold 5.9557, top_k 2.3494 | 26071040 | – |
| 9 | – | – | 0.1423 | 2.4547 | – | 4157440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
