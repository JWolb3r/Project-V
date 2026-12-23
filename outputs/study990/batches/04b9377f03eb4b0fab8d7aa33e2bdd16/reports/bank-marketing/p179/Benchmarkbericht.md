# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 2 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57016 | 0.88864 |
| 2 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60340 | 0.88931 |
| 2 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 2 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 3 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60194 | 0.89130 |
| 3 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60236 | 0.89119 |
| 3 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 3 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60387 | 0.89108 |
| 4 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 5 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60355 | 0.88897 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |
| 9 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.03380 | +0.01294 |
| 2 | backward_elimination | 6 | paired | +0.13461 | +0.00597 |
| 2 | best_party | 6 | paired | +0.13461 | +0.00597 |
| 2 | cost_aware | 6 | paired | +0.13461 | +0.00597 |
| 2 | diversity_selection | 6 | paired | +0.13461 | +0.00597 |
| 2 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 2 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 2 | exhaustive_selection | 6 | paired | +0.13461 | +0.00597 |
| 2 | forward_selection | 6 | paired | +0.13461 | +0.00597 |
| 2 | learned_weights | 6 | paired | +0.10122 | +0.00564 |
| 2 | stacking | 6 | paired | +0.13447 | +0.00630 |
| 2 | threshold | 6 | paired | +0.13461 | +0.00597 |
| 2 | top_k | 6 | paired | +0.13461 | +0.00597 |
| 3 | backward_elimination | 4 | paired | -0.03380 | +0.01294 |
| 3 | best_party | 4 | paired | -0.03380 | +0.01294 |
| 3 | cost_aware | 4 | paired | -0.03380 | +0.01294 |
| 3 | diversity_selection | 4 | paired | -0.03380 | +0.01294 |
| 3 | dynamic_selection | 4 | paired | -0.16873 | +0.00487 |
| 3 | equal_weights | 4 | paired | -0.16873 | +0.00487 |
| 3 | exhaustive_selection | 4 | paired | -0.03380 | +0.01294 |
| 3 | forward_selection | 4 | paired | -0.03380 | +0.01294 |
| 3 | learned_weights | 4 | paired | -0.03572 | +0.01316 |
| 3 | stacking | 4 | paired | -0.03530 | +0.01305 |
| 3 | threshold | 4 | paired | -0.03380 | +0.01294 |
| 3 | top_k | 4 | paired | -0.03380 | +0.01294 |
| 5 | – | 6 | paired | +0.13461 | +0.00597 |
| 7 | backward_elimination | 8 | paired | -0.16492 | +0.00608 |
| 7 | best_party | 8 | paired | -0.16492 | +0.00608 |
| 7 | cost_aware | 8 | paired | -0.16492 | +0.00608 |
| 7 | diversity_selection | 8 | paired | -0.16492 | +0.00608 |
| 7 | dynamic_selection | 8 | paired | -0.16492 | +0.00608 |
| 7 | equal_weights | 8 | paired | -0.16492 | +0.00608 |
| 7 | exhaustive_selection | 8 | paired | -0.16492 | +0.00608 |
| 7 | forward_selection | 8 | paired | -0.16492 | +0.00608 |
| 7 | learned_weights | 8 | paired | -0.16492 | +0.00608 |
| 7 | stacking | 8 | paired | -0.16492 | +0.00608 |
| 7 | threshold | 8 | paired | -0.16492 | +0.00608 |
| 7 | top_k | 8 | paired | -0.16492 | +0.00608 |
| 9 | – | 8 | paired | -0.16492 | +0.00608 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02192 | +0.00848 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.03314 | +0.00829 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11122 | +0.00365 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02137 | +0.00833 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0197 | 0.0372 | – | 1122304 | – |
| 2 | – | – | 107.8861 | – | backward_elimination 0.0241, best_party 0.0248, cost_aware 0.0214, diversity_selection 0.0245, dynamic_selection 0.1307, equal_weights 0.1118, exhaustive_selection 0.0316, forward_selection 0.0233, learned_weights 0.1288, stacking 0.1216, threshold 0.0344, top_k 0.0249 | 6291456 | – |
| 3 | – | – | 26.2824 | – | backward_elimination 0.0262, best_party 0.0289, cost_aware 0.0436, diversity_selection 0.0274, dynamic_selection 0.1331, equal_weights 0.2203, exhaustive_selection 0.0338, forward_selection 0.0360, learned_weights 0.1913, stacking 0.1749, threshold 0.0399, top_k 0.0333 | 5439488 | – |
| 4 | – | – | 29.2217 | 0.0709 | – | – | – |
| 5 | – | – | 0.0194 | 0.0386 | – | 167936 | – |
| 6 | – | – | 0.4181 | 0.0832 | – | – | – |
| 7 | – | – | 1.5178 | – | backward_elimination 0.0330, best_party 0.0225, cost_aware 0.0225, diversity_selection 0.0318, dynamic_selection 0.1487, equal_weights 0.1667, exhaustive_selection 0.0280, forward_selection 0.0295, learned_weights 0.1411, stacking 0.1353, threshold 0.1561, top_k 0.0267 | 6230016 | – |
| 8 | – | – | 27.1199 | 0.0676 | – | – | – |
| 9 | – | – | 0.0183 | 0.0434 | – | 28672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
