# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 1 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04842 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04842 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04842 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04842 | 0.31938 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04841 | 0.31938 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24745 | 0.71035 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.04842 | 0.31938 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24745 | 0.71035 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24745 | 0.71035 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24622 | 0.70569 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24744 | 0.71032 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28023 | 0.72034 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24745 | 0.71035 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24601 | 0.70505 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.28792 | -0.41758 |
| 1 | best_party | 3 | paired | -0.28792 | -0.41758 |
| 1 | cost_aware | 3 | paired | -0.28792 | -0.41758 |
| 1 | diversity_selection | 3 | paired | -0.28792 | -0.41758 |
| 1 | dynamic_selection | 3 | paired | -0.28792 | -0.41758 |
| 1 | equal_weights | 3 | paired | -0.28792 | -0.41758 |
| 1 | exhaustive_selection | 3 | paired | -0.28792 | -0.41758 |
| 1 | forward_selection | 3 | paired | -0.28792 | -0.41758 |
| 1 | learned_weights | 3 | paired | -0.28792 | -0.41758 |
| 1 | stacking | 3 | paired | -0.28792 | -0.41758 |
| 1 | threshold | 3 | paired | -0.28792 | -0.41758 |
| 1 | top_k | 3 | paired | -0.28792 | -0.41758 |
| 2 | – | 3 | paired | -0.28792 | -0.41758 |
| 4 | backward_elimination | 6 | paired | -0.21749 | -0.39688 |
| 4 | best_party | 6 | paired | -0.21749 | -0.39688 |
| 4 | cost_aware | 6 | paired | -0.21749 | -0.39688 |
| 4 | diversity_selection | 6 | paired | -0.21749 | -0.39688 |
| 4 | dynamic_selection | 6 | paired | -0.21749 | -0.39688 |
| 4 | equal_weights | 6 | paired | -0.21749 | -0.39688 |
| 4 | exhaustive_selection | 6 | paired | -0.21749 | -0.39688 |
| 4 | forward_selection | 6 | paired | -0.21749 | -0.39688 |
| 4 | learned_weights | 6 | paired | -0.21749 | -0.39688 |
| 4 | stacking | 6 | paired | -0.21749 | -0.39688 |
| 4 | threshold | 6 | paired | -0.21749 | -0.39688 |
| 4 | top_k | 6 | paired | -0.21749 | -0.39688 |
| 5 | – | 8 | paired | +0.00246 | +0.00938 |
| 7 | – | 6 | paired | -0.21749 | -0.39688 |
| 9 | backward_elimination | 8 | paired | +0.00102 | +0.00408 |
| 9 | best_party | 8 | paired | +0.00246 | +0.00938 |
| 9 | cost_aware | 8 | paired | +0.00246 | +0.00938 |
| 9 | diversity_selection | 8 | paired | +0.00102 | +0.00408 |
| 9 | dynamic_selection | 8 | paired | +0.00123 | +0.00471 |
| 9 | equal_weights | 8 | paired | +0.00102 | +0.00408 |
| 9 | exhaustive_selection | 8 | paired | +0.00102 | +0.00408 |
| 9 | forward_selection | 8 | paired | +0.00102 | +0.00408 |
| 9 | learned_weights | 8 | paired | +0.00245 | +0.00934 |
| 9 | stacking | 8 | paired | +0.03524 | +0.01936 |
| 9 | threshold | 8 | paired | +0.00246 | +0.00938 |
| 9 | top_k | 8 | paired | +0.00102 | +0.00408 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16765 | -0.26836 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16765 | -0.26836 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.15672 | -0.26503 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16765 | -0.26836 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16765 | -0.26837 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16765 | -0.26836 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16813 | -0.27013 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.16806 | -0.26992 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.2181 | – | backward_elimination 0.8154, best_party 0.7450, cost_aware 0.7737, diversity_selection 0.7412, dynamic_selection 1.5291, equal_weights 1.5507, exhaustive_selection 0.7841, forward_selection 0.7889, learned_weights 1.5588, stacking 1.5235, threshold 1.5526, top_k 0.7729 | 26222592 | – |
| 2 | – | – | 0.0667 | 1.4048 | – | 4104192 | – |
| 3 | – | – | 159.0807 | 1.8103 | – | – | – |
| 4 | – | – | 6.8275 | – | backward_elimination 0.8165, best_party 0.7965, cost_aware 0.8207, diversity_selection 0.8498, dynamic_selection 1.5733, equal_weights 1.5484, exhaustive_selection 0.8458, forward_selection 0.7653, learned_weights 1.5493, stacking 1.4665, threshold 1.4321, top_k 0.7250 | 23347200 | – |
| 5 | – | – | 0.0315 | 1.3031 | – | 3395584 | – |
| 6 | – | – | 108.1616 | 1.2220 | – | – | – |
| 7 | – | – | 0.0256 | 0.8680 | – | 4378624 | – |
| 8 | – | – | 137.0040 | 1.5858 | – | – | – |
| 9 | – | – | 108.4950 | – | backward_elimination 1.4118, best_party 0.7396, cost_aware 0.8425, diversity_selection 1.3841, dynamic_selection 1.5332, equal_weights 1.4301, exhaustive_selection 1.4805, forward_selection 1.5449, learned_weights 1.5090, stacking 1.4544, threshold 0.7054, top_k 1.5194 | 24326144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
