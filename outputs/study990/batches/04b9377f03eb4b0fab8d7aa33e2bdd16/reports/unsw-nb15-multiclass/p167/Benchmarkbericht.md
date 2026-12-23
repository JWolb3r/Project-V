# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23913 | 0.68657 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24662 | 0.70630 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24557 | 0.70294 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34124 | 0.73794 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24662 | 0.70630 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.27803 | 0.68963 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24717 | 0.70826 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.23637 | 0.68536 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24524 | 0.70665 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24337 | 0.70296 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.34291 | 0.73612 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24524 | 0.70665 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24965 | 0.69388 |
| 5 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 6 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26590 | 0.69883 |
| 7 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24038 | 0.69056 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26487 | 0.70901 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26590 | 0.69883 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26590 | 0.69883 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26590 | 0.69883 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24021 | 0.68725 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26487 | 0.70901 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26487 | 0.70901 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26590 | 0.69883 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.25169 | 0.69764 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.33507 | 0.72799 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.24658 | 0.69812 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.26487 | 0.70901 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | +0.01212 | -0.02663 |
| 2 | best_party | 5 | paired | +0.01212 | -0.02663 |
| 2 | cost_aware | 5 | paired | +0.01212 | -0.02663 |
| 2 | diversity_selection | 5 | paired | +0.01212 | -0.02663 |
| 2 | dynamic_selection | 5 | paired | -0.02678 | -0.02970 |
| 2 | equal_weights | 5 | paired | -0.01929 | -0.00996 |
| 2 | exhaustive_selection | 5 | paired | +0.01212 | -0.02663 |
| 2 | forward_selection | 5 | paired | +0.01212 | -0.02663 |
| 2 | learned_weights | 5 | paired | -0.02034 | -0.01332 |
| 2 | stacking | 5 | paired | +0.07534 | +0.02168 |
| 2 | threshold | 5 | paired | -0.01929 | -0.00996 |
| 2 | top_k | 5 | paired | +0.01212 | -0.02663 |
| 3 | – | 5 | paired | -0.01874 | -0.00800 |
| 4 | backward_elimination | 8 | paired | +0.00466 | -0.00710 |
| 4 | best_party | 8 | paired | +0.00466 | -0.00710 |
| 4 | cost_aware | 8 | paired | +0.00466 | -0.00710 |
| 4 | diversity_selection | 8 | paired | +0.00466 | -0.00710 |
| 4 | dynamic_selection | 8 | paired | -0.00862 | -0.01562 |
| 4 | equal_weights | 8 | paired | +0.00025 | +0.00567 |
| 4 | exhaustive_selection | 8 | paired | +0.00466 | -0.00710 |
| 4 | forward_selection | 8 | paired | +0.00466 | -0.00710 |
| 4 | learned_weights | 8 | paired | -0.00162 | +0.00198 |
| 4 | stacking | 8 | paired | +0.09792 | +0.03514 |
| 4 | threshold | 8 | paired | +0.00025 | +0.00567 |
| 4 | top_k | 8 | paired | +0.00466 | -0.00710 |
| 6 | – | 1 | paired | -0.07043 | -0.03813 |
| 7 | – | 8 | paired | -0.00461 | -0.01041 |
| 9 | backward_elimination | 1 | paired | -0.07146 | -0.02795 |
| 9 | best_party | 1 | paired | -0.07043 | -0.03813 |
| 9 | cost_aware | 1 | paired | -0.07043 | -0.03813 |
| 9 | diversity_selection | 1 | paired | -0.07043 | -0.03813 |
| 9 | dynamic_selection | 1 | paired | -0.09612 | -0.04971 |
| 9 | equal_weights | 1 | paired | -0.07146 | -0.02795 |
| 9 | exhaustive_selection | 1 | paired | -0.07146 | -0.02795 |
| 9 | forward_selection | 1 | paired | -0.07043 | -0.03813 |
| 9 | learned_weights | 1 | paired | -0.08464 | -0.03932 |
| 9 | stacking | 1 | paired | -0.00126 | -0.00897 |
| 9 | threshold | 1 | paired | -0.08975 | -0.03884 |
| 9 | top_k | 1 | paired | -0.07146 | -0.02795 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03553 | -0.01689 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01788 | -0.02395 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01788 | -0.02395 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | +0.05733 | +0.01595 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01788 | -0.02395 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03626 | -0.01438 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03017 | -0.01075 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03126 | -0.01885 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01823 | -0.02056 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01823 | -0.02056 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04384 | -0.03167 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01823 | -0.02056 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01788 | -0.02395 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 190.6302 | 1.6559 | – | – | – |
| 2 | – | – | 446.0517 | – | backward_elimination 1.9314, best_party 1.4822, cost_aware 1.9432, diversity_selection 1.9539, dynamic_selection 4.7776, equal_weights 4.5277, exhaustive_selection 1.2614, forward_selection 1.3794, learned_weights 5.0063, stacking 5.9804, threshold 4.4484, top_k 1.5370 | 24584192 | – |
| 3 | – | – | 0.0552 | 1.7654 | – | 3502080 | – |
| 4 | – | – | 435.8768 | – | backward_elimination 1.5355, best_party 1.4838, cost_aware 1.4998, diversity_selection 1.4235, dynamic_selection 3.6087, equal_weights 3.7834, exhaustive_selection 1.3202, forward_selection 1.5652, learned_weights 3.7149, stacking 4.5847, threshold 3.7994, top_k 1.3242 | 25649152 | – |
| 5 | – | – | 196.3807 | 2.8111 | – | – | – |
| 6 | – | – | 0.0567 | 2.0366 | – | 2764800 | – |
| 7 | – | – | 0.0741 | 1.7538 | – | 2904064 | – |
| 8 | – | – | 193.9265 | 2.1301 | – | – | – |
| 9 | – | – | 451.3451 | – | backward_elimination 3.8916, best_party 1.6233, cost_aware 1.5038, diversity_selection 1.3589, dynamic_selection 3.5290, equal_weights 3.8990, exhaustive_selection 3.7724, forward_selection 1.4630, learned_weights 3.8273, stacking 4.1328, threshold 2.6261, top_k 3.8896 | 26120192 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
