# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50053 | 0.66524 |
| 1 | otto-group | linear_svm | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41092 | 0.54484 |
| 1 | otto-group | linear_svm | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50053 | 0.66524 |
| 1 | otto-group | linear_svm | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50053 | 0.66524 |
| 1 | otto-group | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51886 | 0.70297 |
| 1 | otto-group | linear_svm | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48332 | 0.68027 |
| 1 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50053 | 0.66524 |
| 1 | otto-group | linear_svm | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50053 | 0.66524 |
| 1 | otto-group | linear_svm | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47972 | 0.68124 |
| 1 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64531 | 0.74612 |
| 1 | otto-group | linear_svm | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.41092 | 0.54484 |
| 1 | otto-group | linear_svm | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49515 | 0.68148 |
| 2 | otto-group | linear_svm | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35559 | 0.55042 |
| 3 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28499 | 0.53523 |
| 5 | otto-group | linear_svm | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.69069 |
| 5 | otto-group | linear_svm | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42156 | 0.60286 |
| 5 | otto-group | linear_svm | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.49938 | 0.68059 |
| 5 | otto-group | linear_svm | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.69069 |
| 5 | otto-group | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.52674 | 0.70402 |
| 5 | otto-group | linear_svm | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50124 | 0.68067 |
| 5 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.69069 |
| 5 | otto-group | linear_svm | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.69069 |
| 5 | otto-group | linear_svm | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47156 | 0.65554 |
| 5 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.65446 | 0.74434 |
| 5 | otto-group | linear_svm | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.42156 | 0.60286 |
| 5 | otto-group | linear_svm | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.50403 | 0.69069 |
| 6 | otto-group | linear_svm | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37907 | 0.53862 |
| 6 | otto-group | linear_svm | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.51681 | 0.69813 |
| 6 | otto-group | linear_svm | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47142 | 0.66710 |
| 6 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.48816 | 0.67647 |
| 6 | otto-group | linear_svm | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46803 | 0.66120 |
| 6 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.64725 | 0.74055 |
| 6 | otto-group | linear_svm | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.46390 | 0.64641 |
| 6 | otto-group | linear_svm | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.47804 | 0.65643 |
| 7 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 8 | otto-group | linear_svm | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.36178 | 0.56424 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | -0.16178 | -0.08945 |
| 1 | best_party | 9 | paired | -0.25139 | -0.20984 |
| 1 | cost_aware | 9 | paired | -0.16178 | -0.08945 |
| 1 | diversity_selection | 9 | paired | -0.16178 | -0.08945 |
| 1 | dynamic_selection | 9 | paired | -0.14346 | -0.05171 |
| 1 | equal_weights | 9 | paired | -0.17900 | -0.07442 |
| 1 | exhaustive_selection | 9 | paired | -0.16178 | -0.08945 |
| 1 | forward_selection | 9 | paired | -0.16178 | -0.08945 |
| 1 | learned_weights | 9 | paired | -0.18259 | -0.07345 |
| 1 | stacking | 9 | paired | -0.01701 | -0.00856 |
| 1 | threshold | 9 | paired | -0.25139 | -0.20984 |
| 1 | top_k | 9 | paired | -0.16716 | -0.07321 |
| 2 | – | 7 | paired | -0.31527 | -0.20709 |
| 4 | – | 3 | paired | -0.37929 | -0.21695 |
| 5 | backward_elimination | 7 | paired | -0.16682 | -0.06682 |
| 5 | best_party | 7 | paired | -0.24929 | -0.15465 |
| 5 | cost_aware | 7 | paired | -0.17147 | -0.07692 |
| 5 | diversity_selection | 7 | paired | -0.16682 | -0.06682 |
| 5 | dynamic_selection | 7 | paired | -0.14411 | -0.05349 |
| 5 | equal_weights | 7 | paired | -0.16961 | -0.07684 |
| 5 | exhaustive_selection | 7 | paired | -0.16682 | -0.06682 |
| 5 | forward_selection | 7 | paired | -0.16682 | -0.06682 |
| 5 | learned_weights | 7 | paired | -0.19930 | -0.10197 |
| 5 | stacking | 7 | paired | -0.01639 | -0.01317 |
| 5 | threshold | 7 | paired | -0.24929 | -0.15465 |
| 5 | top_k | 7 | paired | -0.16682 | -0.06682 |
| 6 | backward_elimination | 3 | paired | -0.17613 | -0.07571 |
| 6 | best_party | 3 | paired | -0.28521 | -0.21356 |
| 6 | cost_aware | 3 | paired | -0.17613 | -0.07571 |
| 6 | diversity_selection | 3 | paired | -0.17613 | -0.07571 |
| 6 | dynamic_selection | 3 | paired | -0.14747 | -0.05406 |
| 6 | equal_weights | 3 | paired | -0.19286 | -0.08508 |
| 6 | exhaustive_selection | 3 | paired | -0.17613 | -0.07571 |
| 6 | forward_selection | 3 | paired | -0.17613 | -0.07571 |
| 6 | learned_weights | 3 | paired | -0.19625 | -0.09098 |
| 6 | stacking | 3 | paired | -0.01704 | -0.01164 |
| 6 | threshold | 3 | paired | -0.20038 | -0.10577 |
| 6 | top_k | 3 | paired | -0.18624 | -0.09575 |
| 8 | – | 9 | paired | -0.30054 | -0.19045 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.17341 | -0.07859 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14501 | -0.05309 |
| linear_svm | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.33170 | -0.20483 |
| linear_svm | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.26196 | -0.19268 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01681 | -0.01112 |
| linear_svm | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16979 | -0.08069 |
| linear_svm | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.18049 | -0.07878 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16824 | -0.07733 |
| linear_svm | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19271 | -0.08880 |
| linear_svm | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.23369 | -0.15676 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.9180 | – | backward_elimination 0.0554, best_party 0.0169, cost_aware 0.0459, diversity_selection 0.0441, dynamic_selection 0.0792, equal_weights 0.1196, exhaustive_selection 0.0503, forward_selection 0.0480, learned_weights 0.0903, stacking 0.0669, threshold 0.0159, top_k 0.0532 | – | – |
| 2 | – | – | 0.0054 | 0.0283 | – | – | – |
| 3 | – | – | 12.9171 | 0.0418 | – | – | – |
| 4 | – | – | 0.0049 | 0.0254 | – | – | – |
| 5 | – | – | 6.7780 | – | backward_elimination 0.0537, best_party 0.0147, cost_aware 0.0396, diversity_selection 0.0528, dynamic_selection 0.0726, equal_weights 0.0788, exhaustive_selection 0.0710, forward_selection 0.0612, learned_weights 0.0735, stacking 0.0741, threshold 0.0154, top_k 0.0553 | – | – |
| 6 | – | – | 6.6712 | – | backward_elimination 0.0645, best_party 0.0160, cost_aware 0.0543, diversity_selection 0.0579, dynamic_selection 0.0703, equal_weights 0.0752, exhaustive_selection 0.0703, forward_selection 0.0956, learned_weights 0.0731, stacking 0.0689, threshold 0.0279, top_k 0.0409 | – | – |
| 7 | – | – | 13.7274 | 0.0482 | – | – | – |
| 8 | – | – | 0.0064 | 0.0289 | – | – | – |
| 9 | – | – | 13.4616 | 0.0421 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
