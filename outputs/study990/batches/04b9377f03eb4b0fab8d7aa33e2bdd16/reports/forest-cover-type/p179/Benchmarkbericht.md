# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31237 | 0.70447 |
| 2 | forest-cover-type | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36054 | 0.71575 |
| 2 | forest-cover-type | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.20706 | 0.64704 |
| 2 | forest-cover-type | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39365 | 0.72582 |
| 2 | forest-cover-type | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45419 | 0.73901 |
| 2 | forest-cover-type | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 2 | forest-cover-type | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 3 | forest-cover-type | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 4 | forest-cover-type | neural_network | 123 | central | identity / 1 | 0.34535 | 0.74567 |
| 5 | forest-cover-type | neural_network | 42 | central | identity / 1 | 0.46518 | 0.80623 |
| 6 | forest-cover-type | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39378 | 0.72578 |
| 7 | forest-cover-type | neural_network | 456 | central | identity / 1 | 0.09365 | 0.48760 |
| 8 | forest-cover-type | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41922 | 0.74038 |
| 8 | forest-cover-type | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41899 | 0.74329 |
| 8 | forest-cover-type | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24520 | 0.66951 |
| 8 | forest-cover-type | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42438 | 0.74241 |
| 8 | forest-cover-type | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53937 | 0.76235 |
| 8 | forest-cover-type | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 8 | forest-cover-type | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42434 | 0.74230 |
| 9 | forest-cover-type | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31427 | 0.70299 |
| 9 | forest-cover-type | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31237 | 0.70447 |
| 9 | forest-cover-type | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31237 | 0.70447 |
| 9 | forest-cover-type | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31427 | 0.70299 |
| 9 | forest-cover-type | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28516 | 0.69169 |
| 9 | forest-cover-type | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.20364 | 0.62402 |
| 9 | forest-cover-type | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31427 | 0.70299 |
| 9 | forest-cover-type | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31427 | 0.70299 |
| 9 | forest-cover-type | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31238 | 0.70448 |
| 9 | forest-cover-type | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46768 | 0.74379 |
| 9 | forest-cover-type | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31237 | 0.70447 |
| 9 | forest-cover-type | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31237 | 0.70447 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.21872 | +0.21687 |
| 2 | backward_elimination | 4 | paired | +0.04843 | -0.01989 |
| 2 | best_party | 4 | paired | +0.04843 | -0.01989 |
| 2 | cost_aware | 4 | paired | +0.04843 | -0.01989 |
| 2 | diversity_selection | 4 | paired | +0.04843 | -0.01989 |
| 2 | dynamic_selection | 4 | paired | +0.01519 | -0.02992 |
| 2 | equal_weights | 4 | paired | -0.13829 | -0.09863 |
| 2 | exhaustive_selection | 4 | paired | +0.04843 | -0.01989 |
| 2 | forward_selection | 4 | paired | +0.04843 | -0.01989 |
| 2 | learned_weights | 4 | paired | +0.04830 | -0.01985 |
| 2 | stacking | 4 | paired | +0.10883 | -0.00666 |
| 2 | threshold | 4 | paired | +0.04843 | -0.01989 |
| 2 | top_k | 4 | paired | +0.04843 | -0.01989 |
| 3 | – | 5 | paired | -0.04084 | -0.06393 |
| 6 | – | 4 | paired | +0.04843 | -0.01989 |
| 8 | backward_elimination | 5 | paired | -0.04084 | -0.06393 |
| 8 | best_party | 5 | paired | -0.04084 | -0.06393 |
| 8 | cost_aware | 5 | paired | -0.04084 | -0.06393 |
| 8 | diversity_selection | 5 | paired | -0.04596 | -0.06585 |
| 8 | dynamic_selection | 5 | paired | -0.04619 | -0.06294 |
| 8 | equal_weights | 5 | paired | -0.21998 | -0.13672 |
| 8 | exhaustive_selection | 5 | paired | -0.04084 | -0.06393 |
| 8 | forward_selection | 5 | paired | -0.04084 | -0.06393 |
| 8 | learned_weights | 5 | paired | -0.04080 | -0.06382 |
| 8 | stacking | 5 | paired | +0.07419 | -0.04388 |
| 8 | threshold | 5 | paired | -0.04084 | -0.06393 |
| 8 | top_k | 5 | paired | -0.04084 | -0.06393 |
| 9 | backward_elimination | 7 | paired | +0.22062 | +0.21539 |
| 9 | best_party | 7 | paired | +0.21872 | +0.21687 |
| 9 | cost_aware | 7 | paired | +0.21872 | +0.21687 |
| 9 | diversity_selection | 7 | paired | +0.22062 | +0.21539 |
| 9 | dynamic_selection | 7 | paired | +0.19151 | +0.20409 |
| 9 | equal_weights | 7 | paired | +0.10999 | +0.13642 |
| 9 | exhaustive_selection | 7 | paired | +0.22062 | +0.21539 |
| 9 | forward_selection | 7 | paired | +0.22062 | +0.21539 |
| 9 | learned_weights | 7 | paired | +0.21873 | +0.21688 |
| 9 | stacking | 7 | paired | +0.37403 | +0.25619 |
| 9 | threshold | 7 | paired | +0.21872 | +0.21687 |
| 9 | top_k | 7 | paired | +0.21872 | +0.21687 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07544 | +0.04435 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07541 | +0.04440 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05350 | +0.03708 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07544 | +0.04435 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08276 | -0.03298 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07544 | +0.04435 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07544 | +0.04435 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07544 | +0.04435 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07607 | +0.04386 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07436 | +0.04322 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07607 | +0.04386 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.18568 | +0.06855 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07607 | +0.04386 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1737 | 0.6984 | – | 15921152 | – |
| 2 | – | – | 1537.3119 | – | backward_elimination 0.4659, best_party 0.3485, cost_aware 0.3645, diversity_selection 0.3524, dynamic_selection 1.6225, equal_weights 1.4906, exhaustive_selection 0.3802, forward_selection 0.3776, learned_weights 1.7638, stacking 1.6016, threshold 0.4046, top_k 0.3973 | 19152896 | – |
| 3 | – | – | 0.1723 | 0.6615 | – | 16318464 | – |
| 4 | – | – | 698.5688 | 0.9392 | – | – | – |
| 5 | – | – | 498.8508 | 0.7304 | – | – | – |
| 6 | – | – | 0.1729 | 0.6196 | – | 16445440 | – |
| 7 | – | – | 17.9390 | 0.7267 | – | – | – |
| 8 | – | – | 2112.2797 | – | backward_elimination 0.3216, best_party 0.2930, cost_aware 0.3057, diversity_selection 0.6476, dynamic_selection 1.7125, equal_weights 1.7666, exhaustive_selection 0.3634, forward_selection 0.4645, learned_weights 2.0242, stacking 1.7974, threshold 0.7538, top_k 0.7810 | 20353024 | – |
| 9 | – | – | 2065.6409 | – | backward_elimination 1.0529, best_party 0.6104, cost_aware 0.6260, diversity_selection 1.1460, dynamic_selection 3.3711, equal_weights 2.6912, exhaustive_selection 1.0535, forward_selection 1.1972, learned_weights 3.2348, stacking 2.3412, threshold 0.4822, top_k 0.5329 | 19058688 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
