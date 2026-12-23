# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26799 | 0.63712 |
| 2 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25954 | 0.58982 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29976 | 0.65941 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27946 | 0.64264 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23376 | 0.59038 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27946 | 0.64264 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28378 | 0.64292 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34838 | 0.70942 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28114 | 0.62539 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29976 | 0.65941 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29976 | 0.65941 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28072 | 0.64622 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30450 | 0.66582 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33227 | 0.71551 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29976 | 0.65941 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30464 | 0.66709 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30040 | 0.65948 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30040 | 0.65948 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28333 | 0.65166 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29180 | 0.65229 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33821 | 0.70746 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.29865 | 0.65851 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.30428 | 0.66826 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.07130 | -0.07225 |
| 2 | – | 8 | paired | -0.08068 | -0.11815 |
| 3 | – | 5 | paired | -0.04066 | -0.04831 |
| 6 | backward_elimination | 4 | paired | -0.05983 | -0.06672 |
| 6 | best_party | 4 | paired | -0.05815 | -0.08398 |
| 6 | cost_aware | 4 | paired | -0.05815 | -0.08398 |
| 6 | diversity_selection | 4 | paired | -0.05815 | -0.08398 |
| 6 | dynamic_selection | 4 | paired | -0.10553 | -0.11899 |
| 6 | equal_weights | 4 | paired | -0.05983 | -0.06672 |
| 6 | exhaustive_selection | 4 | paired | -0.05815 | -0.08398 |
| 6 | forward_selection | 4 | paired | -0.05815 | -0.08398 |
| 6 | learned_weights | 4 | paired | -0.05551 | -0.06645 |
| 6 | stacking | 4 | paired | +0.00909 | +0.00005 |
| 6 | threshold | 4 | paired | -0.05815 | -0.08398 |
| 6 | top_k | 4 | paired | -0.05815 | -0.08398 |
| 7 | backward_elimination | 5 | paired | -0.03577 | -0.04063 |
| 7 | best_party | 5 | paired | -0.04066 | -0.04831 |
| 7 | cost_aware | 5 | paired | -0.04066 | -0.04831 |
| 7 | diversity_selection | 5 | paired | -0.03577 | -0.04063 |
| 7 | dynamic_selection | 5 | paired | -0.05970 | -0.06150 |
| 7 | equal_weights | 5 | paired | -0.03577 | -0.04063 |
| 7 | exhaustive_selection | 5 | paired | -0.03577 | -0.04063 |
| 7 | forward_selection | 5 | paired | -0.03577 | -0.04063 |
| 7 | learned_weights | 5 | paired | -0.03591 | -0.04190 |
| 7 | stacking | 5 | paired | -0.00814 | +0.00779 |
| 7 | threshold | 5 | paired | -0.04066 | -0.04831 |
| 7 | top_k | 5 | paired | -0.03577 | -0.04063 |
| 9 | backward_elimination | 8 | paired | -0.03593 | -0.03971 |
| 9 | best_party | 8 | paired | -0.03981 | -0.04849 |
| 9 | cost_aware | 8 | paired | -0.03981 | -0.04849 |
| 9 | diversity_selection | 8 | paired | -0.03593 | -0.03971 |
| 9 | dynamic_selection | 8 | paired | -0.05689 | -0.05631 |
| 9 | equal_weights | 8 | paired | -0.03593 | -0.03971 |
| 9 | exhaustive_selection | 8 | paired | -0.03593 | -0.03971 |
| 9 | forward_selection | 8 | paired | -0.03593 | -0.03971 |
| 9 | learned_weights | 8 | paired | -0.04842 | -0.05567 |
| 9 | stacking | 8 | paired | -0.00201 | -0.00051 |
| 9 | threshold | 8 | paired | -0.04157 | -0.04946 |
| 9 | top_k | 8 | paired | -0.03593 | -0.03971 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04385 | -0.04902 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04621 | -0.06026 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04329 | -0.05477 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04662 | -0.05467 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04679 | -0.06058 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00036 | +0.00244 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04621 | -0.06026 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04329 | -0.05477 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04329 | -0.05477 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.06421 | -0.07957 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04329 | -0.05477 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04385 | -0.04902 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07404 | -0.07893 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0145 | 0.4411 | – | – | – |
| 2 | – | – | 0.0136 | 0.4709 | – | – | – |
| 3 | – | – | 0.0128 | 0.4571 | – | – | – |
| 4 | – | – | 154.7653 | 0.5367 | – | – | – |
| 5 | – | – | 132.6650 | 0.5744 | – | – | – |
| 6 | – | – | 36.9850 | – | backward_elimination 1.1966, best_party 0.3846, cost_aware 0.3969, diversity_selection 0.3681, dynamic_selection 1.1326, equal_weights 1.1406, exhaustive_selection 0.3784, forward_selection 0.3852, learned_weights 1.1682, stacking 1.1466, threshold 0.4007, top_k 0.4178 | – | – |
| 7 | – | – | 33.0004 | – | backward_elimination 1.2073, best_party 0.4132, cost_aware 0.4014, diversity_selection 1.2209, dynamic_selection 1.2659, equal_weights 1.2673, exhaustive_selection 1.2490, forward_selection 1.2498, learned_weights 1.2352, stacking 1.2667, threshold 0.3996, top_k 1.2685 | – | – |
| 8 | – | – | 125.1893 | 0.6009 | – | – | – |
| 9 | – | – | 51.1593 | – | backward_elimination 1.1260, best_party 0.3917, cost_aware 0.3701, diversity_selection 1.2221, dynamic_selection 1.2326, equal_weights 1.1792, exhaustive_selection 1.2073, forward_selection 1.2289, learned_weights 1.2345, stacking 1.2642, threshold 0.8077, top_k 1.2580 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
