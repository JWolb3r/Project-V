# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63996 | 0.77786 |
| 3 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67393 | 0.77644 |
| 3 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 3 | telco-customer-churn | knn | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69202 | 0.78495 |
| 3 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65353 | 0.77289 |
| 3 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68265 | 0.78495 |
| 3 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68472 | 0.77005 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66654 | 0.77431 |
| 5 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65458 | 0.75089 |
| 5 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65458 | 0.75089 |
| 5 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66654 | 0.77431 |
| 5 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61475 | 0.76366 |
| 5 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66654 | 0.77431 |
| 5 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66654 | 0.77431 |
| 5 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65458 | 0.75089 |
| 5 | telco-customer-churn | knn | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68517 | 0.78141 |
| 5 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67361 | 0.77857 |
| 5 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67825 | 0.78353 |
| 5 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66654 | 0.77431 |
| 6 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 7 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67629 | 0.76366 |
| 8 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69610 | 0.77502 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69610 | 0.77502 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69610 | 0.77502 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61969 | 0.75940 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69610 | 0.77502 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67641 | 0.77431 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65315 | 0.76863 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67838 | 0.77644 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01723 | -0.00568 |
| 3 | backward_elimination | 4 | paired | -0.01723 | -0.00568 |
| 3 | best_party | 4 | paired | -0.01723 | -0.00568 |
| 3 | cost_aware | 4 | paired | -0.01723 | -0.00568 |
| 3 | diversity_selection | 4 | paired | -0.01723 | -0.00568 |
| 3 | dynamic_selection | 4 | paired | -0.06200 | +0.00213 |
| 3 | equal_weights | 4 | paired | -0.02802 | +0.00071 |
| 3 | exhaustive_selection | 4 | paired | -0.01723 | -0.00568 |
| 3 | forward_selection | 4 | paired | -0.01723 | -0.00568 |
| 3 | learned_weights | 4 | paired | -0.00994 | +0.00923 |
| 3 | stacking | 4 | paired | -0.04843 | -0.00284 |
| 3 | threshold | 4 | paired | -0.01931 | +0.00923 |
| 3 | top_k | 4 | paired | -0.01723 | -0.00568 |
| 5 | backward_elimination | 1 | paired | -0.02925 | +0.00994 |
| 5 | best_party | 1 | paired | -0.04122 | -0.01348 |
| 5 | cost_aware | 1 | paired | -0.04122 | -0.01348 |
| 5 | diversity_selection | 1 | paired | -0.02925 | +0.00994 |
| 5 | dynamic_selection | 1 | paired | -0.08104 | -0.00071 |
| 5 | equal_weights | 1 | paired | -0.02925 | +0.00994 |
| 5 | exhaustive_selection | 1 | paired | -0.02925 | +0.00994 |
| 5 | forward_selection | 1 | paired | -0.04122 | -0.01348 |
| 5 | learned_weights | 1 | paired | -0.01062 | +0.01703 |
| 5 | stacking | 1 | paired | -0.02218 | +0.01419 |
| 5 | threshold | 1 | paired | -0.01754 | +0.01916 |
| 5 | top_k | 1 | paired | -0.02925 | +0.00994 |
| 7 | – | 1 | paired | -0.01950 | -0.00071 |
| 8 | – | 6 | paired | -0.01234 | -0.00355 |
| 9 | backward_elimination | 6 | paired | -0.03006 | -0.00213 |
| 9 | best_party | 6 | paired | -0.01234 | -0.00355 |
| 9 | cost_aware | 6 | paired | -0.01234 | -0.00355 |
| 9 | diversity_selection | 6 | paired | -0.03006 | -0.00213 |
| 9 | dynamic_selection | 6 | paired | -0.08875 | -0.01916 |
| 9 | equal_weights | 6 | paired | -0.03006 | -0.00213 |
| 9 | exhaustive_selection | 6 | paired | -0.03006 | -0.00213 |
| 9 | forward_selection | 6 | paired | -0.01234 | -0.00355 |
| 9 | learned_weights | 6 | paired | -0.03203 | -0.00426 |
| 9 | stacking | 6 | paired | -0.05529 | -0.00994 |
| 9 | threshold | 6 | paired | -0.03006 | -0.00213 |
| 9 | top_k | 6 | paired | -0.03006 | -0.00213 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01753 | +0.00733 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.04197 | +0.00047 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02551 | +0.00071 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02551 | +0.00071 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02230 | +0.00875 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02551 | +0.00071 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02551 | +0.00071 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01636 | -0.00331 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02359 | -0.00757 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02359 | -0.00757 |
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.07726 | -0.00591 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02911 | +0.00284 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02359 | -0.00757 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1762 | 0.1147 | – | – | – |
| 2 | – | – | 0.0207 | 0.0789 | – | 20480 | – |
| 3 | – | – | 0.1677 | – | backward_elimination 0.2246, best_party 0.0425, cost_aware 0.0433, diversity_selection 0.0440, dynamic_selection 0.2102, equal_weights 0.2101, exhaustive_selection 0.0699, forward_selection 0.0742, learned_weights 0.2539, stacking 0.2798, threshold 0.2224, top_k 0.0939 | 6500352 | – |
| 4 | – | – | 0.1718 | 0.1011 | – | – | – |
| 5 | – | – | 0.1683 | – | backward_elimination 0.1518, best_party 0.0592, cost_aware 0.0638, diversity_selection 0.2226, dynamic_selection 0.2570, equal_weights 0.2224, exhaustive_selection 0.2068, forward_selection 0.0776, learned_weights 0.2148, stacking 0.1563, threshold 0.1194, top_k 0.2777 | 6856704 | – |
| 6 | – | – | 0.2439 | 0.0766 | – | – | – |
| 7 | – | – | 0.0236 | 0.0681 | – | 126976 | – |
| 8 | – | – | 0.0180 | 0.0709 | – | 28672 | – |
| 9 | – | – | 0.1706 | – | backward_elimination 0.2449, best_party 0.0656, cost_aware 0.0770, diversity_selection 0.2182, dynamic_selection 0.2058, equal_weights 0.2652, exhaustive_selection 0.3230, forward_selection 0.0650, learned_weights 0.2125, stacking 0.2191, threshold 0.2046, top_k 0.2061 | 6205440 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
