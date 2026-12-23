# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54037 | 0.98446 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58387 | 0.99370 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54933 | 0.98494 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54957 | 0.98501 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54933 | 0.98494 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55434 | 0.98406 |
| 3 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57913 | 0.99027 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57913 | 0.99027 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.62817 | 0.99577 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56913 | 0.98833 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58486 | 0.99085 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56913 | 0.98833 |
| 4 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58140 | 0.98991 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55657 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55657 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57593 | 0.99331 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55463 | 0.98662 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.98539 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55287 | 0.98696 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55463 | 0.98662 |
| 5 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55564 | 0.98539 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55657 | 0.98539 |
| 8 | credit-card-fraud | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.57913 | 0.99027 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00011 | +0.00537 |
| 2 | backward_elimination | 6 | paired | +0.01387 | +0.00497 |
| 2 | best_party | 6 | paired | +0.01387 | +0.00497 |
| 2 | cost_aware | 6 | paired | +0.01387 | +0.00497 |
| 2 | diversity_selection | 6 | paired | +0.01387 | +0.00497 |
| 2 | dynamic_selection | 6 | paired | +0.04339 | +0.01461 |
| 2 | equal_weights | 6 | paired | +0.00885 | +0.00585 |
| 2 | exhaustive_selection | 6 | paired | +0.01387 | +0.00497 |
| 2 | forward_selection | 6 | paired | +0.01387 | +0.00497 |
| 2 | learned_weights | 6 | paired | +0.00909 | +0.00592 |
| 2 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 6 | paired | +0.00885 | +0.00585 |
| 2 | top_k | 6 | paired | +0.01387 | +0.00497 |
| 4 | backward_elimination | 3 | paired | +0.04092 | +0.01081 |
| 4 | best_party | 3 | paired | +0.03865 | +0.01118 |
| 4 | cost_aware | 3 | paired | +0.03865 | +0.01118 |
| 4 | diversity_selection | 3 | paired | +0.04092 | +0.01081 |
| 4 | dynamic_selection | 3 | paired | +0.08769 | +0.01668 |
| 4 | equal_weights | 3 | paired | +0.02865 | +0.00923 |
| 4 | exhaustive_selection | 3 | paired | +0.04092 | +0.01081 |
| 4 | forward_selection | 3 | paired | +0.04092 | +0.01081 |
| 4 | learned_weights | 3 | paired | +0.04439 | +0.01176 |
| 4 | stacking | 3 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 3 | paired | +0.02865 | +0.00923 |
| 4 | top_k | 3 | paired | +0.04092 | +0.01081 |
| 5 | backward_elimination | 9 | paired | +0.01516 | +0.00630 |
| 5 | best_party | 9 | paired | +0.01609 | +0.00630 |
| 5 | cost_aware | 9 | paired | +0.01609 | +0.00630 |
| 5 | diversity_selection | 9 | paired | +0.01516 | +0.00630 |
| 5 | dynamic_selection | 9 | paired | +0.03545 | +0.01422 |
| 5 | equal_weights | 9 | paired | +0.01416 | +0.00753 |
| 5 | exhaustive_selection | 9 | paired | +0.01516 | +0.00630 |
| 5 | forward_selection | 9 | paired | +0.01516 | +0.00630 |
| 5 | learned_weights | 9 | paired | +0.01239 | +0.00786 |
| 5 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 9 | paired | +0.01416 | +0.00753 |
| 5 | top_k | 9 | paired | +0.01516 | +0.00630 |
| 7 | – | 9 | paired | +0.01609 | +0.00630 |
| 8 | – | 3 | paired | +0.03865 | +0.01118 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02287 | +0.00748 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02287 | +0.00748 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02195 | +0.00851 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01722 | +0.00754 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01821 | +0.00762 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02332 | +0.00736 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05551 | +0.01517 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01722 | +0.00754 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0457 | 0.1846 | – | 6918144 | – |
| 2 | – | – | 1.2809 | – | backward_elimination 0.1755, best_party 0.1080, cost_aware 0.1393, diversity_selection 0.0987, dynamic_selection 0.5069, equal_weights 0.3274, exhaustive_selection 0.1134, forward_selection 0.0982, learned_weights 0.4443, stacking 0.3923, threshold 0.2862, top_k 0.1080 | 10653696 | – |
| 3 | – | – | 0.7842 | 0.2931 | – | – | – |
| 4 | – | – | 0.8193 | – | backward_elimination 0.2293, best_party 0.1368, cost_aware 0.1007, diversity_selection 0.1809, dynamic_selection 0.2916, equal_weights 0.3364, exhaustive_selection 0.1894, forward_selection 0.2126, learned_weights 0.4843, stacking 0.3161, threshold 0.4009, top_k 0.2612 | 11505664 | – |
| 5 | – | – | 0.8486 | – | backward_elimination 0.2369, best_party 0.1396, cost_aware 0.1311, diversity_selection 0.2181, dynamic_selection 0.3273, equal_weights 0.3311, exhaustive_selection 0.2523, forward_selection 0.2417, learned_weights 0.2927, stacking 0.3450, threshold 0.3387, top_k 0.2080 | 10653696 | – |
| 6 | – | – | 1.0494 | 0.3071 | – | – | – |
| 7 | – | – | 0.0517 | 0.3191 | – | 8048640 | – |
| 8 | – | – | 0.0417 | 0.2615 | – | 6430720 | – |
| 9 | – | – | 0.6658 | 0.2282 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
