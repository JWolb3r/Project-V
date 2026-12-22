# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75594 | 0.98419 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79615 | 0.98556 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79615 | 0.98556 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78060 | 0.98494 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71720 | 0.98288 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75634 | 0.98413 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75009 | 0.98369 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78060 | 0.98494 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76695 | 0.98456 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81061 | 0.98631 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75634 | 0.98413 |
| 1 | scania-aps-failure | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78060 | 0.98494 |
| 2 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 3 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 4 | scania-aps-failure | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79995 | 0.98600 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77439 | 0.98438 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80619 | 0.98625 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80619 | 0.98625 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74737 | 0.98394 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79115 | 0.98581 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80619 | 0.98625 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80619 | 0.98625 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79170 | 0.98587 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82098 | 0.98706 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79115 | 0.98581 |
| 5 | scania-aps-failure | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80339 | 0.98631 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73189 | 0.98337 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76988 | 0.98481 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78830 | 0.98531 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81282 | 0.98656 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76988 | 0.98481 |
| 7 | scania-aps-failure | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79314 | 0.98513 |
| 8 | scania-aps-failure | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75597 | 0.98319 |
| 9 | scania-aps-failure | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76650 | 0.98369 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.08485 | -0.00400 |
| 1 | best_party | 6 | paired | -0.04464 | -0.00262 |
| 1 | cost_aware | 6 | paired | -0.04464 | -0.00262 |
| 1 | diversity_selection | 6 | paired | -0.06019 | -0.00325 |
| 1 | dynamic_selection | 6 | paired | -0.12360 | -0.00531 |
| 1 | equal_weights | 6 | paired | -0.08445 | -0.00406 |
| 1 | exhaustive_selection | 6 | paired | -0.09070 | -0.00450 |
| 1 | forward_selection | 6 | paired | -0.06019 | -0.00325 |
| 1 | learned_weights | 6 | paired | -0.07385 | -0.00362 |
| 1 | stacking | 6 | paired | -0.03019 | -0.00187 |
| 1 | threshold | 6 | paired | -0.08445 | -0.00406 |
| 1 | top_k | 6 | paired | -0.06019 | -0.00325 |
| 4 | – | 2 | paired | -0.05488 | -0.00356 |
| 5 | backward_elimination | 3 | paired | -0.04563 | -0.00238 |
| 5 | best_party | 3 | paired | -0.07118 | -0.00400 |
| 5 | cost_aware | 3 | paired | -0.03938 | -0.00213 |
| 5 | diversity_selection | 3 | paired | -0.03938 | -0.00213 |
| 5 | dynamic_selection | 3 | paired | -0.09820 | -0.00444 |
| 5 | equal_weights | 3 | paired | -0.05442 | -0.00256 |
| 5 | exhaustive_selection | 3 | paired | -0.03938 | -0.00213 |
| 5 | forward_selection | 3 | paired | -0.03938 | -0.00213 |
| 5 | learned_weights | 3 | paired | -0.05387 | -0.00250 |
| 5 | stacking | 3 | paired | -0.02459 | -0.00131 |
| 5 | threshold | 3 | paired | -0.05442 | -0.00256 |
| 5 | top_k | 3 | paired | -0.04218 | -0.00206 |
| 7 | backward_elimination | 2 | paired | -0.05488 | -0.00356 |
| 7 | best_party | 2 | paired | -0.05488 | -0.00356 |
| 7 | cost_aware | 2 | paired | -0.05488 | -0.00356 |
| 7 | diversity_selection | 2 | paired | -0.05488 | -0.00356 |
| 7 | dynamic_selection | 2 | paired | -0.11613 | -0.00531 |
| 7 | equal_weights | 2 | paired | -0.07814 | -0.00388 |
| 7 | exhaustive_selection | 2 | paired | -0.05488 | -0.00356 |
| 7 | forward_selection | 2 | paired | -0.05488 | -0.00356 |
| 7 | learned_weights | 2 | paired | -0.05973 | -0.00338 |
| 7 | stacking | 2 | paired | -0.03521 | -0.00213 |
| 7 | threshold | 2 | paired | -0.07814 | -0.00388 |
| 7 | top_k | 2 | paired | -0.05488 | -0.00356 |
| 8 | – | 3 | paired | -0.08960 | -0.00519 |
| 9 | – | 6 | paired | -0.07429 | -0.00450 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07293 | -0.00442 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05148 | -0.00298 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06248 | -0.00317 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07234 | -0.00350 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04630 | -0.00277 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11264 | -0.00502 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02999 | -0.00177 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05148 | -0.00298 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05242 | -0.00296 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.07234 | -0.00350 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05690 | -0.00340 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06166 | -0.00340 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06179 | -0.00331 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 3.5531 | – | backward_elimination 0.0608, best_party 0.0156, cost_aware 0.0159, diversity_selection 0.0455, dynamic_selection 0.0809, equal_weights 0.0782, exhaustive_selection 0.0331, forward_selection 0.0296, learned_weights 0.0760, stacking 0.0784, threshold 0.0807, top_k 0.0305 | – | – |
| 2 | – | – | 38.7684 | 0.0645 | – | – | – |
| 3 | – | – | 39.6078 | 0.0643 | – | – | – |
| 4 | – | – | 0.0063 | 0.0261 | – | – | – |
| 5 | – | – | 2.3260 | – | backward_elimination 0.0454, best_party 0.0158, cost_aware 0.0312, diversity_selection 0.0314, dynamic_selection 0.0765, equal_weights 0.0742, exhaustive_selection 0.0303, forward_selection 0.0306, learned_weights 0.0767, stacking 0.0776, threshold 0.0801, top_k 0.0451 | – | – |
| 6 | – | – | 40.2272 | 0.0662 | – | – | – |
| 7 | – | – | 2.2085 | – | backward_elimination 0.0158, best_party 0.0159, cost_aware 0.0157, diversity_selection 0.0153, dynamic_selection 0.0759, equal_weights 0.0738, exhaustive_selection 0.0203, forward_selection 0.0167, learned_weights 0.0827, stacking 0.0739, threshold 0.0731, top_k 0.0166 | – | – |
| 8 | – | – | 0.0073 | 0.0283 | – | – | – |
| 9 | – | – | 0.0072 | 0.0266 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
