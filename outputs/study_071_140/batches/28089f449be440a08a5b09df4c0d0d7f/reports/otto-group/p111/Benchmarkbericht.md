# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36178 | 0.56424 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50403 | 0.69069 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42156 | 0.60286 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49938 | 0.68059 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50403 | 0.69069 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52674 | 0.70402 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50124 | 0.68067 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50403 | 0.69069 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50403 | 0.69069 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47156 | 0.65554 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65446 | 0.74434 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42156 | 0.60286 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50403 | 0.69069 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28499 | 0.53523 |
| 5 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50053 | 0.66524 |
| 5 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41092 | 0.54484 |
| 5 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50053 | 0.66524 |
| 5 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50053 | 0.66524 |
| 5 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51886 | 0.70297 |
| 5 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48332 | 0.68027 |
| 5 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50053 | 0.66524 |
| 5 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50053 | 0.66524 |
| 5 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47972 | 0.68124 |
| 5 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64531 | 0.74612 |
| 5 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.41092 | 0.54484 |
| 5 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49515 | 0.68148 |
| 6 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37907 | 0.53862 |
| 6 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51681 | 0.69813 |
| 6 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47142 | 0.66710 |
| 6 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46803 | 0.66120 |
| 6 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64725 | 0.74055 |
| 6 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46390 | 0.64641 |
| 6 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47804 | 0.65643 |
| 7 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 8 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.35559 | 0.55042 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.30054 | -0.19045 |
| 3 | backward_elimination | 7 | paired | -0.16682 | -0.06682 |
| 3 | best_party | 7 | paired | -0.24929 | -0.15465 |
| 3 | cost_aware | 7 | paired | -0.17147 | -0.07692 |
| 3 | diversity_selection | 7 | paired | -0.16682 | -0.06682 |
| 3 | dynamic_selection | 7 | paired | -0.14411 | -0.05349 |
| 3 | equal_weights | 7 | paired | -0.16961 | -0.07684 |
| 3 | exhaustive_selection | 7 | paired | -0.16682 | -0.06682 |
| 3 | forward_selection | 7 | paired | -0.16682 | -0.06682 |
| 3 | learned_weights | 7 | paired | -0.19930 | -0.10197 |
| 3 | stacking | 7 | paired | -0.01639 | -0.01317 |
| 3 | threshold | 7 | paired | -0.24929 | -0.15465 |
| 3 | top_k | 7 | paired | -0.16682 | -0.06682 |
| 4 | – | 1 | paired | -0.37929 | -0.21695 |
| 5 | backward_elimination | 9 | paired | -0.16178 | -0.08945 |
| 5 | best_party | 9 | paired | -0.25139 | -0.20984 |
| 5 | cost_aware | 9 | paired | -0.16178 | -0.08945 |
| 5 | diversity_selection | 9 | paired | -0.16178 | -0.08945 |
| 5 | dynamic_selection | 9 | paired | -0.14346 | -0.05171 |
| 5 | equal_weights | 9 | paired | -0.17900 | -0.07442 |
| 5 | exhaustive_selection | 9 | paired | -0.16178 | -0.08945 |
| 5 | forward_selection | 9 | paired | -0.16178 | -0.08945 |
| 5 | learned_weights | 9 | paired | -0.18259 | -0.07345 |
| 5 | stacking | 9 | paired | -0.01701 | -0.00856 |
| 5 | threshold | 9 | paired | -0.25139 | -0.20984 |
| 5 | top_k | 9 | paired | -0.16716 | -0.07321 |
| 6 | backward_elimination | 1 | paired | -0.17613 | -0.07571 |
| 6 | best_party | 1 | paired | -0.28521 | -0.21356 |
| 6 | cost_aware | 1 | paired | -0.17613 | -0.07571 |
| 6 | diversity_selection | 1 | paired | -0.17613 | -0.07571 |
| 6 | dynamic_selection | 1 | paired | -0.14747 | -0.05406 |
| 6 | equal_weights | 1 | paired | -0.19286 | -0.08508 |
| 6 | exhaustive_selection | 1 | paired | -0.17613 | -0.07571 |
| 6 | forward_selection | 1 | paired | -0.17613 | -0.07571 |
| 6 | learned_weights | 1 | paired | -0.19625 | -0.09098 |
| 6 | stacking | 1 | paired | -0.01704 | -0.01164 |
| 6 | threshold | 1 | paired | -0.20038 | -0.10577 |
| 6 | top_k | 1 | paired | -0.18624 | -0.09575 |
| 8 | – | 7 | paired | -0.31527 | -0.20709 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26196 | -0.19268 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.33170 | -0.20483 |
| linear_svm | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17341 | -0.07859 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19271 | -0.08880 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16979 | -0.08069 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14501 | -0.05309 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01681 | -0.01112 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18049 | -0.07878 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.23369 | -0.15676 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 13.0306 | 0.0434 | – | – | – |
| 2 | – | – | 0.0049 | 0.0261 | – | – | – |
| 3 | – | – | 6.9944 | – | backward_elimination 0.0698, best_party 0.0174, cost_aware 0.0521, diversity_selection 0.0615, dynamic_selection 0.0796, equal_weights 0.0771, exhaustive_selection 0.0708, forward_selection 0.0773, learned_weights 0.0725, stacking 0.0789, threshold 0.0383, top_k 0.0668 | – | – |
| 4 | – | – | 0.0041 | 0.0234 | – | – | – |
| 5 | – | – | 6.8723 | – | backward_elimination 0.0456, best_party 0.0151, cost_aware 0.0401, diversity_selection 0.0435, dynamic_selection 0.0681, equal_weights 0.0656, exhaustive_selection 0.0400, forward_selection 0.0405, learned_weights 0.0657, stacking 0.0661, threshold 0.0145, top_k 0.0572 | – | – |
| 6 | – | – | 6.7149 | – | backward_elimination 0.0639, best_party 0.0193, cost_aware 0.0610, diversity_selection 0.0585, dynamic_selection 0.0763, equal_weights 0.0700, exhaustive_selection 0.0564, forward_selection 0.0635, learned_weights 0.0728, stacking 0.0709, threshold 0.0280, top_k 0.0423 | – | – |
| 7 | – | – | 13.6162 | 0.0566 | – | – | – |
| 8 | – | – | 0.0056 | 0.0260 | – | – | – |
| 9 | – | – | 13.0610 | 0.0472 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
