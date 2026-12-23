# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.34740 | 0.40986 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.25281 | 0.25176 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31107 | 0.37498 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.23361 | 0.53944 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.31189 | 0.37659 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.18668 | 0.20172 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.18080 | 0.18908 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.18382 | 0.18711 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.25495 | 0.25853 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.18146 | 0.18543 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.21173 | 0.22052 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.17023 | 0.17828 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20827 | 0.21474 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.26185 | 0.26184 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20827 | 0.21474 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20761 | 0.20952 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.20810 | 0.20986 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.06769 | +0.13369 |
| 1 | best_party | 2 | paired | +0.06769 | +0.13369 |
| 1 | cost_aware | 2 | paired | +0.06769 | +0.13369 |
| 1 | diversity_selection | 2 | paired | +0.06769 | +0.13369 |
| 1 | dynamic_selection | 2 | paired | +0.10321 | +0.16696 |
| 1 | equal_weights | 2 | paired | +0.00862 | +0.00886 |
| 1 | exhaustive_selection | 2 | paired | +0.06769 | +0.13369 |
| 1 | forward_selection | 2 | paired | +0.06769 | +0.13369 |
| 1 | learned_weights | 2 | paired | +0.06688 | +0.13207 |
| 1 | stacking | 2 | paired | -0.01059 | +0.29654 |
| 1 | threshold | 2 | paired | +0.06769 | +0.13369 |
| 1 | top_k | 2 | paired | +0.06769 | +0.13369 |
| 3 | – | 6 | paired | -0.02596 | -0.01639 |
| 4 | – | 2 | paired | -0.06339 | -0.05383 |
| 5 | backward_elimination | 6 | paired | -0.00091 | +0.00242 |
| 5 | best_party | 6 | paired | -0.02883 | -0.03100 |
| 5 | cost_aware | 6 | paired | -0.00091 | +0.00242 |
| 5 | diversity_selection | 6 | paired | -0.00091 | +0.00242 |
| 5 | dynamic_selection | 6 | paired | +0.04230 | +0.04042 |
| 5 | equal_weights | 6 | paired | -0.00091 | +0.00242 |
| 5 | exhaustive_selection | 6 | paired | -0.00091 | +0.00242 |
| 5 | forward_selection | 6 | paired | -0.00091 | +0.00242 |
| 5 | learned_weights | 6 | paired | -0.03118 | -0.03267 |
| 5 | stacking | 6 | paired | +0.02203 | +0.32516 |
| 5 | threshold | 6 | paired | -0.00091 | +0.00242 |
| 5 | top_k | 6 | paired | -0.00091 | +0.00242 |
| 7 | – | 9 | paired | -0.03393 | -0.02966 |
| 8 | backward_elimination | 9 | paired | +0.00394 | +0.00192 |
| 8 | best_party | 9 | paired | +0.00394 | +0.00192 |
| 8 | cost_aware | 9 | paired | +0.00394 | +0.00192 |
| 8 | diversity_selection | 9 | paired | +0.00411 | +0.00680 |
| 8 | dynamic_selection | 9 | paired | +0.05769 | +0.05389 |
| 8 | equal_weights | 9 | paired | +0.00411 | +0.00680 |
| 8 | exhaustive_selection | 9 | paired | +0.00394 | +0.00192 |
| 8 | forward_selection | 9 | paired | +0.00394 | +0.00192 |
| 8 | learned_weights | 9 | paired | +0.00345 | +0.00158 |
| 8 | stacking | 9 | paired | +0.03032 | +0.33460 |
| 8 | threshold | 9 | paired | +0.00394 | +0.00192 |
| 8 | top_k | 9 | paired | +0.00394 | +0.00192 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01305 | +0.03366 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00394 | +0.00602 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01427 | +0.03487 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02357 | +0.04601 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02363 | +0.04763 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04110 | -0.03329 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01392 | +0.31876 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06773 | +0.08709 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.7435 | – | backward_elimination 0.5686, best_party 0.5405, cost_aware 0.5615, diversity_selection 0.5386, dynamic_selection 1.2024, equal_weights 1.1860, exhaustive_selection 0.5225, forward_selection 0.5464, learned_weights 1.3268, stacking 1.2356, threshold 0.5589, top_k 0.5359 | 96149504 | – |
| 2 | – | – | 4.6293 | 1.7013 | – | – | – |
| 3 | – | – | 0.0443 | 0.5360 | – | 12472320 | – |
| 4 | – | – | 0.0439 | 0.6148 | – | 13811712 | – |
| 5 | – | – | 1.7521 | – | backward_elimination 1.1305, best_party 0.6497, cost_aware 1.2847, diversity_selection 1.3082, dynamic_selection 1.1994, equal_weights 1.1839, exhaustive_selection 1.0345, forward_selection 1.1413, learned_weights 1.3158, stacking 1.2968, threshold 1.3252, top_k 1.2075 | 96497664 | – |
| 6 | – | – | 4.3058 | 1.2268 | – | – | – |
| 7 | – | – | 0.0444 | 0.5926 | – | 13185024 | – |
| 8 | – | – | 1.7016 | – | backward_elimination 0.5813, best_party 0.5953, cost_aware 0.5532, diversity_selection 1.3208, dynamic_selection 1.2059, equal_weights 1.1835, exhaustive_selection 0.6047, forward_selection 0.6315, learned_weights 1.1440, stacking 1.1590, threshold 0.4844, top_k 0.5370 | 96538624 | – |
| 9 | – | – | 4.3333 | 1.1974 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
