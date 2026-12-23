# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45135 | 0.51107 |
| 2 | otto-group | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44909 | 0.56084 |
| 2 | otto-group | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44909 | 0.56084 |
| 2 | otto-group | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45135 | 0.51107 |
| 2 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48810 | 0.63049 |
| 2 | otto-group | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45135 | 0.51107 |
| 2 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45135 | 0.51107 |
| 2 | otto-group | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44909 | 0.56084 |
| 2 | otto-group | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45417 | 0.56642 |
| 2 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54484 | 0.67211 |
| 2 | otto-group | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44909 | 0.56084 |
| 2 | otto-group | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45135 | 0.51107 |
| 3 | otto-group | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44909 | 0.56084 |
| 6 | otto-group | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46014 | 0.51042 |
| 6 | otto-group | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45128 | 0.55810 |
| 6 | otto-group | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45128 | 0.55810 |
| 6 | otto-group | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46014 | 0.51042 |
| 6 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50557 | 0.64779 |
| 6 | otto-group | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43704 | 0.49337 |
| 6 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46014 | 0.51042 |
| 6 | otto-group | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46014 | 0.51042 |
| 6 | otto-group | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45697 | 0.56496 |
| 6 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55700 | 0.67696 |
| 6 | otto-group | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45128 | 0.55810 |
| 6 | otto-group | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46014 | 0.51042 |
| 7 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 8 | otto-group | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.45128 | 0.55810 |
| 9 | otto-group | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44638 | 0.50646 |
| 9 | otto-group | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44638 | 0.50646 |
| 9 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48916 | 0.62888 |
| 9 | otto-group | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44638 | 0.50646 |
| 9 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44248 | 0.56230 |
| 9 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54958 | 0.67308 |
| 9 | otto-group | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |
| 9 | otto-group | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.43739 | 0.55769 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.07963 | -0.10246 |
| 2 | best_party | 4 | paired | -0.08190 | -0.05268 |
| 2 | cost_aware | 4 | paired | -0.08190 | -0.05268 |
| 2 | diversity_selection | 4 | paired | -0.07963 | -0.10246 |
| 2 | dynamic_selection | 4 | paired | -0.04289 | +0.01697 |
| 2 | equal_weights | 4 | paired | -0.07963 | -0.10246 |
| 2 | exhaustive_selection | 4 | paired | -0.07963 | -0.10246 |
| 2 | forward_selection | 4 | paired | -0.08190 | -0.05268 |
| 2 | learned_weights | 4 | paired | -0.07681 | -0.04711 |
| 2 | stacking | 4 | paired | +0.01386 | +0.05858 |
| 2 | threshold | 4 | paired | -0.08190 | -0.05268 |
| 2 | top_k | 4 | paired | -0.07963 | -0.10246 |
| 3 | – | 1 | paired | -0.09490 | -0.05535 |
| 5 | – | 4 | paired | -0.08190 | -0.05268 |
| 6 | backward_elimination | 7 | paired | -0.07817 | -0.10674 |
| 6 | best_party | 7 | paired | -0.08703 | -0.05907 |
| 6 | cost_aware | 7 | paired | -0.08703 | -0.05907 |
| 6 | diversity_selection | 7 | paired | -0.07817 | -0.10674 |
| 6 | dynamic_selection | 7 | paired | -0.03274 | +0.03062 |
| 6 | equal_weights | 7 | paired | -0.10127 | -0.12379 |
| 6 | exhaustive_selection | 7 | paired | -0.07817 | -0.10674 |
| 6 | forward_selection | 7 | paired | -0.07817 | -0.10674 |
| 6 | learned_weights | 7 | paired | -0.08134 | -0.05220 |
| 6 | stacking | 7 | paired | +0.01868 | +0.05979 |
| 6 | threshold | 7 | paired | -0.08703 | -0.05907 |
| 6 | top_k | 7 | paired | -0.07817 | -0.10674 |
| 8 | – | 7 | paired | -0.08703 | -0.05907 |
| 9 | backward_elimination | 1 | paired | -0.08591 | -0.10658 |
| 9 | best_party | 1 | paired | -0.09490 | -0.05535 |
| 9 | cost_aware | 1 | paired | -0.09490 | -0.05535 |
| 9 | diversity_selection | 1 | paired | -0.08591 | -0.10658 |
| 9 | dynamic_selection | 1 | paired | -0.04313 | +0.01584 |
| 9 | equal_weights | 1 | paired | -0.08591 | -0.10658 |
| 9 | exhaustive_selection | 1 | paired | -0.09490 | -0.05535 |
| 9 | forward_selection | 1 | paired | -0.09490 | -0.05535 |
| 9 | learned_weights | 1 | paired | -0.08982 | -0.05074 |
| 9 | stacking | 1 | paired | +0.01729 | +0.06004 |
| 9 | threshold | 1 | paired | -0.09490 | -0.05535 |
| 9 | top_k | 1 | paired | -0.09490 | -0.05535 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08499 | -0.07159 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01661 | +0.05947 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08124 | -0.10526 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08424 | -0.08818 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.03958 | +0.02114 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08894 | -0.11094 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08266 | -0.05002 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08124 | -0.10526 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08424 | -0.08818 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08794 | -0.05570 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5614 | 0.3405 | – | – | – |
| 2 | – | – | 0.5767 | – | backward_elimination 0.4142, best_party 0.0907, cost_aware 0.0968, diversity_selection 0.3506, dynamic_selection 0.3779, equal_weights 0.2904, exhaustive_selection 0.3363, forward_selection 0.0992, learned_weights 0.3415, stacking 0.3442, threshold 0.0996, top_k 0.3857 | 13758464 | – |
| 3 | – | – | 0.0353 | 0.1355 | – | 2777088 | – |
| 4 | – | – | 0.4221 | 0.3645 | – | – | – |
| 5 | – | – | 0.0399 | 0.1436 | – | 3235840 | – |
| 6 | – | – | 0.5163 | – | backward_elimination 0.2257, best_party 0.1175, cost_aware 0.1132, diversity_selection 0.1877, dynamic_selection 0.3583, equal_weights 0.4535, exhaustive_selection 0.2449, forward_selection 0.2070, learned_weights 0.2629, stacking 0.3466, threshold 0.1038, top_k 0.2116 | 10821632 | – |
| 7 | – | – | 0.5228 | 0.5402 | – | – | – |
| 8 | – | – | 0.0407 | 0.1355 | – | 1470464 | – |
| 9 | – | – | 0.7990 | – | backward_elimination 0.2906, best_party 0.1113, cost_aware 0.0932, diversity_selection 0.3828, dynamic_selection 0.4559, equal_weights 0.2978, exhaustive_selection 0.0911, forward_selection 0.1085, learned_weights 0.3275, stacking 0.3779, threshold 0.1298, top_k 0.1201 | 12775424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
