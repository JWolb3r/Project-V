# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59537 | 0.99159 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59351 | 0.99154 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59351 | 0.99154 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59537 | 0.99159 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51104 | 0.99709 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.55817 | 0.99033 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59537 | 0.99159 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59537 | 0.99159 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59027 | 0.99300 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59461 | 0.99294 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59537 | 0.99159 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59314 | 0.99164 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.58071 | 0.98913 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59314 | 0.99164 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49947 | 0.99788 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.54618 | 0.99147 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59314 | 0.99164 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59314 | 0.99164 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57160 | 0.99486 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.49967 | 0.99868 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.54618 | 0.99147 |
| 3 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59314 | 0.99164 |
| 4 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.59351 | 0.99154 |
| 5 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52976 | 0.99782 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.57770 | 0.99168 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64681 | 0.99549 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.83612 | 0.99935 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 6 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.63553 | 0.99487 |
| 7 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 8 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | +0.04023 | +0.01004 |
| 2 | backward_elimination | 8 | paired | +0.05489 | +0.01250 |
| 2 | best_party | 8 | paired | +0.05303 | +0.01245 |
| 2 | cost_aware | 8 | paired | +0.05303 | +0.01245 |
| 2 | diversity_selection | 8 | paired | +0.05489 | +0.01250 |
| 2 | dynamic_selection | 8 | paired | -0.02944 | +0.01799 |
| 2 | equal_weights | 8 | paired | +0.01770 | +0.01124 |
| 2 | exhaustive_selection | 8 | paired | +0.05489 | +0.01250 |
| 2 | forward_selection | 8 | paired | +0.05489 | +0.01250 |
| 2 | learned_weights | 8 | paired | +0.04979 | +0.01390 |
| 2 | stacking | 8 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 8 | paired | +0.05413 | +0.01385 |
| 2 | top_k | 8 | paired | +0.05489 | +0.01250 |
| 3 | backward_elimination | 9 | paired | +0.05266 | +0.01255 |
| 3 | best_party | 9 | paired | +0.04023 | +0.01004 |
| 3 | cost_aware | 9 | paired | +0.04023 | +0.01004 |
| 3 | diversity_selection | 9 | paired | +0.05266 | +0.01255 |
| 3 | dynamic_selection | 9 | paired | -0.04101 | +0.01878 |
| 3 | equal_weights | 9 | paired | +0.00571 | +0.01238 |
| 3 | exhaustive_selection | 9 | paired | +0.05266 | +0.01255 |
| 3 | forward_selection | 9 | paired | +0.05266 | +0.01255 |
| 3 | learned_weights | 9 | paired | +0.03112 | +0.01576 |
| 3 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 3 | threshold | 9 | paired | +0.00571 | +0.01238 |
| 3 | top_k | 9 | paired | +0.05266 | +0.01255 |
| 4 | – | 8 | paired | +0.05303 | +0.01245 |
| 5 | – | 7 | paired | +0.09505 | +0.01578 |
| 6 | backward_elimination | 7 | paired | +0.09505 | +0.01578 |
| 6 | best_party | 7 | paired | +0.09505 | +0.01578 |
| 6 | cost_aware | 7 | paired | +0.09505 | +0.01578 |
| 6 | diversity_selection | 7 | paired | +0.09505 | +0.01578 |
| 6 | dynamic_selection | 7 | paired | -0.01072 | +0.01873 |
| 6 | equal_weights | 7 | paired | +0.03722 | +0.01259 |
| 6 | exhaustive_selection | 7 | paired | +0.09505 | +0.01578 |
| 6 | forward_selection | 7 | paired | +0.09505 | +0.01578 |
| 6 | learned_weights | 7 | paired | +0.10634 | +0.01640 |
| 6 | stacking | 7 | paired | +0.29564 | +0.02026 |
| 6 | threshold | 7 | paired | +0.09505 | +0.01578 |
| 6 | top_k | 7 | paired | +0.09505 | +0.01578 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.07134 | +0.01981 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02021 | +0.01207 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.05163 | +0.01400 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.02706 | +0.01850 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06241 | +0.01536 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06753 | +0.01361 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.06277 | +0.01276 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0548 | 0.2563 | – | 8953856 | – |
| 2 | – | – | 1.1885 | – | backward_elimination 0.2111, best_party 0.1241, cost_aware 0.1425, diversity_selection 0.2445, dynamic_selection 0.6586, equal_weights 0.5392, exhaustive_selection 0.1920, forward_selection 0.3109, learned_weights 0.8144, stacking 0.5941, threshold 0.4825, top_k 0.2495 | 10076160 | – |
| 3 | – | – | 1.3724 | – | backward_elimination 0.2544, best_party 0.1234, cost_aware 0.1117, diversity_selection 0.3605, dynamic_selection 0.8989, equal_weights 0.6422, exhaustive_selection 0.2709, forward_selection 0.3225, learned_weights 1.0270, stacking 0.5642, threshold 0.6617, top_k 0.2832 | 11341824 | – |
| 4 | – | – | 0.0367 | 0.2048 | – | 6217728 | – |
| 5 | – | – | 0.0587 | 0.2102 | – | 7290880 | – |
| 6 | – | – | 1.1740 | – | backward_elimination 0.0958, best_party 0.0764, cost_aware 0.0765, diversity_selection 0.0814, dynamic_selection 0.4465, equal_weights 0.4506, exhaustive_selection 0.0929, forward_selection 0.0989, learned_weights 0.4715, stacking 0.4301, threshold 0.0907, top_k 0.1059 | 11403264 | – |
| 7 | – | – | 0.8663 | 0.2662 | – | – | – |
| 8 | – | – | 0.7616 | 0.2635 | – | – | – |
| 9 | – | – | 0.9179 | 0.2414 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
