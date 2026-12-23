# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59314 | 0.99164 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59314 | 0.99164 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49947 | 0.99788 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54618 | 0.99147 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59314 | 0.99164 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59314 | 0.99164 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57160 | 0.99486 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54618 | 0.99147 |
| 1 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59314 | 0.99164 |
| 2 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52976 | 0.99782 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57770 | 0.99168 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64681 | 0.99549 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83612 | 0.99935 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 3 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.63553 | 0.99487 |
| 4 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59351 | 0.99154 |
| 6 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59537 | 0.99159 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59351 | 0.99154 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59351 | 0.99154 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59537 | 0.99159 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51104 | 0.99709 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55817 | 0.99033 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59537 | 0.99159 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59537 | 0.99159 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59027 | 0.99300 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59461 | 0.99294 |
| 7 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.59537 | 0.99159 |
| 8 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.58071 | 0.98913 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.05266 | +0.01255 |
| 1 | best_party | 9 | paired | +0.04023 | +0.01004 |
| 1 | cost_aware | 9 | paired | +0.04023 | +0.01004 |
| 1 | diversity_selection | 9 | paired | +0.05266 | +0.01255 |
| 1 | dynamic_selection | 9 | paired | -0.04101 | +0.01878 |
| 1 | equal_weights | 9 | paired | +0.00571 | +0.01238 |
| 1 | exhaustive_selection | 9 | paired | +0.05266 | +0.01255 |
| 1 | forward_selection | 9 | paired | +0.05266 | +0.01255 |
| 1 | learned_weights | 9 | paired | +0.03112 | +0.01576 |
| 1 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 1 | threshold | 9 | paired | +0.00571 | +0.01238 |
| 1 | top_k | 9 | paired | +0.05266 | +0.01255 |
| 2 | – | 4 | paired | +0.09505 | +0.01578 |
| 3 | backward_elimination | 4 | paired | +0.09505 | +0.01578 |
| 3 | best_party | 4 | paired | +0.09505 | +0.01578 |
| 3 | cost_aware | 4 | paired | +0.09505 | +0.01578 |
| 3 | diversity_selection | 4 | paired | +0.09505 | +0.01578 |
| 3 | dynamic_selection | 4 | paired | -0.01072 | +0.01873 |
| 3 | equal_weights | 4 | paired | +0.03722 | +0.01259 |
| 3 | exhaustive_selection | 4 | paired | +0.09505 | +0.01578 |
| 3 | forward_selection | 4 | paired | +0.09505 | +0.01578 |
| 3 | learned_weights | 4 | paired | +0.10634 | +0.01640 |
| 3 | stacking | 4 | paired | +0.29564 | +0.02026 |
| 3 | threshold | 4 | paired | +0.09505 | +0.01578 |
| 3 | top_k | 4 | paired | +0.09505 | +0.01578 |
| 5 | – | 6 | paired | +0.05303 | +0.01245 |
| 7 | backward_elimination | 6 | paired | +0.05489 | +0.01250 |
| 7 | best_party | 6 | paired | +0.05303 | +0.01245 |
| 7 | cost_aware | 6 | paired | +0.05303 | +0.01245 |
| 7 | diversity_selection | 6 | paired | +0.05489 | +0.01250 |
| 7 | dynamic_selection | 6 | paired | -0.02944 | +0.01799 |
| 7 | equal_weights | 6 | paired | +0.01770 | +0.01124 |
| 7 | exhaustive_selection | 6 | paired | +0.05489 | +0.01250 |
| 7 | forward_selection | 6 | paired | +0.05489 | +0.01250 |
| 7 | learned_weights | 6 | paired | +0.04979 | +0.01390 |
| 7 | stacking | 6 | paired | -0.04081 | +0.01959 |
| 7 | threshold | 6 | paired | +0.05413 | +0.01385 |
| 7 | top_k | 6 | paired | +0.05489 | +0.01250 |
| 8 | – | 9 | paired | +0.04023 | +0.01004 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.05163 | +0.01400 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.07134 | +0.01981 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02706 | +0.01850 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06241 | +0.01536 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02021 | +0.01207 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5300 | – | backward_elimination 0.1901, best_party 0.0934, cost_aware 0.1217, diversity_selection 0.2014, dynamic_selection 0.7852, equal_weights 0.5576, exhaustive_selection 0.1897, forward_selection 0.1872, learned_weights 0.8992, stacking 0.6535, threshold 0.6025, top_k 0.2673 | 10514432 | – |
| 2 | – | – | 0.0469 | 0.2540 | – | 10010624 | – |
| 3 | – | – | 1.4155 | – | backward_elimination 0.1576, best_party 0.1003, cost_aware 0.1268, diversity_selection 0.1373, dynamic_selection 0.7150, equal_weights 0.7061, exhaustive_selection 0.1259, forward_selection 0.1226, learned_weights 0.6972, stacking 0.5825, threshold 0.0736, top_k 0.1039 | 9588736 | – |
| 4 | – | – | 0.8117 | 0.3959 | – | – | – |
| 5 | – | – | 0.0585 | 0.2701 | – | 7176192 | – |
| 6 | – | – | 0.8360 | 0.3328 | – | – | – |
| 7 | – | – | 1.4114 | – | backward_elimination 0.1787, best_party 0.0991, cost_aware 0.0741, diversity_selection 0.2043, dynamic_selection 0.4659, equal_weights 0.4428, exhaustive_selection 0.2053, forward_selection 0.1479, learned_weights 0.4721, stacking 0.4280, threshold 0.2772, top_k 0.1985 | 9814016 | – |
| 8 | – | – | 0.0706 | 0.5825 | – | 9461760 | – |
| 9 | – | – | 0.7558 | 0.2689 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
