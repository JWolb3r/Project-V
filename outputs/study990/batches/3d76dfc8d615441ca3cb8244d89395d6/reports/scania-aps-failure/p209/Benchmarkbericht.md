# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | knn | 42 | central | identity / 1 | 0.83213 | 0.98700 |
| 2 | scania-aps-failure | knn | 123 | central | identity / 1 | 0.83569 | 0.98775 |
| 3 | scania-aps-failure | knn | 456 | central | identity / 1 | 0.83282 | 0.98738 |
| 4 | scania-aps-failure | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82210 | 0.98725 |
| 4 | scania-aps-failure | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79192 | 0.98506 |
| 4 | scania-aps-failure | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79192 | 0.98506 |
| 4 | scania-aps-failure | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79192 | 0.98506 |
| 4 | scania-aps-failure | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78175 | 0.98544 |
| 4 | scania-aps-failure | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81608 | 0.98706 |
| 4 | scania-aps-failure | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82210 | 0.98725 |
| 4 | scania-aps-failure | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79192 | 0.98506 |
| 4 | scania-aps-failure | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81551 | 0.98700 |
| 4 | scania-aps-failure | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86906 | 0.98981 |
| 4 | scania-aps-failure | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81608 | 0.98706 |
| 4 | scania-aps-failure | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.82210 | 0.98725 |
| 5 | scania-aps-failure | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81245 | 0.98687 |
| 5 | scania-aps-failure | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78639 | 0.98456 |
| 5 | scania-aps-failure | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78639 | 0.98456 |
| 5 | scania-aps-failure | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78639 | 0.98456 |
| 5 | scania-aps-failure | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77200 | 0.98506 |
| 5 | scania-aps-failure | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81245 | 0.98687 |
| 5 | scania-aps-failure | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81204 | 0.98669 |
| 5 | scania-aps-failure | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78639 | 0.98456 |
| 5 | scania-aps-failure | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81557 | 0.98694 |
| 5 | scania-aps-failure | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86689 | 0.98950 |
| 5 | scania-aps-failure | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81245 | 0.98687 |
| 5 | scania-aps-failure | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81204 | 0.98669 |
| 6 | scania-aps-failure | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76899 | 0.98350 |
| 7 | scania-aps-failure | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79736 | 0.98506 |
| 8 | scania-aps-failure | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80115 | 0.98544 |
| 9 | scania-aps-failure | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81295 | 0.98700 |
| 9 | scania-aps-failure | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79736 | 0.98506 |
| 9 | scania-aps-failure | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79736 | 0.98506 |
| 9 | scania-aps-failure | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79736 | 0.98506 |
| 9 | scania-aps-failure | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78527 | 0.98575 |
| 9 | scania-aps-failure | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81295 | 0.98700 |
| 9 | scania-aps-failure | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80992 | 0.98681 |
| 9 | scania-aps-failure | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79736 | 0.98506 |
| 9 | scania-aps-failure | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.83136 | 0.98781 |
| 9 | scania-aps-failure | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87242 | 0.98987 |
| 9 | scania-aps-failure | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81295 | 0.98700 |
| 9 | scania-aps-failure | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.81295 | 0.98700 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | backward_elimination | 2 | paired | -0.01360 | -0.00050 |
| 4 | best_party | 2 | paired | -0.04377 | -0.00269 |
| 4 | cost_aware | 2 | paired | -0.04377 | -0.00269 |
| 4 | diversity_selection | 2 | paired | -0.04377 | -0.00269 |
| 4 | dynamic_selection | 2 | paired | -0.05395 | -0.00231 |
| 4 | equal_weights | 2 | paired | -0.01962 | -0.00069 |
| 4 | exhaustive_selection | 2 | paired | -0.01360 | -0.00050 |
| 4 | forward_selection | 2 | paired | -0.04377 | -0.00269 |
| 4 | learned_weights | 2 | paired | -0.02019 | -0.00075 |
| 4 | stacking | 2 | paired | +0.03336 | +0.00206 |
| 4 | threshold | 2 | paired | -0.01962 | -0.00069 |
| 4 | top_k | 2 | paired | -0.01360 | -0.00050 |
| 5 | backward_elimination | 1 | paired | -0.01968 | -0.00013 |
| 5 | best_party | 1 | paired | -0.04574 | -0.00244 |
| 5 | cost_aware | 1 | paired | -0.04574 | -0.00244 |
| 5 | diversity_selection | 1 | paired | -0.04574 | -0.00244 |
| 5 | dynamic_selection | 1 | paired | -0.06013 | -0.00194 |
| 5 | equal_weights | 1 | paired | -0.01968 | -0.00013 |
| 5 | exhaustive_selection | 1 | paired | -0.02009 | -0.00031 |
| 5 | forward_selection | 1 | paired | -0.04574 | -0.00244 |
| 5 | learned_weights | 1 | paired | -0.01656 | -0.00006 |
| 5 | stacking | 1 | paired | +0.03476 | +0.00250 |
| 5 | threshold | 1 | paired | -0.01968 | -0.00013 |
| 5 | top_k | 1 | paired | -0.02009 | -0.00031 |
| 6 | – | 2 | paired | -0.06670 | -0.00425 |
| 7 | – | 3 | paired | -0.03546 | -0.00231 |
| 8 | – | 1 | paired | -0.03098 | -0.00156 |
| 9 | backward_elimination | 3 | paired | -0.01987 | -0.00038 |
| 9 | best_party | 3 | paired | -0.03546 | -0.00231 |
| 9 | cost_aware | 3 | paired | -0.03546 | -0.00231 |
| 9 | diversity_selection | 3 | paired | -0.03546 | -0.00231 |
| 9 | dynamic_selection | 3 | paired | -0.04756 | -0.00162 |
| 9 | equal_weights | 3 | paired | -0.01987 | -0.00038 |
| 9 | exhaustive_selection | 3 | paired | -0.02290 | -0.00056 |
| 9 | forward_selection | 3 | paired | -0.03546 | -0.00231 |
| 9 | learned_weights | 3 | paired | -0.00146 | +0.00044 |
| 9 | stacking | 3 | paired | +0.03960 | +0.00250 |
| 9 | threshold | 3 | paired | -0.01987 | -0.00038 |
| 9 | top_k | 3 | paired | -0.01987 | -0.00038 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01772 | -0.00033 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01972 | -0.00040 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05388 | -0.00196 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01786 | -0.00040 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04438 | -0.00271 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01274 | -0.00013 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01886 | -0.00046 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03591 | +0.00235 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01972 | -0.00040 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04166 | -0.00248 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.4686 | 12.0709 | – | – | – |
| 2 | – | – | 1.1259 | 9.5397 | – | – | – |
| 3 | – | – | 1.1770 | 10.6687 | – | – | – |
| 4 | – | – | 2.4469 | – | backward_elimination 9.7662, best_party 3.0517, cost_aware 3.8171, diversity_selection 4.0873, dynamic_selection 17.5843, equal_weights 19.6993, exhaustive_selection 8.5289, forward_selection 2.6412, learned_weights 16.1676, stacking 18.9759, threshold 19.6069, top_k 11.8999 | 23166976 | – |
| 5 | – | – | 2.5023 | – | backward_elimination 28.5768, best_party 6.0297, cost_aware 6.8757, diversity_selection 5.5755, dynamic_selection 25.0824, equal_weights 32.2857, exhaustive_selection 18.5779, forward_selection 4.0923, learned_weights 30.6436, stacking 28.3483, threshold 31.4990, top_k 15.0991 | 22892544 | – |
| 6 | – | – | 0.1900 | 3.3470 | – | 4157440 | – |
| 7 | – | – | 0.1971 | 3.8046 | – | 4722688 | – |
| 8 | – | – | 0.2314 | 3.9156 | – | 3182592 | – |
| 9 | – | – | 2.9126 | – | backward_elimination 31.1502, best_party 7.4268, cost_aware 5.9902, diversity_selection 4.7071, dynamic_selection 17.3738, equal_weights 24.4942, exhaustive_selection 19.1168, forward_selection 7.8077, learned_weights 27.3164, stacking 31.6917, threshold 29.4510, top_k 28.4112 | 22953984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
