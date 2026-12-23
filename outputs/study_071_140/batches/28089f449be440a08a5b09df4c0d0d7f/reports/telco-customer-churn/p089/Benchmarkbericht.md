# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | random_forest | 456 | central | identity / 1 | 0.70984 | 0.79205 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57486 | 0.76650 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62189 | 0.77857 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68348 | 0.78424 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69473 | 0.78708 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65310 | 0.78566 |
| 2 | telco-customer-churn | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 3 | telco-customer-churn | random_forest | 42 | central | identity / 1 | 0.71004 | 0.79418 |
| 4 | telco-customer-churn | random_forest | 123 | central | identity / 1 | 0.71874 | 0.80057 |
| 5 | telco-customer-churn | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70269 | 0.78141 |
| 6 | telco-customer-churn | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69000 | 0.77644 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.68451 | 0.78070 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / best_party (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60851 | 0.77289 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64919 | 0.77928 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70498 | 0.79702 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71432 | 0.79986 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70835 | 0.79773 |
| 7 | telco-customer-churn | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 8 | telco-customer-churn | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72586 | 0.79844 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70269 | 0.78141 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.61338 | 0.77857 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66439 | 0.79560 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70017 | 0.79276 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71604 | 0.79844 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |
| 9 | telco-customer-churn | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69676 | 0.78921 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.02004 | -0.01774 |
| 2 | best_party | 3 | paired | -0.02004 | -0.01774 |
| 2 | cost_aware | 3 | paired | -0.02004 | -0.01774 |
| 2 | diversity_selection | 3 | paired | -0.02004 | -0.01774 |
| 2 | dynamic_selection | 3 | paired | -0.13518 | -0.02768 |
| 2 | equal_weights | 3 | paired | -0.08816 | -0.01561 |
| 2 | exhaustive_selection | 3 | paired | -0.02004 | -0.01774 |
| 2 | forward_selection | 3 | paired | -0.02004 | -0.01774 |
| 2 | learned_weights | 3 | paired | -0.02656 | -0.00994 |
| 2 | stacking | 3 | paired | -0.01532 | -0.00710 |
| 2 | threshold | 3 | paired | -0.05694 | -0.00852 |
| 2 | top_k | 3 | paired | -0.02004 | -0.01774 |
| 5 | – | 4 | paired | -0.01605 | -0.01916 |
| 6 | – | 3 | paired | -0.02004 | -0.01774 |
| 7 | backward_elimination | 1 | paired | -0.02533 | -0.01136 |
| 7 | best_party | 1 | paired | +0.01602 | +0.00639 |
| 7 | cost_aware | 1 | paired | +0.01602 | +0.00639 |
| 7 | diversity_selection | 1 | paired | +0.01602 | +0.00639 |
| 7 | dynamic_selection | 1 | paired | -0.10132 | -0.01916 |
| 7 | equal_weights | 1 | paired | -0.06064 | -0.01278 |
| 7 | exhaustive_selection | 1 | paired | +0.01602 | +0.00639 |
| 7 | forward_selection | 1 | paired | +0.01602 | +0.00639 |
| 7 | learned_weights | 1 | paired | -0.00486 | +0.00497 |
| 7 | stacking | 1 | paired | +0.00448 | +0.00781 |
| 7 | threshold | 1 | paired | -0.00149 | +0.00568 |
| 7 | top_k | 1 | paired | +0.01602 | +0.00639 |
| 8 | – | 1 | paired | +0.01602 | +0.00639 |
| 9 | backward_elimination | 4 | paired | -0.02198 | -0.01136 |
| 9 | best_party | 4 | paired | -0.01605 | -0.01916 |
| 9 | cost_aware | 4 | paired | -0.02198 | -0.01136 |
| 9 | diversity_selection | 4 | paired | -0.02198 | -0.01136 |
| 9 | dynamic_selection | 4 | paired | -0.10536 | -0.02200 |
| 9 | equal_weights | 4 | paired | -0.05435 | -0.00497 |
| 9 | exhaustive_selection | 4 | paired | -0.02198 | -0.01136 |
| 9 | forward_selection | 4 | paired | -0.02198 | -0.01136 |
| 9 | learned_weights | 4 | paired | -0.01857 | -0.00781 |
| 9 | stacking | 4 | paired | -0.00270 | -0.00213 |
| 9 | threshold | 4 | paired | -0.02198 | -0.01136 |
| 9 | top_k | 4 | paired | -0.02198 | -0.01136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.11396 | -0.02295 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00669 | -0.01017 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01666 | -0.00426 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00669 | -0.01017 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06772 | -0.01112 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00867 | -0.00757 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00867 | -0.00757 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00867 | -0.00757 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02245 | -0.01348 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00867 | -0.00757 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.02680 | -0.00473 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00867 | -0.00757 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00451 | -0.00047 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2337 | 0.0231 | – | – | – |
| 2 | – | – | 0.7339 | – | backward_elimination 0.0177, best_party 0.0164, cost_aware 0.0185, diversity_selection 0.0172, dynamic_selection 0.0727, equal_weights 0.0702, exhaustive_selection 0.0172, forward_selection 0.0171, learned_weights 0.0657, stacking 0.0675, threshold 0.0547, top_k 0.0171 | – | – |
| 3 | – | – | 0.2393 | 0.0237 | – | – | – |
| 4 | – | – | 0.2372 | 0.0226 | – | – | – |
| 5 | – | – | 0.0212 | 0.0189 | – | – | – |
| 6 | – | – | 0.0199 | 0.0181 | – | – | – |
| 7 | – | – | 0.7847 | – | backward_elimination 0.0451, best_party 0.0162, cost_aware 0.0164, diversity_selection 0.0165, dynamic_selection 0.0739, equal_weights 0.0700, exhaustive_selection 0.0180, forward_selection 0.0169, learned_weights 0.0682, stacking 0.0701, threshold 0.0287, top_k 0.0169 | – | – |
| 8 | – | – | 0.0207 | 0.0181 | – | – | – |
| 9 | – | – | 0.8245 | – | backward_elimination 0.0334, best_party 0.0175, cost_aware 0.0353, diversity_selection 0.0337, dynamic_selection 0.0713, equal_weights 0.0710, exhaustive_selection 0.0334, forward_selection 0.0326, learned_weights 0.0735, stacking 0.0736, threshold 0.0346, top_k 0.0329 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
