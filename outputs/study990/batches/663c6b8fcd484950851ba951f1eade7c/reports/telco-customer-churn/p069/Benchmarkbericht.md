# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72186 | 0.79489 |
| 2 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.71113 | 0.79276 |
| 3 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.70686 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66809 | 0.79347 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68495 | 0.78424 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71806 | 0.80625 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 4 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 5 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72933 | 0.80767 |
| 6 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71813 | 0.80057 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72186 | 0.79489 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72186 | 0.79489 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68181 | 0.79063 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71647 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71170 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71855 | 0.79915 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71457 | 0.79631 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71457 | 0.79631 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67501 | 0.79134 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71016 | 0.79560 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71160 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 8 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70966 | 0.79773 |
| 9 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71457 | 0.79631 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.01072 | +0.00213 |
| 4 | backward_elimination | 6 | paired | +0.01120 | +0.00710 |
| 4 | best_party | 6 | paired | +0.01120 | +0.00710 |
| 4 | cost_aware | 6 | paired | +0.01120 | +0.00710 |
| 4 | diversity_selection | 6 | paired | +0.01120 | +0.00710 |
| 4 | dynamic_selection | 6 | paired | -0.05004 | -0.00710 |
| 4 | equal_weights | 6 | paired | -0.03317 | -0.01632 |
| 4 | exhaustive_selection | 6 | paired | +0.01120 | +0.00710 |
| 4 | forward_selection | 6 | paired | +0.01120 | +0.00710 |
| 4 | learned_weights | 6 | paired | +0.01120 | +0.00710 |
| 4 | stacking | 6 | paired | -0.00006 | +0.00568 |
| 4 | threshold | 6 | paired | +0.01120 | +0.00710 |
| 4 | top_k | 6 | paired | +0.01120 | +0.00710 |
| 5 | – | 6 | paired | +0.01120 | +0.00710 |
| 7 | backward_elimination | 2 | paired | +0.00742 | +0.00639 |
| 7 | best_party | 2 | paired | +0.01072 | +0.00213 |
| 7 | cost_aware | 2 | paired | +0.01072 | +0.00213 |
| 7 | diversity_selection | 2 | paired | +0.00742 | +0.00639 |
| 7 | dynamic_selection | 2 | paired | -0.02932 | -0.00213 |
| 7 | equal_weights | 2 | paired | +0.00742 | +0.00639 |
| 7 | exhaustive_selection | 2 | paired | +0.00742 | +0.00639 |
| 7 | forward_selection | 2 | paired | +0.00742 | +0.00639 |
| 7 | learned_weights | 2 | paired | +0.00534 | +0.00426 |
| 7 | stacking | 2 | paired | +0.00057 | +0.00639 |
| 7 | threshold | 2 | paired | +0.00742 | +0.00639 |
| 7 | top_k | 2 | paired | +0.00742 | +0.00639 |
| 8 | backward_elimination | 3 | paired | +0.00280 | +0.00355 |
| 8 | best_party | 3 | paired | +0.00771 | +0.00213 |
| 8 | cost_aware | 3 | paired | +0.00771 | +0.00213 |
| 8 | diversity_selection | 3 | paired | +0.00280 | +0.00355 |
| 8 | dynamic_selection | 3 | paired | -0.03186 | -0.00284 |
| 8 | equal_weights | 3 | paired | +0.00280 | +0.00355 |
| 8 | exhaustive_selection | 3 | paired | +0.00280 | +0.00355 |
| 8 | forward_selection | 3 | paired | +0.00280 | +0.00355 |
| 8 | learned_weights | 3 | paired | +0.00330 | +0.00142 |
| 8 | stacking | 3 | paired | +0.00474 | +0.00355 |
| 8 | threshold | 3 | paired | +0.00280 | +0.00355 |
| 8 | top_k | 3 | paired | +0.00280 | +0.00355 |
| 9 | – | 3 | paired | +0.00771 | +0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00988 | +0.00379 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00988 | +0.00379 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00175 | +0.00520 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00714 | +0.00568 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03707 | -0.00402 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00661 | +0.00426 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00988 | +0.00379 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00765 | -0.00213 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0899 | 0.0446 | – | 163840 | – |
| 2 | – | – | 0.6947 | 0.0711 | – | – | – |
| 3 | – | – | 0.6312 | 0.0868 | – | – | – |
| 4 | – | – | 1.4099 | – | backward_elimination 0.0515, best_party 0.0432, cost_aware 0.0446, diversity_selection 0.0424, dynamic_selection 0.1112, equal_weights 0.0993, exhaustive_selection 0.0449, forward_selection 0.0477, learned_weights 0.1046, stacking 0.1031, threshold 0.0431, top_k 0.0453 | 6320128 | – |
| 5 | – | – | 0.1181 | 0.0564 | – | 274432 | – |
| 6 | – | – | 0.5534 | 0.0789 | – | – | – |
| 7 | – | – | 1.1818 | – | backward_elimination 0.0906, best_party 0.0441, cost_aware 0.0454, diversity_selection 0.0903, dynamic_selection 0.0950, equal_weights 0.0918, exhaustive_selection 0.0866, forward_selection 0.0843, learned_weights 0.0825, stacking 0.0973, threshold 0.0924, top_k 0.0764 | 5701632 | – |
| 8 | – | – | 1.5426 | – | backward_elimination 0.1020, best_party 0.0516, cost_aware 0.0452, diversity_selection 0.0806, dynamic_selection 0.1204, equal_weights 0.1141, exhaustive_selection 0.1369, forward_selection 0.1469, learned_weights 0.0915, stacking 0.0740, threshold 0.0958, top_k 0.0879 | 6602752 | – |
| 9 | – | – | 0.1277 | 0.0736 | – | 118784 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
