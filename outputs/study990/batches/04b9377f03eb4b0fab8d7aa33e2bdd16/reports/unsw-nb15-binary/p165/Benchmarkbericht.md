# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86967 | 0.87957 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88712 | 0.89621 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87697 | 0.88622 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87697 | 0.88622 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88712 | 0.89621 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88716 | 0.89632 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88696 | 0.89599 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88712 | 0.89621 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88712 | 0.89621 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88507 | 0.89402 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.89033 | 0.89937 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88696 | 0.89599 |
| 2 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88712 | 0.89621 |
| 3 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86951 | 0.87798 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88293 | 0.89212 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88293 | 0.89212 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86861 | 0.87732 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88774 | 0.89819 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86951 | 0.87798 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86951 | 0.87798 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86951 | 0.87798 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88306 | 0.89224 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88731 | 0.89650 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88794 | 0.89830 |
| 4 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86951 | 0.87798 |
| 5 | unsw-nb15-binary | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |
| 6 | unsw-nb15-binary | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71891 | 0.72106 |
| 7 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87594 | 0.88496 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86713 | 0.87641 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86713 | 0.87641 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87802 | 0.88756 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87543 | 0.88469 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87802 | 0.88756 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87594 | 0.88496 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87594 | 0.88496 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86799 | 0.87718 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87642 | 0.88603 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87594 | 0.88496 |
| 8 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87594 | 0.88496 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00336 | -0.00188 |
| 2 | backward_elimination | 9 | paired | +0.01409 | +0.01477 |
| 2 | best_party | 9 | paired | +0.00394 | +0.00477 |
| 2 | cost_aware | 9 | paired | +0.00394 | +0.00477 |
| 2 | diversity_selection | 9 | paired | +0.01409 | +0.01477 |
| 2 | dynamic_selection | 9 | paired | +0.01413 | +0.01487 |
| 2 | equal_weights | 9 | paired | +0.01393 | +0.01454 |
| 2 | exhaustive_selection | 9 | paired | +0.01409 | +0.01477 |
| 2 | forward_selection | 9 | paired | +0.01409 | +0.01477 |
| 2 | learned_weights | 9 | paired | +0.01204 | +0.01258 |
| 2 | stacking | 9 | paired | +0.01730 | +0.01793 |
| 2 | threshold | 9 | paired | +0.01393 | +0.01454 |
| 2 | top_k | 9 | paired | +0.01409 | +0.01477 |
| 4 | backward_elimination | 7 | paired | -0.00743 | -0.00751 |
| 4 | best_party | 7 | paired | +0.00599 | +0.00663 |
| 4 | cost_aware | 7 | paired | +0.00599 | +0.00663 |
| 4 | diversity_selection | 7 | paired | -0.00833 | -0.00817 |
| 4 | dynamic_selection | 7 | paired | +0.01080 | +0.01270 |
| 4 | equal_weights | 7 | paired | -0.00743 | -0.00751 |
| 4 | exhaustive_selection | 7 | paired | -0.00743 | -0.00751 |
| 4 | forward_selection | 7 | paired | -0.00743 | -0.00751 |
| 4 | learned_weights | 7 | paired | +0.00612 | +0.00675 |
| 4 | stacking | 7 | paired | +0.01037 | +0.01101 |
| 4 | threshold | 7 | paired | +0.01100 | +0.01280 |
| 4 | top_k | 7 | paired | -0.00743 | -0.00751 |
| 5 | – | 3 | paired | -0.47443 | -0.20738 |
| 6 | – | 7 | paired | -0.15803 | -0.16443 |
| 8 | backward_elimination | 3 | paired | -0.00348 | -0.00305 |
| 8 | best_party | 3 | paired | -0.01229 | -0.01159 |
| 8 | cost_aware | 3 | paired | -0.01229 | -0.01159 |
| 8 | diversity_selection | 3 | paired | -0.00140 | -0.00044 |
| 8 | dynamic_selection | 3 | paired | -0.00399 | -0.00331 |
| 8 | equal_weights | 3 | paired | -0.00140 | -0.00044 |
| 8 | exhaustive_selection | 3 | paired | -0.00348 | -0.00305 |
| 8 | forward_selection | 3 | paired | -0.00348 | -0.00305 |
| 8 | learned_weights | 3 | paired | -0.01143 | -0.01082 |
| 8 | stacking | 3 | paired | -0.00300 | -0.00197 |
| 8 | threshold | 3 | paired | -0.00348 | -0.00305 |
| 8 | top_k | 3 | paired | -0.00348 | -0.00305 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21194 | -0.12456 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00715 | +0.00810 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00106 | +0.00140 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00145 | +0.00205 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00224 | +0.00283 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00079 | -0.00006 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00079 | -0.00006 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00106 | +0.00140 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00822 | +0.00899 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00106 | +0.00140 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00106 | +0.00140 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00698 | +0.00809 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00170 | +0.00220 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0554 | 1.9034 | – | 2637824 | – |
| 2 | – | – | 377.8188 | – | backward_elimination 2.4293, best_party 1.3501, cost_aware 1.4133, diversity_selection 2.0259, dynamic_selection 4.4188, equal_weights 4.5996, exhaustive_selection 2.7286, forward_selection 1.8787, learned_weights 4.9034, stacking 3.9521, threshold 6.5029, top_k 3.3490 | 25948160 | – |
| 3 | – | – | 168.4220 | 2.0682 | – | – | – |
| 4 | – | – | 367.7699 | – | backward_elimination 5.1130, best_party 1.5924, cost_aware 1.4432, diversity_selection 3.4622, dynamic_selection 3.2946, equal_weights 3.9588, exhaustive_selection 3.2222, forward_selection 3.5416, learned_weights 3.8451, stacking 3.6736, threshold 3.3360, top_k 3.9937 | 23543808 | – |
| 5 | – | – | 0.0948 | 1.6692 | – | 5038080 | – |
| 6 | – | – | 0.0791 | 1.4888 | – | 4341760 | – |
| 7 | – | – | 171.1896 | 2.7950 | – | – | – |
| 8 | – | – | 234.9799 | – | backward_elimination 2.9168, best_party 1.0940, cost_aware 1.1371, diversity_selection 4.7066, dynamic_selection 4.6443, equal_weights 4.5823, exhaustive_selection 2.9107, forward_selection 2.8809, learned_weights 3.9345, stacking 3.2583, threshold 2.5917, top_k 2.2755 | 24670208 | – |
| 9 | – | – | 163.0376 | 1.9566 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
