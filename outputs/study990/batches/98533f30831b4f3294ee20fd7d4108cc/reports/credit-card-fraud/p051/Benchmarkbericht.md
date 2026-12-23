# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55846 | 0.98587 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56207 | 0.99828 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57630 | 0.99224 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68606 | 0.99735 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71400 | 0.99888 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 2 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68224 | 0.99726 |
| 3 | credit-card-fraud | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57357 | 0.99798 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57646 | 0.99263 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63373 | 0.99619 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61037 | 0.99284 |
| 4 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63125 | 0.99619 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57837 | 0.98999 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57866 | 0.99758 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56225 | 0.99099 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55777 | 0.99075 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56225 | 0.99099 |
| 5 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58024 | 0.98957 |
| 6 | credit-card-fraud | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51370 | 0.98230 |
| 7 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | +0.01798 | +0.00678 |
| 2 | backward_elimination | 7 | paired | +0.14176 | +0.01817 |
| 2 | best_party | 7 | paired | +0.14176 | +0.01817 |
| 2 | cost_aware | 7 | paired | +0.14176 | +0.01817 |
| 2 | diversity_selection | 7 | paired | +0.14176 | +0.01817 |
| 2 | dynamic_selection | 7 | paired | +0.02159 | +0.01919 |
| 2 | equal_weights | 7 | paired | +0.03582 | +0.01315 |
| 2 | exhaustive_selection | 7 | paired | +0.14176 | +0.01817 |
| 2 | forward_selection | 7 | paired | +0.14176 | +0.01817 |
| 2 | learned_weights | 7 | paired | +0.14558 | +0.01826 |
| 2 | stacking | 7 | paired | +0.17353 | +0.01979 |
| 2 | threshold | 7 | paired | +0.14176 | +0.01817 |
| 2 | top_k | 7 | paired | +0.14176 | +0.01817 |
| 3 | – | 8 | paired | +0.03976 | +0.01048 |
| 4 | backward_elimination | 9 | paired | +0.09077 | +0.01710 |
| 4 | best_party | 9 | paired | +0.09077 | +0.01710 |
| 4 | cost_aware | 9 | paired | +0.09077 | +0.01710 |
| 4 | diversity_selection | 9 | paired | +0.09077 | +0.01710 |
| 4 | dynamic_selection | 9 | paired | +0.03309 | +0.01889 |
| 4 | equal_weights | 9 | paired | +0.03598 | +0.01354 |
| 4 | exhaustive_selection | 9 | paired | +0.09077 | +0.01710 |
| 4 | forward_selection | 9 | paired | +0.09077 | +0.01710 |
| 4 | learned_weights | 9 | paired | +0.09325 | +0.01710 |
| 4 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 4 | threshold | 9 | paired | +0.06989 | +0.01375 |
| 4 | top_k | 9 | paired | +0.09077 | +0.01710 |
| 5 | backward_elimination | 8 | paired | +0.03976 | +0.01048 |
| 5 | best_party | 8 | paired | +0.03976 | +0.01048 |
| 5 | cost_aware | 8 | paired | +0.03976 | +0.01048 |
| 5 | diversity_selection | 8 | paired | +0.03789 | +0.01090 |
| 5 | dynamic_selection | 8 | paired | +0.03818 | +0.01849 |
| 5 | equal_weights | 8 | paired | +0.02177 | +0.01190 |
| 5 | exhaustive_selection | 8 | paired | +0.03976 | +0.01048 |
| 5 | forward_selection | 8 | paired | +0.03976 | +0.01048 |
| 5 | learned_weights | 8 | paired | +0.01730 | +0.01166 |
| 5 | stacking | 8 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 8 | paired | +0.02177 | +0.01190 |
| 5 | top_k | 8 | paired | +0.03976 | +0.01048 |
| 6 | – | 9 | paired | -0.02678 | +0.00321 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03119 | +0.01286 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01032 | +0.00682 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09014 | +0.01539 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07781 | +0.01461 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08537 | +0.01567 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03095 | +0.01885 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03064 | +0.01966 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09077 | +0.01525 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0368 | 0.2735 | – | 9875456 | – |
| 2 | – | – | 1.3465 | – | backward_elimination 0.1148, best_party 0.0915, cost_aware 0.0962, diversity_selection 0.0782, dynamic_selection 0.4635, equal_weights 0.4575, exhaustive_selection 0.1660, forward_selection 0.1109, learned_weights 0.5485, stacking 0.3964, threshold 0.1052, top_k 0.0898 | 10010624 | – |
| 3 | – | – | 0.0341 | 0.1738 | – | 6619136 | – |
| 4 | – | – | 1.1619 | – | backward_elimination 0.1039, best_party 0.0799, cost_aware 0.0829, diversity_selection 0.0718, dynamic_selection 0.4485, equal_weights 0.4609, exhaustive_selection 0.0862, forward_selection 0.1004, learned_weights 0.5620, stacking 0.4248, threshold 0.1928, top_k 0.1047 | 8212480 | – |
| 5 | – | – | 1.2254 | – | backward_elimination 0.1028, best_party 0.1109, cost_aware 0.1150, diversity_selection 0.1439, dynamic_selection 0.4585, equal_weights 0.4102, exhaustive_selection 0.0915, forward_selection 0.0922, learned_weights 0.4233, stacking 0.4450, threshold 0.7616, top_k 0.1138 | 10248192 | – |
| 6 | – | – | 0.0653 | 0.1900 | – | 6291456 | – |
| 7 | – | – | 0.7046 | 0.3850 | – | – | – |
| 8 | – | – | 0.7450 | 0.3065 | – | – | – |
| 9 | – | – | 0.9848 | 0.3449 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
