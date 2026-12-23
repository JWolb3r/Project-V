# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29631 | 0.56185 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23487 | 0.54326 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23593 | 0.54380 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29623 | 0.56142 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38397 | 0.58803 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27874 | 0.55590 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31816 | 0.56498 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27373 | 0.54766 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23372 | 0.53949 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23378 | 0.53944 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31721 | 0.56273 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38804 | 0.58779 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 4 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32161 | 0.56361 |
| 5 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23913 | 0.54370 |
| 6 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31244 | 0.56996 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23478 | 0.54269 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23499 | 0.54279 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27751 | 0.55648 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38573 | 0.58683 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25250 | 0.54880 |
| 7 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.32275 | 0.56840 |
| 8 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30640 | 0.56454 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28603 | 0.55348 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00572 | -0.00498 |
| 2 | best_party | 6 | paired | +0.00572 | -0.00498 |
| 2 | cost_aware | 6 | paired | +0.00572 | -0.00498 |
| 2 | diversity_selection | 6 | paired | +0.00572 | -0.00498 |
| 2 | dynamic_selection | 6 | paired | -0.07757 | -0.02670 |
| 2 | equal_weights | 6 | paired | -0.07651 | -0.02616 |
| 2 | exhaustive_selection | 6 | paired | +0.00572 | -0.00498 |
| 2 | forward_selection | 6 | paired | +0.00572 | -0.00498 |
| 2 | learned_weights | 6 | paired | -0.01621 | -0.00854 |
| 2 | stacking | 6 | paired | +0.07153 | +0.01806 |
| 2 | threshold | 6 | paired | -0.03370 | -0.01407 |
| 2 | top_k | 6 | paired | +0.00572 | -0.00498 |
| 3 | – | 8 | paired | -0.03267 | -0.01688 |
| 4 | backward_elimination | 8 | paired | +0.01521 | -0.00093 |
| 4 | best_party | 8 | paired | +0.01521 | -0.00093 |
| 4 | cost_aware | 8 | paired | +0.01521 | -0.00093 |
| 4 | diversity_selection | 8 | paired | +0.01521 | -0.00093 |
| 4 | dynamic_selection | 8 | paired | -0.07269 | -0.02505 |
| 4 | equal_weights | 8 | paired | -0.07262 | -0.02510 |
| 4 | exhaustive_selection | 8 | paired | +0.01521 | -0.00093 |
| 4 | forward_selection | 8 | paired | +0.01521 | -0.00093 |
| 4 | learned_weights | 8 | paired | +0.01081 | -0.00181 |
| 4 | stacking | 8 | paired | +0.08164 | +0.02324 |
| 4 | threshold | 8 | paired | +0.01521 | -0.00093 |
| 4 | top_k | 8 | paired | +0.01521 | -0.00093 |
| 5 | – | 6 | paired | -0.07331 | -0.02626 |
| 7 | backward_elimination | 1 | paired | +0.02645 | +0.00655 |
| 7 | best_party | 1 | paired | +0.02645 | +0.00655 |
| 7 | cost_aware | 1 | paired | +0.02645 | +0.00655 |
| 7 | diversity_selection | 1 | paired | +0.02645 | +0.00655 |
| 7 | dynamic_selection | 1 | paired | -0.06152 | -0.01916 |
| 7 | equal_weights | 1 | paired | -0.06132 | -0.01906 |
| 7 | exhaustive_selection | 1 | paired | +0.02645 | +0.00655 |
| 7 | forward_selection | 1 | paired | +0.02645 | +0.00655 |
| 7 | learned_weights | 1 | paired | -0.01880 | -0.00537 |
| 7 | stacking | 1 | paired | +0.08942 | +0.02498 |
| 7 | threshold | 1 | paired | -0.04381 | -0.01305 |
| 7 | top_k | 1 | paired | +0.02645 | +0.00655 |
| 9 | – | 1 | paired | -0.01028 | -0.00837 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07059 | -0.02364 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08086 | +0.02209 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03875 | -0.01717 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02077 | -0.00935 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00807 | -0.00524 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01579 | +0.00021 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07015 | -0.02344 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.0485 | 0.4183 | – | – | – |
| 2 | – | – | 14.5638 | – | backward_elimination 0.2259, best_party 0.2240, cost_aware 0.2150, diversity_selection 0.2076, dynamic_selection 1.1425, equal_weights 1.1349, exhaustive_selection 0.2033, forward_selection 0.2014, learned_weights 1.1603, stacking 1.0443, threshold 0.3794, top_k 0.1749 | – | – |
| 3 | – | – | 0.0450 | 0.2949 | – | – | – |
| 4 | – | – | 15.7377 | – | backward_elimination 0.2251, best_party 0.2201, cost_aware 0.2173, diversity_selection 0.2205, dynamic_selection 1.0138, equal_weights 1.0087, exhaustive_selection 0.2181, forward_selection 0.2184, learned_weights 1.0080, stacking 1.0057, threshold 0.2194, top_k 0.2263 | – | – |
| 5 | – | – | 0.0365 | 0.2524 | – | – | – |
| 6 | – | – | 7.9137 | 0.4210 | – | – | – |
| 7 | – | – | 14.5918 | – | backward_elimination 0.2128, best_party 0.2060, cost_aware 0.2076, diversity_selection 0.2069, dynamic_selection 0.9761, equal_weights 1.0158, exhaustive_selection 0.2468, forward_selection 0.2301, learned_weights 1.1493, stacking 1.1223, threshold 0.7027, top_k 0.2320 | – | – |
| 8 | – | – | 7.6050 | 0.4393 | – | – | – |
| 9 | – | – | 0.0387 | 0.2710 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
