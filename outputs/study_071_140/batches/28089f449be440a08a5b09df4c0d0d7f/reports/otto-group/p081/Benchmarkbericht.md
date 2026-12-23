# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38892 | 0.59300 |
| 2 | otto-group | random_forest | 123 | central | identity / 1 | 0.57408 | 0.73045 |
| 3 | otto-group | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41846 | 0.59567 |
| 4 | otto-group | random_forest | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51906 | 0.68665 |
| 4 | otto-group | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45367 | 0.58880 |
| 4 | otto-group | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51906 | 0.68665 |
| 4 | otto-group | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51906 | 0.68665 |
| 4 | otto-group | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55280 | 0.71550 |
| 4 | otto-group | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50829 | 0.69659 |
| 4 | otto-group | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51906 | 0.68665 |
| 4 | otto-group | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51906 | 0.68665 |
| 4 | otto-group | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49983 | 0.69425 |
| 4 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70214 | 0.77335 |
| 4 | otto-group | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.45367 | 0.58880 |
| 4 | otto-group | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51572 | 0.69675 |
| 5 | otto-group | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50925 | 0.68908 |
| 5 | otto-group | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44312 | 0.59963 |
| 5 | otto-group | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51315 | 0.68382 |
| 5 | otto-group | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50568 | 0.69150 |
| 5 | otto-group | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54722 | 0.71105 |
| 5 | otto-group | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49908 | 0.68746 |
| 5 | otto-group | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50925 | 0.68908 |
| 5 | otto-group | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50925 | 0.68908 |
| 5 | otto-group | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51257 | 0.68754 |
| 5 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70442 | 0.76963 |
| 5 | otto-group | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.44312 | 0.59963 |
| 5 | otto-group | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51315 | 0.68382 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58275 | 0.73368 |
| 7 | otto-group | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.31598 | 0.54913 |
| 8 | otto-group | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51880 | 0.69683 |
| 8 | otto-group | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.43161 | 0.62694 |
| 8 | otto-group | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51269 | 0.68883 |
| 8 | otto-group | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51880 | 0.69683 |
| 8 | otto-group | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55621 | 0.71679 |
| 8 | otto-group | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51916 | 0.70103 |
| 8 | otto-group | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51880 | 0.69683 |
| 8 | otto-group | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51880 | 0.69683 |
| 8 | otto-group | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49205 | 0.69013 |
| 8 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70349 | 0.77069 |
| 8 | otto-group | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49980 | 0.69158 |
| 8 | otto-group | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51916 | 0.70103 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.57978 | 0.73069 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.18515 | -0.13744 |
| 3 | – | 6 | paired | -0.16429 | -0.13801 |
| 4 | backward_elimination | 2 | paired | -0.05502 | -0.04379 |
| 4 | best_party | 2 | paired | -0.12041 | -0.14165 |
| 4 | cost_aware | 2 | paired | -0.05502 | -0.04379 |
| 4 | diversity_selection | 2 | paired | -0.05502 | -0.04379 |
| 4 | dynamic_selection | 2 | paired | -0.02128 | -0.01495 |
| 4 | equal_weights | 2 | paired | -0.06579 | -0.03386 |
| 4 | exhaustive_selection | 2 | paired | -0.05502 | -0.04379 |
| 4 | forward_selection | 2 | paired | -0.05502 | -0.04379 |
| 4 | learned_weights | 2 | paired | -0.07425 | -0.03620 |
| 4 | stacking | 2 | paired | +0.12806 | +0.04291 |
| 4 | threshold | 2 | paired | -0.12041 | -0.14165 |
| 4 | top_k | 2 | paired | -0.05836 | -0.03369 |
| 5 | backward_elimination | 9 | paired | -0.07054 | -0.04161 |
| 5 | best_party | 9 | paired | -0.13667 | -0.13106 |
| 5 | cost_aware | 9 | paired | -0.06664 | -0.04686 |
| 5 | diversity_selection | 9 | paired | -0.07411 | -0.03919 |
| 5 | dynamic_selection | 9 | paired | -0.03256 | -0.01963 |
| 5 | equal_weights | 9 | paired | -0.08071 | -0.04323 |
| 5 | exhaustive_selection | 9 | paired | -0.07054 | -0.04161 |
| 5 | forward_selection | 9 | paired | -0.07054 | -0.04161 |
| 5 | learned_weights | 9 | paired | -0.06721 | -0.04315 |
| 5 | stacking | 9 | paired | +0.12464 | +0.03895 |
| 5 | threshold | 9 | paired | -0.13667 | -0.13106 |
| 5 | top_k | 9 | paired | -0.06664 | -0.04686 |
| 7 | – | 9 | paired | -0.26380 | -0.18156 |
| 8 | backward_elimination | 6 | paired | -0.06395 | -0.03685 |
| 8 | best_party | 6 | paired | -0.15114 | -0.10674 |
| 8 | cost_aware | 6 | paired | -0.07006 | -0.04484 |
| 8 | diversity_selection | 6 | paired | -0.06395 | -0.03685 |
| 8 | dynamic_selection | 6 | paired | -0.02654 | -0.01689 |
| 8 | equal_weights | 6 | paired | -0.06359 | -0.03264 |
| 8 | exhaustive_selection | 6 | paired | -0.06395 | -0.03685 |
| 8 | forward_selection | 6 | paired | -0.06395 | -0.03685 |
| 8 | learned_weights | 6 | paired | -0.09070 | -0.04355 |
| 8 | stacking | 6 | paired | +0.12074 | +0.03701 |
| 8 | threshold | 6 | paired | -0.08295 | -0.04210 |
| 8 | top_k | 6 | paired | -0.06359 | -0.03264 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06436 | -0.03994 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13607 | -0.12648 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07739 | -0.04097 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11334 | -0.10493 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02679 | -0.01716 |
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20442 | -0.15234 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.12448 | +0.03962 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06390 | -0.04517 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06317 | -0.04075 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06286 | -0.03773 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07003 | -0.03658 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0461 | 0.0885 | – | – | – |
| 2 | – | – | 2.5085 | 0.0906 | – | – | – |
| 3 | – | – | 0.0710 | 0.0935 | – | – | – |
| 4 | – | – | 6.7113 | – | backward_elimination 0.2483, best_party 0.0699, cost_aware 0.2961, diversity_selection 0.2609, dynamic_selection 0.4502, equal_weights 0.4942, exhaustive_selection 0.4118, forward_selection 0.2741, learned_weights 0.6335, stacking 0.3598, threshold 0.0612, top_k 0.3286 | – | – |
| 5 | – | – | 7.7399 | – | backward_elimination 0.2889, best_party 0.0864, cost_aware 0.1604, diversity_selection 0.2168, dynamic_selection 0.3774, equal_weights 0.3705, exhaustive_selection 0.2799, forward_selection 0.3115, learned_weights 0.4279, stacking 0.5644, threshold 0.1161, top_k 0.1947 | – | – |
| 6 | – | – | 2.4485 | 0.0990 | – | – | – |
| 7 | – | – | 0.0367 | 0.0687 | – | – | – |
| 8 | – | – | 7.5934 | – | backward_elimination 0.3172, best_party 0.0811, cost_aware 0.2312, diversity_selection 0.2787, dynamic_selection 0.3909, equal_weights 0.4665, exhaustive_selection 0.3114, forward_selection 0.2807, learned_weights 0.3537, stacking 0.5168, threshold 0.3128, top_k 0.3677 | – | – |
| 9 | – | – | 2.3247 | 0.0959 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
