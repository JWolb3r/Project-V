# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 1 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46890 | 0.88289 |
| 1 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57671 | 0.89074 |
| 1 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60441 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 2 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 3 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58223 | 0.89185 |
| 3 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61132 | 0.89152 |
| 3 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 3 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 5 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61179 | 0.89019 |
| 6 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59210 | 0.89108 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59457 | 0.89273 |
| 8 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62585 | 0.89340 |
| 8 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 8 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62636 | 0.89417 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01579 | -0.00111 |
| 1 | best_party | 2 | paired | -0.01579 | -0.00111 |
| 1 | cost_aware | 2 | paired | -0.01579 | -0.00111 |
| 1 | diversity_selection | 2 | paired | -0.01579 | -0.00111 |
| 1 | dynamic_selection | 2 | paired | -0.13896 | -0.00918 |
| 1 | equal_weights | 2 | paired | -0.13899 | -0.00929 |
| 1 | exhaustive_selection | 2 | paired | -0.01579 | -0.00111 |
| 1 | forward_selection | 2 | paired | -0.01579 | -0.00111 |
| 1 | learned_weights | 2 | paired | -0.03118 | -0.00144 |
| 1 | stacking | 2 | paired | -0.00348 | -0.00111 |
| 1 | threshold | 2 | paired | -0.01579 | -0.00111 |
| 1 | top_k | 2 | paired | -0.01579 | -0.00111 |
| 3 | backward_elimination | 7 | paired | +0.01130 | -0.00033 |
| 3 | best_party | 7 | paired | +0.01130 | -0.00033 |
| 3 | cost_aware | 7 | paired | +0.01130 | -0.00033 |
| 3 | diversity_selection | 7 | paired | +0.01130 | -0.00033 |
| 3 | dynamic_selection | 7 | paired | -0.13156 | -0.00752 |
| 3 | equal_weights | 7 | paired | -0.13156 | -0.00752 |
| 3 | exhaustive_selection | 7 | paired | +0.01130 | -0.00033 |
| 3 | forward_selection | 7 | paired | +0.01130 | -0.00033 |
| 3 | learned_weights | 7 | paired | -0.01826 | +0.00133 |
| 3 | stacking | 7 | paired | +0.01084 | +0.00100 |
| 3 | threshold | 7 | paired | +0.01130 | -0.00033 |
| 3 | top_k | 7 | paired | +0.01130 | -0.00033 |
| 4 | – | 9 | paired | +0.00650 | -0.00044 |
| 5 | – | 7 | paired | +0.01130 | -0.00033 |
| 6 | – | 2 | paired | -0.01579 | -0.00111 |
| 8 | backward_elimination | 9 | paired | +0.00650 | -0.00044 |
| 8 | best_party | 9 | paired | +0.00650 | -0.00044 |
| 8 | cost_aware | 9 | paired | +0.00650 | -0.00044 |
| 8 | diversity_selection | 9 | paired | +0.00650 | -0.00044 |
| 8 | dynamic_selection | 9 | paired | -0.15093 | -0.01161 |
| 8 | equal_weights | 9 | paired | -0.15093 | -0.01161 |
| 8 | exhaustive_selection | 9 | paired | +0.00650 | -0.00044 |
| 8 | forward_selection | 9 | paired | +0.00650 | -0.00044 |
| 8 | learned_weights | 9 | paired | -0.02528 | -0.00188 |
| 8 | stacking | 9 | paired | +0.00599 | -0.00122 |
| 8 | threshold | 9 | paired | +0.00650 | -0.00044 |
| 8 | top_k | 9 | paired | +0.00650 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14049 | -0.00947 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00445 | -0.00044 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02491 | -0.00066 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.00067 | -0.00063 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14048 | -0.00944 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.6270 | – | backward_elimination 0.0392, best_party 0.0381, cost_aware 0.0378, diversity_selection 0.0388, dynamic_selection 0.2323, equal_weights 0.2303, exhaustive_selection 0.0377, forward_selection 0.0382, learned_weights 0.2338, stacking 0.2338, threshold 0.0383, top_k 0.0385 | – | – |
| 2 | – | – | 1.0659 | 0.0641 | – | – | – |
| 3 | – | – | 2.7443 | – | backward_elimination 0.0556, best_party 0.0562, cost_aware 0.0571, diversity_selection 0.0560, dynamic_selection 0.2489, equal_weights 0.2415, exhaustive_selection 0.0560, forward_selection 0.0566, learned_weights 0.2484, stacking 0.2490, threshold 0.0567, top_k 0.0562 | – | – |
| 4 | – | – | 0.0196 | 0.0588 | – | – | – |
| 5 | – | – | 0.0206 | 0.0606 | – | – | – |
| 6 | – | – | 0.0161 | 0.0436 | – | – | – |
| 7 | – | – | 1.0629 | 0.0664 | – | – | – |
| 8 | – | – | 2.6473 | – | backward_elimination 0.0560, best_party 0.0562, cost_aware 0.0565, diversity_selection 0.0569, dynamic_selection 0.2444, equal_weights 0.2443, exhaustive_selection 0.0557, forward_selection 0.0568, learned_weights 0.2455, stacking 0.2437, threshold 0.0560, top_k 0.0555 | – | – |
| 9 | – | – | 1.0625 | 0.0666 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
