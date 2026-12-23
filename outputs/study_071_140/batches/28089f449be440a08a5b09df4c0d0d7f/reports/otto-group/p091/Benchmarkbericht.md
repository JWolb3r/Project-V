# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55689 | 0.67720 |
| 2 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58804 | 0.73327 |
| 2 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59598 | 0.73610 |
| 2 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66716 | 0.75549 |
| 2 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 2 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59814 | 0.73651 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54397 | 0.66976 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59037 | 0.73352 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60186 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66555 | 0.75234 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59810 | 0.73634 |
| 4 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55689 | 0.67720 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54397 | 0.66976 |
| 7 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54693 | 0.68520 |
| 7 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57524 | 0.72689 |
| 7 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58429 | 0.72875 |
| 7 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66733 | 0.75242 |
| 7 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 7 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.59221 | 0.73449 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.54693 | 0.68520 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.06418 | -0.01818 |
| 2 | best_party | 8 | paired | -0.10542 | -0.07749 |
| 2 | cost_aware | 8 | paired | -0.06418 | -0.01818 |
| 2 | diversity_selection | 8 | paired | -0.06418 | -0.01818 |
| 2 | dynamic_selection | 8 | paired | -0.07428 | -0.02141 |
| 2 | equal_weights | 8 | paired | -0.06418 | -0.01818 |
| 2 | exhaustive_selection | 8 | paired | -0.06418 | -0.01818 |
| 2 | forward_selection | 8 | paired | -0.06418 | -0.01818 |
| 2 | learned_weights | 8 | paired | -0.06633 | -0.01858 |
| 2 | stacking | 8 | paired | +0.00484 | +0.00081 |
| 2 | threshold | 8 | paired | -0.06418 | -0.01818 |
| 2 | top_k | 8 | paired | -0.06418 | -0.01818 |
| 3 | backward_elimination | 5 | paired | -0.07275 | -0.02117 |
| 3 | best_party | 5 | paired | -0.12688 | -0.08775 |
| 3 | cost_aware | 5 | paired | -0.07275 | -0.02117 |
| 3 | diversity_selection | 5 | paired | -0.07275 | -0.02117 |
| 3 | dynamic_selection | 5 | paired | -0.08048 | -0.02400 |
| 3 | equal_weights | 5 | paired | -0.07275 | -0.02117 |
| 3 | exhaustive_selection | 5 | paired | -0.07275 | -0.02117 |
| 3 | forward_selection | 5 | paired | -0.07275 | -0.02117 |
| 3 | learned_weights | 5 | paired | -0.06899 | -0.02028 |
| 3 | stacking | 5 | paired | -0.00530 | -0.00517 |
| 3 | threshold | 5 | paired | -0.07275 | -0.02117 |
| 3 | top_k | 5 | paired | -0.07275 | -0.02117 |
| 4 | – | 8 | paired | -0.10542 | -0.07749 |
| 6 | – | 5 | paired | -0.12688 | -0.08775 |
| 7 | backward_elimination | 1 | paired | -0.07207 | -0.01770 |
| 7 | best_party | 1 | paired | -0.11736 | -0.06698 |
| 7 | cost_aware | 1 | paired | -0.07207 | -0.01770 |
| 7 | diversity_selection | 1 | paired | -0.07207 | -0.01770 |
| 7 | dynamic_selection | 1 | paired | -0.08904 | -0.02529 |
| 7 | equal_weights | 1 | paired | -0.07207 | -0.01770 |
| 7 | exhaustive_selection | 1 | paired | -0.07207 | -0.01770 |
| 7 | forward_selection | 1 | paired | -0.07207 | -0.01770 |
| 7 | learned_weights | 1 | paired | -0.08000 | -0.02343 |
| 7 | stacking | 1 | paired | +0.00305 | +0.00024 |
| 7 | threshold | 1 | paired | -0.07207 | -0.01770 |
| 7 | top_k | 1 | paired | -0.07207 | -0.01770 |
| 9 | – | 1 | paired | -0.11736 | -0.06698 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08127 | -0.02357 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11655 | -0.07741 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07177 | -0.02077 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11655 | -0.07741 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | -0.00137 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.9009 | 0.0412 | – | – | – |
| 2 | – | – | 8.7318 | – | backward_elimination 0.0432, best_party 0.0313, cost_aware 0.0396, diversity_selection 0.0436, dynamic_selection 0.0426, equal_weights 0.0437, exhaustive_selection 0.0520, forward_selection 0.0431, learned_weights 0.0664, stacking 0.0519, threshold 0.0693, top_k 0.0507 | – | – |
| 3 | – | – | 7.7273 | – | backward_elimination 0.0525, best_party 0.0235, cost_aware 0.0478, diversity_selection 0.0483, dynamic_selection 0.0602, equal_weights 0.0435, exhaustive_selection 0.0461, forward_selection 0.0432, learned_weights 0.0435, stacking 0.0453, threshold 0.0429, top_k 0.0500 | – | – |
| 4 | – | – | 0.0074 | 0.0299 | – | – | – |
| 5 | – | – | 11.0091 | 0.0419 | – | – | – |
| 6 | – | – | 0.0064 | 0.0289 | – | – | – |
| 7 | – | – | 8.0425 | – | backward_elimination 0.0485, best_party 0.0238, cost_aware 0.0436, diversity_selection 0.0415, dynamic_selection 0.0462, equal_weights 0.0442, exhaustive_selection 0.0456, forward_selection 0.0450, learned_weights 0.0458, stacking 0.0478, threshold 0.0434, top_k 0.0391 | – | – |
| 8 | – | – | 13.3726 | 0.0467 | – | – | – |
| 9 | – | – | 0.0070 | 0.0320 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
