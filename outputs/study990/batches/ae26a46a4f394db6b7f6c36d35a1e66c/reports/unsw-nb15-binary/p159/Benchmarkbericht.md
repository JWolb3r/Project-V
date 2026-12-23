# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 2 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87838 | 0.88677 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88107 | 0.88948 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87838 | 0.88677 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87575 | 0.88406 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87762 | 0.88599 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87838 | 0.88677 |
| 3 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87581 | 0.88412 |
| 4 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 5 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86898 | 0.87740 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88287 | 0.89174 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86898 | 0.87740 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88964 | 0.89872 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89158 | 0.90068 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86898 | 0.87740 |
| 6 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88981 | 0.89891 |
| 7 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89339 | 0.90238 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89339 | 0.90238 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89097 | 0.89944 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89363 | 0.90248 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89682 | 0.90536 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 8 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.88900 | 0.89759 |
| 9 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.89339 | 0.90238 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.00277 | +0.00267 |
| 3 | backward_elimination | 7 | paired | +0.00277 | +0.00267 |
| 3 | best_party | 7 | paired | +0.00277 | +0.00267 |
| 3 | cost_aware | 7 | paired | +0.00277 | +0.00267 |
| 3 | diversity_selection | 7 | paired | +0.00535 | +0.00533 |
| 3 | dynamic_selection | 7 | paired | +0.00804 | +0.00803 |
| 3 | equal_weights | 7 | paired | +0.00535 | +0.00533 |
| 3 | exhaustive_selection | 7 | paired | +0.00277 | +0.00267 |
| 3 | forward_selection | 7 | paired | +0.00277 | +0.00267 |
| 3 | learned_weights | 7 | paired | +0.00272 | +0.00261 |
| 3 | stacking | 7 | paired | +0.00459 | +0.00454 |
| 3 | threshold | 7 | paired | +0.00535 | +0.00533 |
| 3 | top_k | 7 | paired | +0.00277 | +0.00267 |
| 4 | – | 2 | paired | +0.01039 | +0.01090 |
| 6 | backward_elimination | 2 | paired | +0.01039 | +0.01090 |
| 6 | best_party | 2 | paired | +0.01039 | +0.01090 |
| 6 | cost_aware | 2 | paired | +0.01039 | +0.01090 |
| 6 | diversity_selection | 2 | paired | -0.01044 | -0.01060 |
| 6 | dynamic_selection | 2 | paired | +0.00345 | +0.00374 |
| 6 | equal_weights | 2 | paired | -0.01044 | -0.01060 |
| 6 | exhaustive_selection | 2 | paired | +0.01039 | +0.01090 |
| 6 | forward_selection | 2 | paired | +0.01039 | +0.01090 |
| 6 | learned_weights | 2 | paired | +0.01022 | +0.01072 |
| 6 | stacking | 2 | paired | +0.01216 | +0.01268 |
| 6 | threshold | 2 | paired | -0.01044 | -0.01060 |
| 6 | top_k | 2 | paired | +0.01039 | +0.01090 |
| 8 | backward_elimination | 5 | paired | +0.01206 | +0.01210 |
| 8 | best_party | 5 | paired | +0.01645 | +0.01689 |
| 8 | cost_aware | 5 | paired | +0.01645 | +0.01689 |
| 8 | diversity_selection | 5 | paired | +0.01206 | +0.01210 |
| 8 | dynamic_selection | 5 | paired | +0.01403 | +0.01394 |
| 8 | equal_weights | 5 | paired | +0.01206 | +0.01210 |
| 8 | exhaustive_selection | 5 | paired | +0.01206 | +0.01210 |
| 8 | forward_selection | 5 | paired | +0.01206 | +0.01210 |
| 8 | learned_weights | 5 | paired | +0.01669 | +0.01698 |
| 8 | stacking | 5 | paired | +0.01988 | +0.01986 |
| 8 | threshold | 5 | paired | +0.01206 | +0.01210 |
| 8 | top_k | 5 | paired | +0.01206 | +0.01210 |
| 9 | – | 5 | paired | +0.01645 | +0.01689 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00987 | +0.01015 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00232 | +0.00228 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00987 | +0.01015 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00232 | +0.00228 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00987 | +0.01011 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01221 | +0.01236 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00841 | +0.00856 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00841 | +0.00856 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00841 | +0.00856 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00232 | +0.00228 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00851 | +0.00857 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00987 | +0.01015 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00841 | +0.00856 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0874 | 1.8130 | – | 3379200 | – |
| 2 | – | – | 166.6221 | 2.2369 | – | – | – |
| 3 | – | – | 271.5748 | – | backward_elimination 1.5767, best_party 1.7150, cost_aware 1.9286, diversity_selection 3.0632, dynamic_selection 4.3767, equal_weights 3.1265, exhaustive_selection 1.8483, forward_selection 1.7795, learned_weights 4.2454, stacking 3.3804, threshold 3.6667, top_k 1.8917 | 24739840 | – |
| 4 | – | – | 0.1647 | 1.6147 | – | 2764800 | – |
| 5 | – | – | 134.4298 | 1.7581 | – | – | – |
| 6 | – | – | 302.8434 | – | backward_elimination 1.7906, best_party 1.4682, cost_aware 1.3348, diversity_selection 3.3822, dynamic_selection 3.4825, equal_weights 3.4005, exhaustive_selection 1.8427, forward_selection 1.5288, learned_weights 3.9708, stacking 3.0798, threshold 3.1915, top_k 1.3581 | 24367104 | – |
| 7 | – | – | 171.8006 | 1.9758 | – | – | – |
| 8 | – | – | 201.1002 | – | backward_elimination 3.7203, best_party 1.8584, cost_aware 2.1159, diversity_selection 3.7044, dynamic_selection 4.6625, equal_weights 4.2997, exhaustive_selection 2.5085, forward_selection 2.5854, learned_weights 3.3590, stacking 3.4183, threshold 4.2871, top_k 2.8544 | 24784896 | – |
| 9 | – | – | 0.1206 | 2.1250 | – | 2740224 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
