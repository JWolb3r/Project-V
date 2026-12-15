# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57410 | 0.98880 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57266 | 0.99336 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55595 | 0.98669 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55899 | 0.98927 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55595 | 0.98669 |
| 1 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57026 | 0.98775 |
| 3 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.59962 | 0.99445 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55458 | 0.98636 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57165 | 0.98973 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55458 | 0.98636 |
| 4 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56766 | 0.98948 |
| 5 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 6 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52395 | 0.97676 |
| 7 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53590 | 0.98169 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56409 | 0.98778 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61960 | 0.99526 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56409 | 0.98778 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56552 | 0.98785 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56409 | 0.98778 |
| 9 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56798 | 0.98811 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | +0.02979 | +0.00865 |
| 1 | best_party | 3 | paired | +0.02979 | +0.00865 |
| 1 | cost_aware | 3 | paired | +0.02979 | +0.00865 |
| 1 | diversity_selection | 3 | paired | +0.03363 | +0.00971 |
| 1 | dynamic_selection | 3 | paired | +0.03218 | +0.01427 |
| 1 | equal_weights | 3 | paired | +0.01547 | +0.00760 |
| 1 | exhaustive_selection | 3 | paired | +0.02979 | +0.00865 |
| 1 | forward_selection | 3 | paired | +0.02979 | +0.00865 |
| 1 | learned_weights | 3 | paired | +0.01852 | +0.01018 |
| 1 | stacking | 3 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 3 | paired | +0.01547 | +0.00760 |
| 1 | top_k | 3 | paired | +0.02979 | +0.00865 |
| 2 | – | 3 | paired | +0.02979 | +0.00865 |
| 4 | backward_elimination | 5 | paired | +0.02718 | +0.01039 |
| 4 | best_party | 5 | paired | +0.02718 | +0.01039 |
| 4 | cost_aware | 5 | paired | +0.02718 | +0.01039 |
| 4 | diversity_selection | 5 | paired | +0.02718 | +0.01039 |
| 4 | dynamic_selection | 5 | paired | +0.05914 | +0.01536 |
| 4 | equal_weights | 5 | paired | +0.01411 | +0.00727 |
| 4 | exhaustive_selection | 5 | paired | +0.02718 | +0.01039 |
| 4 | forward_selection | 5 | paired | +0.02718 | +0.01039 |
| 4 | learned_weights | 5 | paired | +0.03117 | +0.01064 |
| 4 | stacking | 5 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 5 | paired | +0.01411 | +0.00727 |
| 4 | top_k | 5 | paired | +0.02718 | +0.01039 |
| 6 | – | 5 | paired | -0.01653 | -0.00233 |
| 8 | – | 7 | paired | -0.00457 | +0.00260 |
| 9 | backward_elimination | 7 | paired | +0.02361 | +0.00869 |
| 9 | best_party | 7 | paired | +0.02751 | +0.00902 |
| 9 | cost_aware | 7 | paired | +0.02751 | +0.00902 |
| 9 | diversity_selection | 7 | paired | +0.02751 | +0.00902 |
| 9 | dynamic_selection | 7 | paired | +0.07912 | +0.01617 |
| 9 | equal_weights | 7 | paired | +0.02361 | +0.00869 |
| 9 | exhaustive_selection | 7 | paired | +0.02751 | +0.00902 |
| 9 | forward_selection | 7 | paired | +0.02751 | +0.00902 |
| 9 | learned_weights | 7 | paired | +0.02504 | +0.00876 |
| 9 | stacking | 7 | paired | -0.04081 | +0.01959 |
| 9 | threshold | 7 | paired | +0.02361 | +0.00869 |
| 9 | top_k | 7 | paired | +0.02751 | +0.00902 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02944 | +0.00971 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02686 | +0.00925 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00289 | +0.00297 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02491 | +0.00986 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01773 | +0.00785 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01773 | +0.00785 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02816 | +0.00936 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05681 | +0.01527 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9906 | – | backward_elimination 0.1127, best_party 0.0917, cost_aware 0.0928, diversity_selection 0.1917, dynamic_selection 0.3624, equal_weights 0.3042, exhaustive_selection 0.1152, forward_selection 0.1186, learned_weights 0.3048, stacking 0.3016, threshold 0.2671, top_k 0.1217 | 11231232 | – |
| 2 | – | – | 0.0411 | 0.2060 | – | 12939264 | – |
| 3 | – | – | 0.6560 | 0.2996 | – | – | – |
| 4 | – | – | 0.9457 | – | backward_elimination 0.0869, best_party 0.0996, cost_aware 0.2268, diversity_selection 0.1003, dynamic_selection 0.2944, equal_weights 0.2910, exhaustive_selection 0.1314, forward_selection 0.1172, learned_weights 0.2980, stacking 0.2995, threshold 0.2886, top_k 0.1183 | 10747904 | – |
| 5 | – | – | 0.7564 | 0.2843 | – | – | – |
| 6 | – | – | 0.0379 | 0.3071 | – | 10510336 | – |
| 7 | – | – | 0.7404 | 0.2255 | – | – | – |
| 8 | – | – | 0.0406 | 0.2191 | – | 6352896 | – |
| 9 | – | – | 0.8414 | – | backward_elimination 0.2702, best_party 0.1288, cost_aware 0.0956, diversity_selection 0.1593, dynamic_selection 0.3240, equal_weights 0.3533, exhaustive_selection 0.0958, forward_selection 0.0995, learned_weights 0.3036, stacking 0.3572, threshold 0.2991, top_k 0.1544 | 7233536 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
