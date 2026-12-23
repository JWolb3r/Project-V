# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64703 | 0.75024 |
| 2 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 2 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67631 | 0.75517 |
| 2 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69522 | 0.76883 |
| 2 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64947 | 0.73319 |
| 2 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66929 | 0.75485 |
| 3 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 4 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64947 | 0.73319 |
| 5 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65565 | 0.73295 |
| 6 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64838 | 0.73239 |
| 6 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65176 | 0.75420 |
| 6 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 6 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67395 | 0.75275 |
| 6 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69772 | 0.76761 |
| 6 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64838 | 0.73239 |
| 6 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68076 | 0.75751 |
| 7 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65565 | 0.73295 |
| 7 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65565 | 0.73295 |
| 7 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65464 | 0.74596 |
| 7 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 7 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67565 | 0.74968 |
| 7 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69754 | 0.76495 |
| 7 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65565 | 0.73295 |
| 7 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67577 | 0.75315 |
| 8 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64838 | 0.73239 |
| 9 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.03756 | -0.01244 |
| 2 | best_party | 1 | paired | -0.05738 | -0.03410 |
| 2 | cost_aware | 1 | paired | -0.05738 | -0.03410 |
| 2 | diversity_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | dynamic_selection | 1 | paired | -0.05981 | -0.01705 |
| 2 | equal_weights | 1 | paired | -0.03756 | -0.01244 |
| 2 | exhaustive_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | forward_selection | 1 | paired | -0.03756 | -0.01244 |
| 2 | learned_weights | 1 | paired | -0.03054 | -0.01212 |
| 2 | stacking | 1 | paired | -0.01163 | +0.00154 |
| 2 | threshold | 1 | paired | -0.05738 | -0.03410 |
| 2 | top_k | 1 | paired | -0.03756 | -0.01244 |
| 4 | – | 1 | paired | -0.05738 | -0.03410 |
| 5 | – | 9 | paired | -0.05190 | -0.03458 |
| 6 | backward_elimination | 3 | paired | -0.02737 | -0.01002 |
| 6 | best_party | 3 | paired | -0.05975 | -0.03515 |
| 6 | cost_aware | 3 | paired | -0.02737 | -0.01002 |
| 6 | diversity_selection | 3 | paired | -0.02737 | -0.01002 |
| 6 | dynamic_selection | 3 | paired | -0.05637 | -0.01333 |
| 6 | equal_weights | 3 | paired | -0.02737 | -0.01002 |
| 6 | exhaustive_selection | 3 | paired | -0.02737 | -0.01002 |
| 6 | forward_selection | 3 | paired | -0.02737 | -0.01002 |
| 6 | learned_weights | 3 | paired | -0.03418 | -0.01479 |
| 6 | stacking | 3 | paired | -0.01041 | +0.00008 |
| 6 | threshold | 3 | paired | -0.05975 | -0.03515 |
| 6 | top_k | 3 | paired | -0.02737 | -0.01002 |
| 7 | backward_elimination | 9 | paired | -0.03178 | -0.01438 |
| 7 | best_party | 9 | paired | -0.05190 | -0.03458 |
| 7 | cost_aware | 9 | paired | -0.05190 | -0.03458 |
| 7 | diversity_selection | 9 | paired | -0.03178 | -0.01438 |
| 7 | dynamic_selection | 9 | paired | -0.05291 | -0.02157 |
| 7 | equal_weights | 9 | paired | -0.03178 | -0.01438 |
| 7 | exhaustive_selection | 9 | paired | -0.03178 | -0.01438 |
| 7 | forward_selection | 9 | paired | -0.03178 | -0.01438 |
| 7 | learned_weights | 9 | paired | -0.03190 | -0.01786 |
| 7 | stacking | 9 | paired | -0.01001 | -0.00259 |
| 7 | threshold | 9 | paired | -0.05190 | -0.03458 |
| 7 | top_k | 9 | paired | -0.03178 | -0.01438 |
| 8 | – | 3 | paired | -0.05975 | -0.03515 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04555 | -0.02623 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03221 | -0.01492 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05636 | -0.01732 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.05634 | -0.03461 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03223 | -0.01228 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01068 | -0.00032 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4808 | 5.7292 | – | – | – |
| 2 | – | – | 0.6090 | – | backward_elimination 5.6628, best_party 3.4977, cost_aware 3.1584, diversity_selection 5.0413, dynamic_selection 5.1098, equal_weights 6.2491, exhaustive_selection 6.0193, forward_selection 6.3657, learned_weights 7.5587, stacking 6.0674, threshold 2.5204, top_k 7.1094 | 11018240 | – |
| 3 | – | – | 0.4627 | 5.0178 | – | – | – |
| 4 | – | – | 0.0975 | 4.0207 | – | 1703936 | – |
| 5 | – | – | 0.0897 | 3.4488 | – | 1298432 | – |
| 6 | – | – | 0.6173 | – | backward_elimination 6.2879, best_party 2.7191, cost_aware 5.0247, diversity_selection 7.2089, dynamic_selection 6.1997, equal_weights 6.0890, exhaustive_selection 6.5798, forward_selection 6.6364, learned_weights 5.0358, stacking 7.0895, threshold 2.5998, top_k 5.1513 | 10891264 | – |
| 7 | – | – | 0.5941 | – | backward_elimination 5.0233, best_party 2.4733, cost_aware 2.5932, diversity_selection 5.5976, dynamic_selection 7.1733, equal_weights 5.9293, exhaustive_selection 7.6009, forward_selection 5.3992, learned_weights 5.0840, stacking 5.0378, threshold 3.7850, top_k 7.6114 | 12746752 | – |
| 8 | – | – | 0.1080 | 3.8890 | – | 1425408 | – |
| 9 | – | – | 0.3534 | 3.5778 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
