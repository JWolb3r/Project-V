# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89113 | 0.90195 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89116 | 0.89915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88372 | 0.89242 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88372 | 0.89242 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89116 | 0.89915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90126 | 0.90960 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90084 | 0.90915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89116 | 0.89915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89116 | 0.89915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88396 | 0.89264 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89681 | 0.90493 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90084 | 0.90915 |
| 3 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89273 | 0.90073 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88598 | 0.89496 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89568 | 0.90381 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89269 | 0.90112 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89269 | 0.90112 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89660 | 0.90456 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90136 | 0.90967 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90070 | 0.90892 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89660 | 0.90456 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89660 | 0.90456 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89309 | 0.90148 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90311 | 0.91116 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90070 | 0.90892 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89603 | 0.90411 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88445 | 0.89552 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90510 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.88609 | 0.89496 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90510 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90510 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90668 | 0.91534 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90588 | 0.91454 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90510 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89653 | 0.90510 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89590 | 0.90410 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90274 | 0.91102 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90588 | 0.91454 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89872 | 0.90678 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00118 | +0.00379 |
| 3 | backward_elimination | 4 | paired | +0.00088 | +0.00065 |
| 3 | best_party | 4 | paired | -0.00657 | -0.00608 |
| 3 | cost_aware | 4 | paired | -0.00657 | -0.00608 |
| 3 | diversity_selection | 4 | paired | +0.00088 | +0.00065 |
| 3 | dynamic_selection | 4 | paired | +0.01098 | +0.01110 |
| 3 | equal_weights | 4 | paired | +0.01055 | +0.01065 |
| 3 | exhaustive_selection | 4 | paired | +0.00088 | +0.00065 |
| 3 | forward_selection | 4 | paired | +0.00088 | +0.00065 |
| 3 | learned_weights | 4 | paired | -0.00633 | -0.00586 |
| 3 | stacking | 4 | paired | +0.00653 | +0.00643 |
| 3 | threshold | 4 | paired | +0.01055 | +0.01065 |
| 3 | top_k | 4 | paired | +0.00244 | +0.00224 |
| 5 | – | 4 | paired | -0.00430 | -0.00354 |
| 6 | backward_elimination | 2 | paired | +0.00487 | +0.00485 |
| 6 | best_party | 2 | paired | +0.00188 | +0.00216 |
| 6 | cost_aware | 2 | paired | +0.00188 | +0.00216 |
| 6 | diversity_selection | 2 | paired | +0.00578 | +0.00560 |
| 6 | dynamic_selection | 2 | paired | +0.01055 | +0.01070 |
| 6 | equal_weights | 2 | paired | +0.00988 | +0.00996 |
| 6 | exhaustive_selection | 2 | paired | +0.00578 | +0.00560 |
| 6 | forward_selection | 2 | paired | +0.00578 | +0.00560 |
| 6 | learned_weights | 2 | paired | +0.00227 | +0.00252 |
| 6 | stacking | 2 | paired | +0.01229 | +0.01220 |
| 6 | threshold | 2 | paired | +0.00988 | +0.00996 |
| 6 | top_k | 2 | paired | +0.00521 | +0.00514 |
| 8 | – | 2 | paired | -0.00637 | -0.00344 |
| 9 | backward_elimination | 7 | paired | +0.00658 | +0.00694 |
| 9 | best_party | 7 | paired | -0.00386 | -0.00321 |
| 9 | cost_aware | 7 | paired | +0.00658 | +0.00694 |
| 9 | diversity_selection | 7 | paired | +0.00658 | +0.00694 |
| 9 | dynamic_selection | 7 | paired | +0.01673 | +0.01717 |
| 9 | equal_weights | 7 | paired | +0.01593 | +0.01637 |
| 9 | exhaustive_selection | 7 | paired | +0.00658 | +0.00694 |
| 9 | forward_selection | 7 | paired | +0.00658 | +0.00694 |
| 9 | learned_weights | 7 | paired | +0.00596 | +0.00594 |
| 9 | stacking | 7 | paired | +0.01279 | +0.01286 |
| 9 | threshold | 7 | paired | +0.01593 | +0.01637 |
| 9 | top_k | 7 | paired | +0.00877 | +0.00862 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01212 | +0.01233 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00316 | -0.00106 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01054 | +0.01050 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00063 | +0.00087 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01212 | +0.01233 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00063 | +0.00101 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00441 | +0.00440 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00411 | +0.00414 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00441 | +0.00440 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00548 | +0.00533 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00441 | +0.00440 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00285 | -0.00237 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01275 | +0.01299 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1563 | 1.0769 | – | 3006464 | – |
| 2 | – | – | 5.5734 | 2.9216 | – | – | – |
| 3 | – | – | 7.9869 | – | backward_elimination 2.4255, best_party 1.3835, cost_aware 1.6920, diversity_selection 2.0827, dynamic_selection 4.5360, equal_weights 4.5664, exhaustive_selection 2.8979, forward_selection 2.0055, learned_weights 5.1125, stacking 5.2647, threshold 4.6316, top_k 2.2228 | 25120768 | – |
| 4 | – | – | 5.2181 | 1.5693 | – | – | – |
| 5 | – | – | 0.1445 | 0.8683 | – | 2686976 | – |
| 6 | – | – | 7.1564 | – | backward_elimination 2.8242, best_party 1.4816, cost_aware 1.3498, diversity_selection 1.6325, dynamic_selection 3.2122, equal_weights 3.1420, exhaustive_selection 1.8139, forward_selection 1.7544, learned_weights 4.3298, stacking 3.6946, threshold 4.2538, top_k 3.6071 | 24784896 | – |
| 7 | – | – | 7.6161 | 1.9977 | – | – | – |
| 8 | – | – | 0.0726 | 1.1520 | – | 2985984 | – |
| 9 | – | – | 8.3699 | – | backward_elimination 2.0585, best_party 1.1994, cost_aware 2.1617, diversity_selection 2.4013, dynamic_selection 5.0197, equal_weights 5.7746, exhaustive_selection 3.2420, forward_selection 2.3907, learned_weights 4.2473, stacking 4.4393, threshold 3.9029, top_k 2.0496 | 26542080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
