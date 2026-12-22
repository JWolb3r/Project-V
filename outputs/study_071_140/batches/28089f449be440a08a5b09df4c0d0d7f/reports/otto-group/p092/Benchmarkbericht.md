# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54397 | 0.66976 |
| 2 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59037 | 0.73352 |
| 2 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60186 | 0.73723 |
| 2 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66555 | 0.75234 |
| 2 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 2 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59810 | 0.73634 |
| 3 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54397 | 0.66976 |
| 4 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54693 | 0.68520 |
| 4 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.57524 | 0.72689 |
| 4 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58429 | 0.72875 |
| 4 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66733 | 0.75242 |
| 4 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 4 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59221 | 0.73449 |
| 5 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55689 | 0.67720 |
| 6 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 7 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54693 | 0.68520 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55689 | 0.67720 |
| 9 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58804 | 0.73327 |
| 9 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59598 | 0.73610 |
| 9 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.66716 | 0.75549 |
| 9 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |
| 9 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59814 | 0.73651 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | -0.07275 | -0.02117 |
| 2 | best_party | 6 | paired | -0.12688 | -0.08775 |
| 2 | cost_aware | 6 | paired | -0.07275 | -0.02117 |
| 2 | diversity_selection | 6 | paired | -0.07275 | -0.02117 |
| 2 | dynamic_selection | 6 | paired | -0.08048 | -0.02400 |
| 2 | equal_weights | 6 | paired | -0.07275 | -0.02117 |
| 2 | exhaustive_selection | 6 | paired | -0.07275 | -0.02117 |
| 2 | forward_selection | 6 | paired | -0.07275 | -0.02117 |
| 2 | learned_weights | 6 | paired | -0.06899 | -0.02028 |
| 2 | stacking | 6 | paired | -0.00530 | -0.00517 |
| 2 | threshold | 6 | paired | -0.07275 | -0.02117 |
| 2 | top_k | 6 | paired | -0.07275 | -0.02117 |
| 3 | – | 6 | paired | -0.12688 | -0.08775 |
| 4 | backward_elimination | 1 | paired | -0.07207 | -0.01770 |
| 4 | best_party | 1 | paired | -0.11736 | -0.06698 |
| 4 | cost_aware | 1 | paired | -0.07207 | -0.01770 |
| 4 | diversity_selection | 1 | paired | -0.07207 | -0.01770 |
| 4 | dynamic_selection | 1 | paired | -0.08904 | -0.02529 |
| 4 | equal_weights | 1 | paired | -0.07207 | -0.01770 |
| 4 | exhaustive_selection | 1 | paired | -0.07207 | -0.01770 |
| 4 | forward_selection | 1 | paired | -0.07207 | -0.01770 |
| 4 | learned_weights | 1 | paired | -0.08000 | -0.02343 |
| 4 | stacking | 1 | paired | +0.00305 | +0.00024 |
| 4 | threshold | 1 | paired | -0.07207 | -0.01770 |
| 4 | top_k | 1 | paired | -0.07207 | -0.01770 |
| 5 | – | 8 | paired | -0.10542 | -0.07749 |
| 7 | – | 1 | paired | -0.11736 | -0.06698 |
| 9 | backward_elimination | 8 | paired | -0.06418 | -0.01818 |
| 9 | best_party | 8 | paired | -0.10542 | -0.07749 |
| 9 | cost_aware | 8 | paired | -0.06418 | -0.01818 |
| 9 | diversity_selection | 8 | paired | -0.06418 | -0.01818 |
| 9 | dynamic_selection | 8 | paired | -0.07428 | -0.02141 |
| 9 | equal_weights | 8 | paired | -0.06418 | -0.01818 |
| 9 | exhaustive_selection | 8 | paired | -0.06418 | -0.01818 |
| 9 | forward_selection | 8 | paired | -0.06418 | -0.01818 |
| 9 | learned_weights | 8 | paired | -0.06633 | -0.01858 |
| 9 | stacking | 8 | paired | +0.00484 | +0.00081 |
| 9 | threshold | 8 | paired | -0.06418 | -0.01818 |
| 9 | top_k | 8 | paired | -0.06418 | -0.01818 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07177 | -0.02077 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00086 | -0.00137 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11655 | -0.07741 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |
| linear_svm | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11655 | -0.07741 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08127 | -0.02357 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06967 | -0.01902 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 12.7269 | 0.0412 | – | – | – |
| 2 | – | – | 7.7331 | – | backward_elimination 0.0525, best_party 0.0341, cost_aware 0.0479, diversity_selection 0.0424, dynamic_selection 0.0481, equal_weights 0.0445, exhaustive_selection 0.0454, forward_selection 0.0431, learned_weights 0.0474, stacking 0.0436, threshold 0.0435, top_k 0.0432 | – | – |
| 3 | – | – | 0.0066 | 0.0321 | – | – | – |
| 4 | – | – | 7.9955 | – | backward_elimination 0.0470, best_party 0.0230, cost_aware 0.0571, diversity_selection 0.0447, dynamic_selection 0.0593, equal_weights 0.0425, exhaustive_selection 0.0478, forward_selection 0.0438, learned_weights 0.0417, stacking 0.0687, threshold 0.0425, top_k 0.0424 | – | – |
| 5 | – | – | 0.0074 | 0.0306 | – | – | – |
| 6 | – | – | 10.8829 | 0.0392 | – | – | – |
| 7 | – | – | 0.0082 | 0.0374 | – | – | – |
| 8 | – | – | 13.0178 | 0.0552 | – | – | – |
| 9 | – | – | 8.4529 | – | backward_elimination 0.0415, best_party 0.0213, cost_aware 0.0396, diversity_selection 0.0589, dynamic_selection 0.0455, equal_weights 0.0409, exhaustive_selection 0.0415, forward_selection 0.0410, learned_weights 0.0410, stacking 0.0410, threshold 0.0401, top_k 0.0376 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
