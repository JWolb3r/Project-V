# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24478 | 0.69866 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24121 | 0.69022 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24458 | 0.70223 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25691 | 0.71198 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.31880 | 0.73845 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.24701 | 0.71004 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.25847 | 0.71174 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21808 | 0.63919 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21808 | 0.63919 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19718 | 0.59404 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.19431 | 0.58738 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21799 | 0.63816 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.27411 | 0.67546 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.23583 | 0.63915 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15876 | 0.54286 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29271 | 0.69939 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30339 | 0.72709 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33110 | 0.74814 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35573 | 0.74351 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.33152 | 0.74830 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.07786 | -0.02522 |
| 2 | best_party | 1 | paired | -0.07786 | -0.02522 |
| 2 | cost_aware | 1 | paired | -0.07786 | -0.02522 |
| 2 | diversity_selection | 1 | paired | -0.09156 | -0.03830 |
| 2 | dynamic_selection | 1 | paired | -0.09512 | -0.04674 |
| 2 | equal_weights | 1 | paired | -0.09175 | -0.03473 |
| 2 | exhaustive_selection | 1 | paired | -0.07786 | -0.02522 |
| 2 | forward_selection | 1 | paired | -0.07786 | -0.02522 |
| 2 | learned_weights | 1 | paired | -0.07942 | -0.02498 |
| 2 | stacking | 1 | paired | -0.01753 | +0.00149 |
| 2 | threshold | 1 | paired | -0.08932 | -0.02691 |
| 2 | top_k | 1 | paired | -0.07786 | -0.02522 |
| 3 | – | 1 | paired | -0.07786 | -0.02522 |
| 4 | – | 7 | paired | +0.08653 | +0.04732 |
| 6 | backward_elimination | 5 | paired | -0.03008 | -0.07711 |
| 6 | best_party | 5 | paired | -0.04783 | -0.07707 |
| 6 | cost_aware | 5 | paired | -0.04783 | -0.07707 |
| 6 | diversity_selection | 5 | paired | -0.03008 | -0.07711 |
| 6 | dynamic_selection | 5 | paired | -0.06873 | -0.12222 |
| 6 | equal_weights | 5 | paired | -0.07160 | -0.12889 |
| 6 | exhaustive_selection | 5 | paired | -0.03008 | -0.07711 |
| 6 | forward_selection | 5 | paired | -0.03008 | -0.07711 |
| 6 | learned_weights | 5 | paired | -0.04792 | -0.07810 |
| 6 | stacking | 5 | paired | +0.00820 | -0.04080 |
| 6 | threshold | 5 | paired | -0.03008 | -0.07711 |
| 6 | top_k | 5 | paired | -0.03008 | -0.07711 |
| 8 | – | 5 | paired | -0.10715 | -0.17340 |
| 9 | backward_elimination | 7 | paired | +0.08653 | +0.04732 |
| 9 | best_party | 7 | paired | +0.08653 | +0.04732 |
| 9 | cost_aware | 7 | paired | +0.08653 | +0.04732 |
| 9 | diversity_selection | 7 | paired | +0.08653 | +0.04732 |
| 9 | dynamic_selection | 7 | paired | +0.04772 | -0.00159 |
| 9 | equal_weights | 7 | paired | +0.05840 | +0.02611 |
| 9 | exhaustive_selection | 7 | paired | +0.08653 | +0.04732 |
| 9 | forward_selection | 7 | paired | +0.08653 | +0.04732 |
| 9 | learned_weights | 7 | paired | +0.08611 | +0.04717 |
| 9 | stacking | 7 | paired | +0.11074 | +0.04253 |
| 9 | threshold | 7 | paired | +0.08653 | +0.04732 |
| 9 | top_k | 7 | paired | +0.08653 | +0.04732 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.03380 | +0.00107 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01374 | -0.01864 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00714 | -0.01834 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01305 | -0.01832 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03498 | -0.04584 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00714 | -0.01834 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00714 | -0.01834 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03283 | -0.05044 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00714 | -0.01834 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01170 | -0.02269 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01305 | -0.01832 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03871 | -0.05685 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01096 | -0.01890 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 201.2743 | 2.4975 | – | – | – |
| 2 | – | – | 303.4141 | – | backward_elimination 1.1414, best_party 1.1602, cost_aware 1.1190, diversity_selection 2.4290, dynamic_selection 3.5960, equal_weights 3.6316, exhaustive_selection 1.3357, forward_selection 1.1828, learned_weights 3.7177, stacking 4.1901, threshold 2.4060, top_k 1.3586 | 26886144 | – |
| 3 | – | – | 0.0576 | 1.8637 | – | 3428352 | – |
| 4 | – | – | 0.0636 | 2.0345 | – | 4026368 | – |
| 5 | – | – | 191.1768 | 2.2870 | – | – | – |
| 6 | – | – | 344.7455 | – | backward_elimination 2.5329, best_party 1.3725, cost_aware 1.3791, diversity_selection 2.8742, dynamic_selection 3.9076, equal_weights 3.8640, exhaustive_selection 3.0410, forward_selection 2.3455, learned_weights 3.4537, stacking 4.3189, threshold 2.5056, top_k 2.3541 | 25145344 | – |
| 7 | – | – | 194.9604 | 3.0051 | – | – | – |
| 8 | – | – | 0.0339 | 1.3137 | – | 3530752 | – |
| 9 | – | – | 455.5363 | – | backward_elimination 1.2208, best_party 1.2778, cost_aware 1.4513, diversity_selection 1.3992, dynamic_selection 3.8599, equal_weights 4.1267, exhaustive_selection 1.3087, forward_selection 1.2801, learned_weights 4.0736, stacking 3.9680, threshold 1.1902, top_k 1.3443 | 24338432 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
