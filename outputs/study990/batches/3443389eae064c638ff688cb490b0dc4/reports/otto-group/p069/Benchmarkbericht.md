# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | random_forest | 123 | central | identity / 1 | 0.57517 | 0.73053 |
| 2 | otto-group | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53544 | 0.70305 |
| 3 | otto-group | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54664 | 0.71073 |
| 4 | otto-group | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58268 | 0.72746 |
| 4 | otto-group | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54401 | 0.71574 |
| 4 | otto-group | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68785 | 0.76261 |
| 4 | otto-group | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 4 | otto-group | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 5 | otto-group | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 5 | otto-group | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53544 | 0.70305 |
| 5 | otto-group | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53544 | 0.70305 |
| 5 | otto-group | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 5 | otto-group | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59209 | 0.73206 |
| 5 | otto-group | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 5 | otto-group | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 5 | otto-group | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 5 | otto-group | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53544 | 0.70305 |
| 5 | otto-group | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69904 | 0.77262 |
| 5 | otto-group | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53544 | 0.70305 |
| 5 | otto-group | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54851 | 0.71808 |
| 6 | otto-group | random_forest | 456 | central | identity / 1 | 0.58255 | 0.73344 |
| 7 | otto-group | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.58881 | 0.72802 |
| 7 | otto-group | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 7 | otto-group | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69051 | 0.76252 |
| 7 | otto-group | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54664 | 0.71073 |
| 7 | otto-group | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54431 | 0.71340 |
| 8 | otto-group | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55707 | 0.70911 |
| 9 | otto-group | random_forest | 42 | central | identity / 1 | 0.58074 | 0.73093 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.03973 | -0.02747 |
| 3 | – | 9 | paired | -0.03411 | -0.02020 |
| 4 | backward_elimination | 6 | paired | -0.02548 | -0.02432 |
| 4 | best_party | 6 | paired | -0.02548 | -0.02432 |
| 4 | cost_aware | 6 | paired | -0.02548 | -0.02432 |
| 4 | diversity_selection | 6 | paired | -0.02548 | -0.02432 |
| 4 | dynamic_selection | 6 | paired | +0.00012 | -0.00598 |
| 4 | equal_weights | 6 | paired | -0.03855 | -0.01770 |
| 4 | exhaustive_selection | 6 | paired | -0.02548 | -0.02432 |
| 4 | forward_selection | 6 | paired | -0.02548 | -0.02432 |
| 4 | learned_weights | 6 | paired | -0.02548 | -0.02432 |
| 4 | stacking | 6 | paired | +0.10529 | +0.02917 |
| 4 | threshold | 6 | paired | -0.02548 | -0.02432 |
| 4 | top_k | 6 | paired | -0.02548 | -0.02432 |
| 5 | backward_elimination | 1 | paired | -0.02666 | -0.01244 |
| 5 | best_party | 1 | paired | -0.03973 | -0.02747 |
| 5 | cost_aware | 1 | paired | -0.03973 | -0.02747 |
| 5 | diversity_selection | 1 | paired | -0.02666 | -0.01244 |
| 5 | dynamic_selection | 1 | paired | +0.01692 | +0.00154 |
| 5 | equal_weights | 1 | paired | -0.02666 | -0.01244 |
| 5 | exhaustive_selection | 1 | paired | -0.02666 | -0.01244 |
| 5 | forward_selection | 1 | paired | -0.02666 | -0.01244 |
| 5 | learned_weights | 1 | paired | -0.03973 | -0.02747 |
| 5 | stacking | 1 | paired | +0.12387 | +0.04210 |
| 5 | threshold | 1 | paired | -0.03973 | -0.02747 |
| 5 | top_k | 1 | paired | -0.02666 | -0.01244 |
| 7 | backward_elimination | 9 | paired | -0.03643 | -0.01753 |
| 7 | best_party | 9 | paired | -0.03411 | -0.02020 |
| 7 | cost_aware | 9 | paired | -0.03411 | -0.02020 |
| 7 | diversity_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | dynamic_selection | 9 | paired | +0.00807 | -0.00291 |
| 7 | equal_weights | 9 | paired | -0.03643 | -0.01753 |
| 7 | exhaustive_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | forward_selection | 9 | paired | -0.03643 | -0.01753 |
| 7 | learned_weights | 9 | paired | -0.03411 | -0.02020 |
| 7 | stacking | 9 | paired | +0.10977 | +0.03159 |
| 7 | threshold | 9 | paired | -0.03411 | -0.02020 |
| 7 | top_k | 9 | paired | -0.03643 | -0.01753 |
| 8 | – | 6 | paired | -0.02548 | -0.02432 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00837 | -0.00245 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03388 | -0.01589 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.11298 | +0.03429 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02952 | -0.01810 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03311 | -0.02400 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.9713 | 0.3189 | – | – | – |
| 2 | – | – | 0.1639 | 0.2049 | – | 2052096 | – |
| 3 | – | – | 0.1883 | 0.2016 | – | 3538944 | – |
| 4 | – | – | 6.9545 | – | backward_elimination 0.2040, best_party 0.2006, cost_aware 0.2106, diversity_selection 0.2210, dynamic_selection 0.3613, equal_weights 0.3663, exhaustive_selection 0.1734, forward_selection 0.1894, learned_weights 0.3358, stacking 0.3614, threshold 0.2346, top_k 0.1546 | 11853824 | – |
| 5 | – | – | 6.8731 | – | backward_elimination 0.2973, best_party 0.1535, cost_aware 0.1560, diversity_selection 0.3967, dynamic_selection 0.3366, equal_weights 0.3777, exhaustive_selection 0.3869, forward_selection 0.3531, learned_weights 0.3178, stacking 0.2868, threshold 0.1601, top_k 0.2753 | 12210176 | – |
| 6 | – | – | 4.8492 | 0.3104 | – | – | – |
| 7 | – | – | 7.4911 | – | backward_elimination 0.2562, best_party 0.1450, cost_aware 0.1401, diversity_selection 0.2407, dynamic_selection 0.2481, equal_weights 0.2427, exhaustive_selection 0.3011, forward_selection 0.2807, learned_weights 0.2516, stacking 0.2324, threshold 0.1304, top_k 0.2321 | 13238272 | – |
| 8 | – | – | 0.1577 | 0.2443 | – | 1990656 | – |
| 9 | – | – | 5.8175 | 0.3060 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
