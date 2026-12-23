# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63160 | 0.87371 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63160 | 0.87371 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64755 | 0.88267 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64755 | 0.88267 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47081 | 0.88300 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50952 | 0.88035 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64755 | 0.88267 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64755 | 0.88267 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54756 | 0.88477 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58389 | 0.88621 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63160 | 0.87371 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63160 | 0.87371 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64538 | 0.88278 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63160 | 0.87371 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64617 | 0.87593 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64538 | 0.88278 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51224 | 0.88477 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54187 | 0.88709 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57807 | 0.88621 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65388 | 0.87814 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56208 | 0.88356 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64814 | 0.88433 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65263 | 0.88024 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65263 | 0.88024 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50704 | 0.88278 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65263 | 0.88024 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65263 | 0.88024 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57508 | 0.88798 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58393 | 0.88787 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64814 | 0.88433 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65263 | 0.88024 |
| 9 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64814 | 0.88433 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.01675 | +0.03583 |
| 2 | best_party | 4 | paired | -0.01675 | +0.03583 |
| 2 | cost_aware | 4 | paired | -0.00080 | +0.04479 |
| 2 | diversity_selection | 4 | paired | -0.00080 | +0.04479 |
| 2 | dynamic_selection | 4 | paired | -0.17754 | +0.04512 |
| 2 | equal_weights | 4 | paired | -0.13883 | +0.04246 |
| 2 | exhaustive_selection | 4 | paired | -0.00080 | +0.04479 |
| 2 | forward_selection | 4 | paired | -0.00080 | +0.04479 |
| 2 | learned_weights | 4 | paired | -0.10079 | +0.04689 |
| 2 | stacking | 4 | paired | -0.06446 | +0.04832 |
| 2 | threshold | 4 | paired | -0.01675 | +0.03583 |
| 2 | top_k | 4 | paired | -0.01675 | +0.03583 |
| 3 | – | 5 | paired | -0.01740 | +0.03450 |
| 6 | – | 4 | paired | -0.01675 | +0.03583 |
| 7 | backward_elimination | 5 | paired | -0.01661 | +0.02765 |
| 7 | best_party | 5 | paired | -0.01740 | +0.03450 |
| 7 | cost_aware | 5 | paired | -0.00890 | +0.02986 |
| 7 | diversity_selection | 5 | paired | -0.00890 | +0.02986 |
| 7 | dynamic_selection | 5 | paired | -0.19385 | +0.03472 |
| 7 | equal_weights | 5 | paired | -0.15054 | +0.03649 |
| 7 | exhaustive_selection | 5 | paired | -0.00890 | +0.02986 |
| 7 | forward_selection | 5 | paired | -0.00890 | +0.02986 |
| 7 | learned_weights | 5 | paired | -0.12091 | +0.03881 |
| 7 | stacking | 5 | paired | -0.08471 | +0.03793 |
| 7 | threshold | 5 | paired | -0.00890 | +0.02986 |
| 7 | top_k | 5 | paired | -0.00890 | +0.02986 |
| 8 | backward_elimination | 1 | paired | -0.09485 | +0.03926 |
| 8 | best_party | 1 | paired | -0.00879 | +0.04003 |
| 8 | cost_aware | 1 | paired | -0.00430 | +0.03594 |
| 8 | diversity_selection | 1 | paired | -0.00430 | +0.03594 |
| 8 | dynamic_selection | 1 | paired | -0.18799 | +0.03870 |
| 8 | equal_weights | 1 | paired | -0.14989 | +0.03848 |
| 8 | exhaustive_selection | 1 | paired | -0.00430 | +0.03594 |
| 8 | forward_selection | 1 | paired | -0.00430 | +0.03594 |
| 8 | learned_weights | 1 | paired | -0.08185 | +0.04368 |
| 8 | stacking | 1 | paired | -0.07300 | +0.04357 |
| 8 | threshold | 1 | paired | -0.00879 | +0.04003 |
| 8 | top_k | 1 | paired | -0.00430 | +0.03594 |
| 9 | – | 1 | paired | -0.00879 | +0.04003 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00466 | +0.03686 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01431 | +0.03679 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18646 | +0.03951 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00466 | +0.03686 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00466 | +0.03686 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04274 | +0.03424 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14642 | +0.03915 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10118 | +0.04313 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00466 | +0.03686 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01148 | +0.03524 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01431 | +0.03679 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07406 | +0.04327 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00998 | +0.03388 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3925 | 0.1255 | – | – | – |
| 2 | – | – | 0.6948 | – | backward_elimination 0.0489, best_party 0.0281, cost_aware 0.0793, diversity_selection 0.0804, dynamic_selection 0.1685, equal_weights 0.2115, exhaustive_selection 0.0509, forward_selection 0.0771, learned_weights 0.1413, stacking 0.1288, threshold 0.0244, top_k 0.0370 | 6803456 | – |
| 3 | – | – | 0.0303 | 0.0618 | – | 2179072 | – |
| 4 | – | – | 0.5895 | 0.1251 | – | – | – |
| 5 | – | – | 0.2707 | 0.1029 | – | – | – |
| 6 | – | – | 0.0290 | 0.0668 | – | 1638400 | – |
| 7 | – | – | 0.6649 | – | backward_elimination 0.0687, best_party 0.0302, cost_aware 0.0725, diversity_selection 0.0599, dynamic_selection 0.2236, equal_weights 0.1455, exhaustive_selection 0.0524, forward_selection 0.0724, learned_weights 0.1701, stacking 0.1984, threshold 0.0768, top_k 0.0528 | 6385664 | – |
| 8 | – | – | 0.6566 | – | backward_elimination 0.1813, best_party 0.0417, cost_aware 0.0947, diversity_selection 0.1772, dynamic_selection 0.1568, equal_weights 0.1416, exhaustive_selection 0.0608, forward_selection 0.0883, learned_weights 0.1602, stacking 0.1715, threshold 0.0326, top_k 0.0778 | 5705728 | – |
| 9 | – | – | 0.0415 | 0.0783 | – | 303104 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
