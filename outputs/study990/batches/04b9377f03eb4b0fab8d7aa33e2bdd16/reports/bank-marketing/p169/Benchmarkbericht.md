# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 2 | bank-marketing | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 3 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49910 | 0.88477 |
| 3 | bank-marketing | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57466 | 0.89119 |
| 3 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 3 | bank-marketing | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60126 | 0.89119 |
| 3 | bank-marketing | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60894 | 0.89041 |
| 3 | bank-marketing | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60655 | 0.89152 |
| 3 | bank-marketing | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63047 | 0.88289 |
| 4 | bank-marketing | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 5 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 6 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48485 | 0.88400 |
| 7 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58249 | 0.89097 |
| 7 | bank-marketing | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61393 | 0.88820 |
| 7 | bank-marketing | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 7 | bank-marketing | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62644 | 0.88897 |
| 8 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 9 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00338 | +0.00597 |
| 2 | – | 6 | paired | +0.00000 | +0.00000 |
| 3 | backward_elimination | 9 | paired | -0.00338 | +0.00597 |
| 3 | best_party | 9 | paired | -0.00338 | +0.00597 |
| 3 | cost_aware | 9 | paired | -0.00338 | +0.00597 |
| 3 | diversity_selection | 9 | paired | -0.00338 | +0.00597 |
| 3 | dynamic_selection | 9 | paired | -0.13475 | +0.00785 |
| 3 | equal_weights | 9 | paired | -0.05920 | +0.01427 |
| 3 | exhaustive_selection | 9 | paired | -0.00338 | +0.00597 |
| 3 | forward_selection | 9 | paired | -0.00338 | +0.00597 |
| 3 | learned_weights | 9 | paired | -0.03259 | +0.01427 |
| 3 | stacking | 9 | paired | -0.02491 | +0.01349 |
| 3 | threshold | 9 | paired | -0.02730 | +0.01460 |
| 3 | top_k | 9 | paired | -0.00338 | +0.00597 |
| 4 | – | 5 | paired | -0.01123 | +0.01084 |
| 7 | backward_elimination | 5 | paired | -0.01123 | +0.01084 |
| 7 | best_party | 5 | paired | -0.01123 | +0.01084 |
| 7 | cost_aware | 5 | paired | -0.01123 | +0.01084 |
| 7 | diversity_selection | 5 | paired | -0.01123 | +0.01084 |
| 7 | dynamic_selection | 5 | paired | -0.16873 | +0.00487 |
| 7 | equal_weights | 5 | paired | -0.15281 | +0.00586 |
| 7 | exhaustive_selection | 5 | paired | -0.01123 | +0.01084 |
| 7 | forward_selection | 5 | paired | -0.01123 | +0.01084 |
| 7 | learned_weights | 5 | paired | -0.05517 | +0.01283 |
| 7 | stacking | 5 | paired | -0.02373 | +0.01006 |
| 7 | threshold | 5 | paired | -0.01123 | +0.01084 |
| 7 | top_k | 5 | paired | -0.01123 | +0.01084 |
| 8 | backward_elimination | 6 | paired | +0.00000 | +0.00000 |
| 8 | best_party | 6 | paired | +0.00000 | +0.00000 |
| 8 | cost_aware | 6 | paired | +0.00000 | +0.00000 |
| 8 | diversity_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | dynamic_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | equal_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | exhaustive_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | forward_selection | 6 | paired | +0.00000 | +0.00000 |
| 8 | learned_weights | 6 | paired | +0.00000 | +0.00000 |
| 8 | stacking | 6 | paired | +0.00000 | +0.00000 |
| 8 | threshold | 6 | paired | +0.00000 | +0.00000 |
| 8 | top_k | 6 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01284 | +0.00848 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01621 | +0.00785 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10116 | +0.00424 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07067 | +0.00671 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00487 | +0.00560 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02925 | +0.00903 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0135 | 0.0396 | – | 176128 | – |
| 2 | – | – | 0.0147 | 0.0395 | – | 110592 | – |
| 3 | – | – | 49.5061 | – | backward_elimination 0.0456, best_party 0.0472, cost_aware 0.0407, diversity_selection 0.0487, dynamic_selection 0.0907, equal_weights 0.1035, exhaustive_selection 0.0581, forward_selection 0.0367, learned_weights 0.1497, stacking 0.1601, threshold 0.0817, top_k 0.0425 | 5304320 | – |
| 4 | – | – | 0.0193 | 0.0410 | – | 135168 | – |
| 5 | – | – | 20.1423 | 0.0480 | – | – | – |
| 6 | – | – | 0.2720 | 0.0451 | – | – | – |
| 7 | – | – | 32.7845 | – | backward_elimination 0.0355, best_party 0.0305, cost_aware 0.0452, diversity_selection 0.0462, dynamic_selection 0.1195, equal_weights 0.0909, exhaustive_selection 0.0335, forward_selection 0.0536, learned_weights 0.1214, stacking 0.1245, threshold 0.0446, top_k 0.0582 | 212992 | – |
| 8 | – | – | 0.8066 | – | backward_elimination 0.0527, best_party 0.0527, cost_aware 0.0463, diversity_selection 0.0447, dynamic_selection 0.1272, equal_weights 0.1291, exhaustive_selection 0.0470, forward_selection 0.0581, learned_weights 0.1307, stacking 0.1384, threshold 0.1345, top_k 0.0401 | 6791168 | – |
| 9 | – | – | 19.2340 | 0.0443 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
