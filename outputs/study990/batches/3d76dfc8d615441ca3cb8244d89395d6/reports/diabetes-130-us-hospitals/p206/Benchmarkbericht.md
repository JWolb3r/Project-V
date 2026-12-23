# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | knn | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34364 | 0.49963 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35715 | 0.52929 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31778 | 0.54558 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34610 | 0.54311 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34971 | 0.54311 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31752 | 0.55451 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34610 | 0.54311 |
| 2 | diabetes-130-us-hospitals | knn | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35898 | 0.52357 |
| 3 | diabetes-130-us-hospitals | knn | 42 | central | identity / 1 | 0.36784 | 0.54106 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35969 | 0.53220 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31790 | 0.54654 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34213 | 0.54453 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34883 | 0.54595 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32086 | 0.54879 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34213 | 0.54453 |
| 4 | diabetes-130-us-hospitals | knn | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.36725 | 0.52554 |
| 5 | diabetes-130-us-hospitals | knn | 456 | central | identity / 1 | 0.36744 | 0.53490 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35088 | 0.52037 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.31726 | 0.54471 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34365 | 0.54067 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.53609 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32032 | 0.54919 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34365 | 0.54067 |
| 6 | diabetes-130-us-hospitals | knn | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35959 | 0.50870 |
| 7 | diabetes-130-us-hospitals | knn | 123 | central | identity / 1 | 0.37112 | 0.53946 |
| 8 | diabetes-130-us-hospitals | knn | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34066 | 0.49331 |
| 9 | diabetes-130-us-hospitals | knn | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33602 | 0.50710 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02380 | -0.03527 |
| 2 | backward_elimination | 7 | paired | -0.01213 | -0.01589 |
| 2 | best_party | 7 | paired | -0.01213 | -0.01589 |
| 2 | cost_aware | 7 | paired | -0.01213 | -0.01589 |
| 2 | diversity_selection | 7 | paired | -0.01397 | -0.01017 |
| 2 | dynamic_selection | 7 | paired | -0.05334 | +0.00612 |
| 2 | equal_weights | 7 | paired | -0.02501 | +0.00365 |
| 2 | exhaustive_selection | 7 | paired | -0.01213 | -0.01589 |
| 2 | forward_selection | 7 | paired | -0.01213 | -0.01589 |
| 2 | learned_weights | 7 | paired | -0.02141 | +0.00365 |
| 2 | stacking | 7 | paired | -0.05359 | +0.01505 |
| 2 | threshold | 7 | paired | -0.02501 | +0.00365 |
| 2 | top_k | 7 | paired | -0.01213 | -0.01589 |
| 4 | backward_elimination | 3 | paired | -0.00060 | -0.01551 |
| 4 | best_party | 3 | paired | -0.00060 | -0.01551 |
| 4 | cost_aware | 3 | paired | -0.00060 | -0.01551 |
| 4 | diversity_selection | 3 | paired | -0.00815 | -0.00886 |
| 4 | dynamic_selection | 3 | paired | -0.04995 | +0.00548 |
| 4 | equal_weights | 3 | paired | -0.02572 | +0.00347 |
| 4 | exhaustive_selection | 3 | paired | -0.00060 | -0.01551 |
| 4 | forward_selection | 3 | paired | -0.00060 | -0.01551 |
| 4 | learned_weights | 3 | paired | -0.01901 | +0.00489 |
| 4 | stacking | 3 | paired | -0.04698 | +0.00773 |
| 4 | threshold | 3 | paired | -0.02572 | +0.00347 |
| 4 | top_k | 3 | paired | -0.00060 | -0.01551 |
| 6 | backward_elimination | 5 | paired | -0.00786 | -0.02621 |
| 6 | best_party | 5 | paired | -0.00786 | -0.02621 |
| 6 | cost_aware | 5 | paired | -0.00786 | -0.02621 |
| 6 | diversity_selection | 5 | paired | -0.01656 | -0.01453 |
| 6 | dynamic_selection | 5 | paired | -0.05018 | +0.00980 |
| 6 | equal_weights | 5 | paired | -0.02379 | +0.00576 |
| 6 | exhaustive_selection | 5 | paired | -0.00786 | -0.02621 |
| 6 | forward_selection | 5 | paired | -0.00786 | -0.02621 |
| 6 | learned_weights | 5 | paired | -0.02244 | +0.00118 |
| 6 | stacking | 5 | paired | -0.04713 | +0.01429 |
| 6 | threshold | 5 | paired | -0.02379 | +0.00576 |
| 6 | top_k | 5 | paired | -0.00786 | -0.02621 |
| 8 | – | 7 | paired | -0.03045 | -0.04615 |
| 9 | – | 3 | paired | -0.03182 | -0.03396 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / best_party | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02869 | -0.03846 |
| knn | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05116 | +0.00713 |
| knn | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01289 | -0.01119 |
| knn | party_local / top_k | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02484 | +0.00430 |
| knn | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00686 | -0.01920 |
| knn | party_local / threshold | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02484 | +0.00430 |
| knn | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02095 | +0.00324 |
| knn | party_local / stacking | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04923 | +0.01236 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2048 | 18.1541 | – | 14024704 | – |
| 2 | – | – | 2.0354 | – | backward_elimination 29.1603, best_party 28.1474, cost_aware 21.7197, diversity_selection 49.5181, dynamic_selection 89.1413, equal_weights 97.0670, exhaustive_selection 26.1383, forward_selection 27.4355, learned_weights 105.2428, stacking 96.0968, threshold 108.0101, top_k 28.1708 | 95703040 | – |
| 3 | – | – | 3.0757 | 55.1322 | – | – | – |
| 4 | – | – | 2.1287 | – | backward_elimination 26.5493, best_party 23.9889, cost_aware 22.8691, diversity_selection 41.7237, dynamic_selection 96.6936, equal_weights 97.7159, exhaustive_selection 19.9160, forward_selection 23.4511, learned_weights 98.7735, stacking 102.7686, threshold 101.9085, top_k 24.3574 | 99377152 | – |
| 5 | – | – | 3.3480 | 57.1568 | – | – | – |
| 6 | – | – | 2.1241 | – | backward_elimination 15.5594, best_party 11.7276, cost_aware 14.0005, diversity_selection 27.7201, dynamic_selection 92.7711, equal_weights 97.1636, exhaustive_selection 10.9277, forward_selection 15.2502, learned_weights 111.4429, stacking 115.0573, threshold 110.2121, top_k 15.1253 | 97648640 | – |
| 7 | – | – | 3.1903 | 56.2248 | – | – | – |
| 8 | – | – | 0.0857 | 8.8215 | – | 13041664 | – |
| 9 | – | – | 0.1990 | 17.9404 | – | 13275136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
