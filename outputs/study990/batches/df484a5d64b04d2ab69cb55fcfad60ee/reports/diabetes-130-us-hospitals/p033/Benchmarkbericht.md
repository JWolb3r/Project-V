# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21334 | 0.21584 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29296 | 0.29487 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20430 | 0.20224 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23984 | 0.24212 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26772 | 0.26809 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.20919 | 0.21558 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22272 | 0.22425 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.18644 | 0.19140 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.25943 | 0.26243 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.17978 | 0.19224 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21265 | 0.22126 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.18644 | 0.19140 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.22333 | 0.22469 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.21334 | 0.21584 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00435 | -0.00078 |
| 2 | best_party | 1 | paired | -0.03085 | -0.02706 |
| 2 | cost_aware | 1 | paired | -0.00435 | -0.00078 |
| 2 | diversity_selection | 1 | paired | -0.00435 | -0.00078 |
| 2 | dynamic_selection | 1 | paired | +0.04876 | +0.05197 |
| 2 | equal_weights | 1 | paired | -0.00435 | -0.00078 |
| 2 | exhaustive_selection | 1 | paired | -0.00435 | -0.00078 |
| 2 | forward_selection | 1 | paired | -0.00435 | -0.00078 |
| 2 | learned_weights | 1 | paired | -0.03989 | -0.04066 |
| 2 | stacking | 1 | paired | -0.01059 | +0.29654 |
| 2 | threshold | 1 | paired | -0.00435 | -0.00078 |
| 2 | top_k | 1 | paired | -0.00435 | -0.00078 |
| 4 | backward_elimination | 3 | paired | +0.01917 | +0.01675 |
| 4 | best_party | 3 | paired | +0.01917 | +0.01675 |
| 4 | cost_aware | 3 | paired | +0.01917 | +0.01675 |
| 4 | diversity_selection | 3 | paired | +0.01917 | +0.01675 |
| 4 | dynamic_selection | 3 | paired | +0.06356 | +0.06015 |
| 4 | equal_weights | 3 | paired | +0.00503 | +0.00764 |
| 4 | exhaustive_selection | 3 | paired | +0.01917 | +0.01675 |
| 4 | forward_selection | 3 | paired | +0.01917 | +0.01675 |
| 4 | learned_weights | 3 | paired | +0.01856 | +0.01631 |
| 4 | stacking | 3 | paired | +0.03032 | +0.33460 |
| 4 | threshold | 3 | paired | +0.01917 | +0.01675 |
| 4 | top_k | 3 | paired | +0.01917 | +0.01675 |
| 5 | backward_elimination | 9 | paired | +0.00001 | +0.00316 |
| 5 | best_party | 9 | paired | -0.02621 | -0.02670 |
| 5 | cost_aware | 9 | paired | +0.00001 | +0.00316 |
| 5 | diversity_selection | 9 | paired | +0.00001 | +0.00316 |
| 5 | dynamic_selection | 9 | paired | +0.04678 | +0.04432 |
| 5 | equal_weights | 9 | paired | +0.00001 | +0.00316 |
| 5 | exhaustive_selection | 9 | paired | +0.00001 | +0.00316 |
| 5 | forward_selection | 9 | paired | +0.00001 | +0.00316 |
| 5 | learned_weights | 9 | paired | -0.03286 | -0.02586 |
| 5 | stacking | 9 | paired | +0.02203 | +0.32516 |
| 5 | threshold | 9 | paired | +0.00001 | +0.00316 |
| 5 | top_k | 9 | paired | +0.00001 | +0.00316 |
| 6 | – | 9 | paired | -0.02621 | -0.02670 |
| 7 | – | 3 | paired | +0.01917 | +0.01675 |
| 8 | – | 1 | paired | -0.03085 | -0.02706 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01806 | -0.01674 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01263 | -0.01234 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05303 | +0.05215 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01392 | +0.31876 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00023 | +0.00334 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01263 | -0.01234 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00494 | +0.00638 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.1804 | 1.4458 | – | – | – |
| 2 | – | – | 1.8526 | – | backward_elimination 1.8466, best_party 0.8883, cost_aware 1.5828, diversity_selection 1.5110, dynamic_selection 1.8235, equal_weights 1.4735, exhaustive_selection 1.3569, forward_selection 1.3007, learned_weights 1.8264, stacking 1.7644, threshold 1.8465, top_k 1.5875 | 99024896 | – |
| 3 | – | – | 5.2057 | 1.3376 | – | – | – |
| 4 | – | – | 1.6343 | – | backward_elimination 0.9913, best_party 0.5922, cost_aware 0.5614, diversity_selection 0.6670, dynamic_selection 1.6893, equal_weights 1.7480, exhaustive_selection 0.7837, forward_selection 0.9905, learned_weights 1.7761, stacking 1.9506, threshold 1.0425, top_k 1.0203 | 93179904 | – |
| 5 | – | – | 1.7948 | – | backward_elimination 2.0384, best_party 1.0703, cost_aware 1.9867, diversity_selection 1.9620, dynamic_selection 2.6231, equal_weights 2.2587, exhaustive_selection 2.0235, forward_selection 1.6171, learned_weights 1.2483, stacking 1.8702, threshold 1.5021, top_k 1.2561 | 93859840 | – |
| 6 | – | – | 0.0366 | 1.0492 | – | 24637440 | – |
| 7 | – | – | 0.0420 | 1.1859 | – | 31850496 | – |
| 8 | – | – | 0.0416 | 0.9525 | – | 24993792 | – |
| 9 | – | – | 4.5996 | 1.2745 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
