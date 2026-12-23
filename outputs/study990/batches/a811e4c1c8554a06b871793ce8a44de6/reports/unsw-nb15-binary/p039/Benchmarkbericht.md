# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65886 | 0.65904 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24807 | 0.32286 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65889 | 0.65906 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.59854 | 0.59911 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66303 | 0.66327 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24619 | 0.32188 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54163 | 0.54544 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66433 | 0.66460 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66341 | 0.66367 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.24708 | 0.32225 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66341 | 0.66367 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54295 | 0.54660 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54234 | 0.54610 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41589 | 0.43904 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33796 | 0.38155 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.02317 | -0.02269 |
| 2 | best_party | 8 | paired | -0.02317 | -0.02269 |
| 2 | cost_aware | 8 | paired | -0.02317 | -0.02269 |
| 2 | diversity_selection | 8 | paired | -0.02317 | -0.02269 |
| 2 | dynamic_selection | 8 | paired | +0.03715 | +0.03724 |
| 2 | equal_weights | 8 | paired | -0.37365 | -0.29894 |
| 2 | exhaustive_selection | 8 | paired | -0.02317 | -0.02269 |
| 2 | forward_selection | 8 | paired | -0.02317 | -0.02269 |
| 2 | learned_weights | 8 | paired | -0.02317 | -0.02269 |
| 2 | stacking | 8 | paired | +0.03717 | +0.03726 |
| 2 | threshold | 8 | paired | -0.02317 | -0.02269 |
| 2 | top_k | 8 | paired | -0.02317 | -0.02269 |
| 3 | backward_elimination | 1 | paired | -0.07972 | -0.07605 |
| 3 | best_party | 1 | paired | -0.07972 | -0.07605 |
| 3 | cost_aware | 1 | paired | -0.07972 | -0.07605 |
| 3 | diversity_selection | 1 | paired | -0.07972 | -0.07605 |
| 3 | dynamic_selection | 1 | paired | +0.04097 | +0.04113 |
| 3 | equal_weights | 1 | paired | -0.37587 | -0.30026 |
| 3 | exhaustive_selection | 1 | paired | -0.07972 | -0.07605 |
| 3 | forward_selection | 1 | paired | -0.07972 | -0.07605 |
| 3 | learned_weights | 1 | paired | -0.08043 | -0.07670 |
| 3 | stacking | 1 | paired | +0.04227 | +0.04245 |
| 3 | threshold | 1 | paired | -0.07972 | -0.07605 |
| 3 | top_k | 1 | paired | -0.07972 | -0.07605 |
| 4 | backward_elimination | 9 | paired | -0.07879 | -0.07522 |
| 4 | best_party | 9 | paired | -0.07879 | -0.07522 |
| 4 | cost_aware | 9 | paired | -0.07879 | -0.07522 |
| 4 | diversity_selection | 9 | paired | -0.07879 | -0.07522 |
| 4 | dynamic_selection | 9 | paired | +0.04167 | +0.04185 |
| 4 | equal_weights | 9 | paired | -0.37465 | -0.29956 |
| 4 | exhaustive_selection | 9 | paired | -0.07879 | -0.07522 |
| 4 | forward_selection | 9 | paired | -0.07879 | -0.07522 |
| 4 | learned_weights | 9 | paired | -0.07878 | -0.07521 |
| 4 | stacking | 9 | paired | +0.04167 | +0.04185 |
| 4 | threshold | 9 | paired | -0.07879 | -0.07522 |
| 4 | top_k | 9 | paired | -0.07879 | -0.07522 |
| 5 | – | 1 | paired | -0.07972 | -0.07605 |
| 6 | – | 9 | paired | -0.20584 | -0.18278 |
| 7 | – | 8 | paired | -0.28375 | -0.24025 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.37472 | -0.29959 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.18977 | -0.16636 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06080 | -0.05820 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03993 | +0.04007 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.06056 | -0.05799 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.04037 | +0.04052 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3485 | 3.2349 | – | – | – |
| 2 | – | – | 0.6696 | – | backward_elimination 2.2617, best_party 1.9566, cost_aware 1.9586, diversity_selection 2.1691, dynamic_selection 3.4978, equal_weights 4.2967, exhaustive_selection 2.0547, forward_selection 1.5536, learned_weights 4.7028, stacking 4.2956, threshold 2.1722, top_k 2.0391 | 23777280 | – |
| 3 | – | – | 0.8083 | – | backward_elimination 1.6833, best_party 1.8727, cost_aware 2.0996, diversity_selection 2.7846, dynamic_selection 4.6757, equal_weights 4.1098, exhaustive_selection 2.3095, forward_selection 2.6503, learned_weights 4.0332, stacking 3.4931, threshold 1.8648, top_k 2.1457 | 24883200 | – |
| 4 | – | – | 0.8401 | – | backward_elimination 2.6963, best_party 2.2038, cost_aware 2.1517, diversity_selection 1.9785, dynamic_selection 4.4733, equal_weights 3.9305, exhaustive_selection 1.5140, forward_selection 1.9639, learned_weights 4.1238, stacking 4.1072, threshold 2.2790, top_k 1.6609 | 25645056 | – |
| 5 | – | – | 0.0361 | 2.0228 | – | 4550656 | – |
| 6 | – | – | 0.0443 | 2.3627 | – | 3047424 | – |
| 7 | – | – | 0.0497 | 2.1819 | – | 3973120 | – |
| 8 | – | – | 0.9235 | 3.3063 | – | – | – |
| 9 | – | – | 0.9065 | 2.6459 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
