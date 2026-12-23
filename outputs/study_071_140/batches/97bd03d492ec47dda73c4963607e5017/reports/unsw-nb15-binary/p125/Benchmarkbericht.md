# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 2 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89579 | 0.90444 |
| 3 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 4 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88288 | 0.89264 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89544 | 0.90350 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89620 | 0.90428 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89544 | 0.90350 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89567 | 0.90376 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89544 | 0.90350 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89305 | 0.90111 |
| 6 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89660 | 0.90488 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89580 | 0.90406 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89680 | 0.90499 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89580 | 0.90406 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89491 | 0.90307 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89785 | 0.90600 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89865 | 0.90666 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89746 | 0.90565 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89865 | 0.90666 |
| 9 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.89443 | 0.90264 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00497 | +0.00491 |
| 2 | – | 3 | paired | +0.00497 | +0.00548 |
| 4 | – | 6 | paired | -0.00741 | -0.00585 |
| 5 | backward_elimination | 3 | paired | +0.00224 | +0.00215 |
| 5 | best_party | 3 | paired | +0.00224 | +0.00215 |
| 5 | cost_aware | 3 | paired | +0.00224 | +0.00215 |
| 5 | diversity_selection | 3 | paired | +0.00462 | +0.00453 |
| 5 | dynamic_selection | 3 | paired | +0.00538 | +0.00532 |
| 5 | equal_weights | 3 | paired | +0.00462 | +0.00453 |
| 5 | exhaustive_selection | 3 | paired | +0.00224 | +0.00215 |
| 5 | forward_selection | 3 | paired | +0.00224 | +0.00215 |
| 5 | learned_weights | 3 | paired | +0.00224 | +0.00215 |
| 5 | stacking | 3 | paired | +0.00485 | +0.00480 |
| 5 | threshold | 3 | paired | +0.00462 | +0.00453 |
| 5 | top_k | 3 | paired | +0.00224 | +0.00215 |
| 8 | backward_elimination | 7 | paired | +0.00497 | +0.00491 |
| 8 | best_party | 7 | paired | +0.00497 | +0.00491 |
| 8 | cost_aware | 7 | paired | +0.00497 | +0.00491 |
| 8 | diversity_selection | 7 | paired | +0.00497 | +0.00491 |
| 8 | dynamic_selection | 7 | paired | +0.00665 | +0.00671 |
| 8 | equal_weights | 7 | paired | +0.00586 | +0.00590 |
| 8 | exhaustive_selection | 7 | paired | +0.00497 | +0.00491 |
| 8 | forward_selection | 7 | paired | +0.00497 | +0.00491 |
| 8 | learned_weights | 7 | paired | +0.00497 | +0.00491 |
| 8 | stacking | 7 | paired | +0.00686 | +0.00683 |
| 8 | threshold | 7 | paired | +0.00586 | +0.00590 |
| 8 | top_k | 7 | paired | +0.00497 | +0.00491 |
| 9 | backward_elimination | 6 | paired | +0.00415 | +0.00414 |
| 9 | best_party | 6 | paired | +0.00415 | +0.00414 |
| 9 | cost_aware | 6 | paired | +0.00415 | +0.00414 |
| 9 | diversity_selection | 6 | paired | +0.00415 | +0.00414 |
| 9 | dynamic_selection | 6 | paired | +0.00756 | +0.00751 |
| 9 | equal_weights | 6 | paired | +0.00836 | +0.00817 |
| 9 | exhaustive_selection | 6 | paired | +0.00415 | +0.00414 |
| 9 | forward_selection | 6 | paired | +0.00415 | +0.00414 |
| 9 | learned_weights | 6 | paired | +0.00415 | +0.00414 |
| 9 | stacking | 6 | paired | +0.00717 | +0.00715 |
| 9 | threshold | 6 | paired | +0.00836 | +0.00817 |
| 9 | top_k | 6 | paired | +0.00415 | +0.00414 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00628 | +0.00620 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00084 | +0.00151 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00628 | +0.00620 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00653 | +0.00651 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00458 | +0.00453 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00630 | +0.00626 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00378 | +0.00373 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0103 | 0.4680 | – | – | – |
| 2 | – | – | 0.0098 | 0.4645 | – | – | – |
| 3 | – | – | 2.2817 | 0.5437 | – | – | – |
| 4 | – | – | 0.0098 | 0.4792 | – | – | – |
| 5 | – | – | 2.1593 | – | backward_elimination 0.4458, best_party 0.4461, cost_aware 0.4198, diversity_selection 0.8048, dynamic_selection 0.8527, equal_weights 0.8158, exhaustive_selection 0.4348, forward_selection 0.4028, learned_weights 0.8355, stacking 0.8361, threshold 0.8364, top_k 0.4376 | – | – |
| 6 | – | – | 2.2866 | 0.5330 | – | – | – |
| 7 | – | – | 2.3493 | 0.5240 | – | – | – |
| 8 | – | – | 2.1772 | – | backward_elimination 0.4489, best_party 0.4291, cost_aware 0.4068, diversity_selection 0.4286, dynamic_selection 0.8591, equal_weights 0.8106, exhaustive_selection 0.4302, forward_selection 0.4235, learned_weights 0.8323, stacking 0.8186, threshold 0.8021, top_k 0.3961 | – | – |
| 9 | – | – | 2.1076 | – | backward_elimination 0.4130, best_party 0.4135, cost_aware 0.4220, diversity_selection 0.4251, dynamic_selection 0.8096, equal_weights 0.8164, exhaustive_selection 0.3983, forward_selection 0.4001, learned_weights 0.7984, stacking 0.7945, threshold 0.8166, top_k 0.4008 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
