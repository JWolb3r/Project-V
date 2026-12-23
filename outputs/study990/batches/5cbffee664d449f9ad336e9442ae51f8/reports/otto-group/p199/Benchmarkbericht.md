# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | knn | 123 | central | identity / 1 | 0.70685 | 0.76729 |
| 2 | otto-group | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61038 | 0.70540 |
| 3 | otto-group | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63851 | 0.72600 |
| 3 | otto-group | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61410 | 0.70863 |
| 3 | otto-group | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63851 | 0.72600 |
| 3 | otto-group | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63851 | 0.72600 |
| 3 | otto-group | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62442 | 0.73618 |
| 3 | otto-group | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64180 | 0.73537 |
| 3 | otto-group | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63851 | 0.72600 |
| 3 | otto-group | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63851 | 0.72600 |
| 3 | otto-group | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63898 | 0.73198 |
| 3 | otto-group | knn | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69371 | 0.76252 |
| 3 | otto-group | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61410 | 0.70863 |
| 3 | otto-group | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64180 | 0.73537 |
| 4 | otto-group | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61345 | 0.70297 |
| 5 | otto-group | knn | 456 | central | identity / 1 | 0.70813 | 0.76753 |
| 6 | otto-group | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61410 | 0.70863 |
| 7 | otto-group | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 7 | otto-group | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61038 | 0.70540 |
| 7 | otto-group | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65108 | 0.73618 |
| 7 | otto-group | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 7 | otto-group | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63202 | 0.74119 |
| 7 | otto-group | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 7 | otto-group | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 7 | otto-group | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 7 | otto-group | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64128 | 0.73279 |
| 7 | otto-group | knn | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69904 | 0.76810 |
| 7 | otto-group | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61038 | 0.70540 |
| 7 | otto-group | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64093 | 0.74038 |
| 8 | otto-group | knn | 42 | central | identity / 1 | 0.70755 | 0.76753 |
| 9 | otto-group | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |
| 9 | otto-group | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61345 | 0.70297 |
| 9 | otto-group | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64327 | 0.73190 |
| 9 | otto-group | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |
| 9 | otto-group | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62228 | 0.73465 |
| 9 | otto-group | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |
| 9 | otto-group | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |
| 9 | otto-group | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |
| 9 | otto-group | knn | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64283 | 0.72818 |
| 9 | otto-group | knn | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68940 | 0.76204 |
| 9 | otto-group | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61345 | 0.70297 |
| 9 | otto-group | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63861 | 0.73780 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09647 | -0.06189 |
| 3 | backward_elimination | 8 | paired | -0.06904 | -0.04153 |
| 3 | best_party | 8 | paired | -0.09346 | -0.05890 |
| 3 | cost_aware | 8 | paired | -0.06904 | -0.04153 |
| 3 | diversity_selection | 8 | paired | -0.06904 | -0.04153 |
| 3 | dynamic_selection | 8 | paired | -0.08313 | -0.03135 |
| 3 | equal_weights | 8 | paired | -0.06575 | -0.03216 |
| 3 | exhaustive_selection | 8 | paired | -0.06904 | -0.04153 |
| 3 | forward_selection | 8 | paired | -0.06904 | -0.04153 |
| 3 | learned_weights | 8 | paired | -0.06857 | -0.03555 |
| 3 | stacking | 8 | paired | -0.01384 | -0.00501 |
| 3 | threshold | 8 | paired | -0.09346 | -0.05890 |
| 3 | top_k | 8 | paired | -0.06575 | -0.03216 |
| 4 | – | 5 | paired | -0.09467 | -0.06456 |
| 6 | – | 8 | paired | -0.09346 | -0.05890 |
| 7 | backward_elimination | 1 | paired | -0.06591 | -0.02691 |
| 7 | best_party | 1 | paired | -0.09647 | -0.06189 |
| 7 | cost_aware | 1 | paired | -0.05577 | -0.03111 |
| 7 | diversity_selection | 1 | paired | -0.06591 | -0.02691 |
| 7 | dynamic_selection | 1 | paired | -0.07482 | -0.02610 |
| 7 | equal_weights | 1 | paired | -0.06591 | -0.02691 |
| 7 | exhaustive_selection | 1 | paired | -0.06591 | -0.02691 |
| 7 | forward_selection | 1 | paired | -0.06591 | -0.02691 |
| 7 | learned_weights | 1 | paired | -0.06556 | -0.03450 |
| 7 | stacking | 1 | paired | -0.00781 | +0.00081 |
| 7 | threshold | 1 | paired | -0.09647 | -0.06189 |
| 7 | top_k | 1 | paired | -0.06591 | -0.02691 |
| 9 | backward_elimination | 5 | paired | -0.06951 | -0.02973 |
| 9 | best_party | 5 | paired | -0.09467 | -0.06456 |
| 9 | cost_aware | 5 | paired | -0.06486 | -0.03563 |
| 9 | diversity_selection | 5 | paired | -0.06951 | -0.02973 |
| 9 | dynamic_selection | 5 | paired | -0.08585 | -0.03289 |
| 9 | equal_weights | 5 | paired | -0.06951 | -0.02973 |
| 9 | exhaustive_selection | 5 | paired | -0.06951 | -0.02973 |
| 9 | forward_selection | 5 | paired | -0.06951 | -0.02973 |
| 9 | learned_weights | 5 | paired | -0.06530 | -0.03935 |
| 9 | stacking | 5 | paired | -0.01873 | -0.00549 |
| 9 | threshold | 5 | paired | -0.09467 | -0.06456 |
| 9 | top_k | 5 | paired | -0.06951 | -0.02973 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06322 | -0.03609 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06648 | -0.03647 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06706 | -0.02960 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01346 | -0.00323 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06706 | -0.02960 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09487 | -0.06179 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06816 | -0.03272 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08127 | -0.03011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4251 | 5.8677 | – | – | – |
| 2 | – | – | 0.0802 | 3.3999 | – | 1323008 | – |
| 3 | – | – | 0.6781 | – | backward_elimination 6.9361, best_party 3.2091, cost_aware 6.1635, diversity_selection 4.8718, dynamic_selection 8.6300, equal_weights 7.3054, exhaustive_selection 5.2580, forward_selection 6.2449, learned_weights 9.4252, stacking 7.1758, threshold 2.6990, top_k 7.5539 | 12824576 | – |
| 4 | – | – | 0.0790 | 2.5354 | – | 1519616 | – |
| 5 | – | – | 0.4445 | 5.6154 | – | – | – |
| 6 | – | – | 0.0955 | 3.3885 | – | 1568768 | – |
| 7 | – | – | 0.7826 | – | backward_elimination 7.1370, best_party 3.1534, cost_aware 5.2688, diversity_selection 9.3291, dynamic_selection 8.6170, equal_weights 9.3680, exhaustive_selection 9.2578, forward_selection 9.4233, learned_weights 8.0442, stacking 6.6507, threshold 3.0967, top_k 9.7773 | 11247616 | – |
| 8 | – | – | 0.4627 | 4.7432 | – | – | – |
| 9 | – | – | 0.7734 | – | backward_elimination 9.1114, best_party 2.6487, cost_aware 5.2792, diversity_selection 6.4366, dynamic_selection 5.2657, equal_weights 5.3487, exhaustive_selection 6.8451, forward_selection 7.8583, learned_weights 8.9319, stacking 8.0971, threshold 2.8423, top_k 8.9860 | 11132928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
