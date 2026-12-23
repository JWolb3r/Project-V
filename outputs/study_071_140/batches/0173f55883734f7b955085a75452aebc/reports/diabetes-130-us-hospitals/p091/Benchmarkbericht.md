# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32838 | 0.55875 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.29510 | 0.55926 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32589 | 0.57002 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35745 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.39257 | 0.58304 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35934 | 0.57736 |
| 3 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.29498 | 0.55135 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.29198 | 0.55988 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32121 | 0.56909 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32154 | 0.56939 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38960 | 0.58225 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.32121 | 0.56909 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33722 | 0.57091 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.28736 | 0.55935 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.31871 | 0.56823 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35051 | 0.57524 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.38224 | 0.58304 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 6 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.35456 | 0.57593 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30822 | 0.55206 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03453 | -0.02266 |
| 2 | backward_elimination | 7 | paired | -0.00718 | -0.00284 |
| 2 | best_party | 7 | paired | -0.00718 | -0.00284 |
| 2 | cost_aware | 7 | paired | -0.00718 | -0.00284 |
| 2 | diversity_selection | 7 | paired | -0.00718 | -0.00284 |
| 2 | dynamic_selection | 7 | paired | -0.07142 | -0.02094 |
| 2 | equal_weights | 7 | paired | -0.04063 | -0.01018 |
| 2 | exhaustive_selection | 7 | paired | -0.00718 | -0.00284 |
| 2 | forward_selection | 7 | paired | -0.00718 | -0.00284 |
| 2 | learned_weights | 7 | paired | -0.00907 | -0.00284 |
| 2 | stacking | 7 | paired | +0.02605 | +0.00284 |
| 2 | threshold | 7 | paired | -0.00718 | -0.00284 |
| 2 | top_k | 7 | paired | -0.00718 | -0.00284 |
| 3 | – | 5 | paired | -0.07208 | -0.02621 |
| 4 | backward_elimination | 9 | paired | -0.02569 | -0.01049 |
| 4 | best_party | 9 | paired | -0.02569 | -0.01049 |
| 4 | cost_aware | 9 | paired | -0.02569 | -0.01049 |
| 4 | diversity_selection | 9 | paired | -0.02569 | -0.01049 |
| 4 | dynamic_selection | 9 | paired | -0.07093 | -0.02153 |
| 4 | equal_weights | 9 | paired | -0.04170 | -0.01232 |
| 4 | exhaustive_selection | 9 | paired | -0.02569 | -0.01049 |
| 4 | forward_selection | 9 | paired | -0.02569 | -0.01049 |
| 4 | learned_weights | 9 | paired | -0.04137 | -0.01202 |
| 4 | stacking | 9 | paired | +0.02669 | +0.00084 |
| 4 | threshold | 9 | paired | -0.04170 | -0.01232 |
| 4 | top_k | 9 | paired | -0.02569 | -0.01049 |
| 6 | backward_elimination | 5 | paired | -0.01250 | -0.00163 |
| 6 | best_party | 5 | paired | -0.01250 | -0.00163 |
| 6 | cost_aware | 5 | paired | -0.01250 | -0.00163 |
| 6 | diversity_selection | 5 | paired | -0.01250 | -0.00163 |
| 6 | dynamic_selection | 5 | paired | -0.07970 | -0.01821 |
| 6 | equal_weights | 5 | paired | -0.04835 | -0.00933 |
| 6 | exhaustive_selection | 5 | paired | -0.01250 | -0.00163 |
| 6 | forward_selection | 5 | paired | -0.01250 | -0.00163 |
| 6 | learned_weights | 5 | paired | -0.01655 | -0.00232 |
| 6 | stacking | 5 | paired | +0.01518 | +0.00548 |
| 6 | threshold | 5 | paired | -0.01250 | -0.00163 |
| 6 | top_k | 5 | paired | -0.01250 | -0.00163 |
| 8 | – | 7 | paired | -0.05830 | -0.02814 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02233 | -0.00573 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02046 | -0.00559 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02264 | +0.00305 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07402 | -0.02023 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04356 | -0.01061 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05497 | -0.02567 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01512 | -0.00499 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0141 | 0.1863 | – | – | – |
| 2 | – | – | 20.7113 | – | backward_elimination 0.1809, best_party 0.1598, cost_aware 0.1690, diversity_selection 0.1984, dynamic_selection 0.3980, equal_weights 0.3833, exhaustive_selection 0.2046, forward_selection 0.1904, learned_weights 0.3731, stacking 0.4032, threshold 0.2366, top_k 0.2411 | – | – |
| 3 | – | – | 0.0192 | 0.2475 | – | – | – |
| 4 | – | – | 17.8472 | – | backward_elimination 0.3418, best_party 0.3120, cost_aware 0.2874, diversity_selection 0.3135, dynamic_selection 0.5745, equal_weights 0.5223, exhaustive_selection 0.2508, forward_selection 0.2937, learned_weights 0.5871, stacking 0.4675, threshold 0.4859, top_k 0.2243 | – | – |
| 5 | – | – | 23.5698 | 0.3698 | – | – | – |
| 6 | – | – | 22.4839 | – | backward_elimination 0.2206, best_party 0.2123, cost_aware 0.2395, diversity_selection 0.2314, dynamic_selection 0.4965, equal_weights 0.5431, exhaustive_selection 0.2536, forward_selection 0.2708, learned_weights 0.5004, stacking 0.4986, threshold 0.2500, top_k 0.2478 | – | – |
| 7 | – | – | 22.4550 | 0.2825 | – | – | – |
| 8 | – | – | 0.0227 | 0.2714 | – | – | – |
| 9 | – | – | 24.4975 | 0.2767 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
