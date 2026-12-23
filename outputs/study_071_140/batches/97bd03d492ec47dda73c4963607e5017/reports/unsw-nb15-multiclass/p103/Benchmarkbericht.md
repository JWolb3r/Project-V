# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.21437 | 0.61888 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23444 | 0.62199 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34115 | 0.70612 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35066 | 0.72169 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 1 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34126 | 0.70620 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26701 | 0.65371 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.23159 | 0.61920 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35540 | 0.71833 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34058 | 0.70682 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15041 | 0.51740 |
| 7 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.26604 | 0.65661 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24239 | 0.62773 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34157 | 0.70719 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34989 | 0.72239 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 8 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.34158 | 0.70720 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.06982 | 0.33354 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.00104 | -0.00177 |
| 1 | best_party | 7 | paired | +0.00104 | -0.00177 |
| 1 | cost_aware | 7 | paired | +0.00104 | -0.00177 |
| 1 | diversity_selection | 7 | paired | +0.00104 | -0.00177 |
| 1 | dynamic_selection | 7 | paired | -0.12585 | -0.08909 |
| 1 | equal_weights | 7 | paired | -0.10578 | -0.08598 |
| 1 | exhaustive_selection | 7 | paired | +0.00104 | -0.00177 |
| 1 | forward_selection | 7 | paired | +0.00104 | -0.00177 |
| 1 | learned_weights | 7 | paired | +0.00093 | -0.00185 |
| 1 | stacking | 7 | paired | +0.01044 | +0.01372 |
| 1 | threshold | 7 | paired | +0.00104 | -0.00177 |
| 1 | top_k | 7 | paired | +0.00104 | -0.00177 |
| 4 | – | 3 | paired | +0.00117 | -0.00051 |
| 5 | backward_elimination | 2 | paired | +0.00129 | -0.00255 |
| 5 | best_party | 2 | paired | +0.00129 | -0.00255 |
| 5 | cost_aware | 2 | paired | +0.00129 | -0.00255 |
| 5 | diversity_selection | 2 | paired | +0.00129 | -0.00255 |
| 5 | dynamic_selection | 2 | paired | -0.07228 | -0.05566 |
| 5 | equal_weights | 2 | paired | -0.10769 | -0.09017 |
| 5 | exhaustive_selection | 2 | paired | +0.00129 | -0.00255 |
| 5 | forward_selection | 2 | paired | +0.00129 | -0.00255 |
| 5 | learned_weights | 2 | paired | +0.00129 | -0.00255 |
| 5 | stacking | 2 | paired | +0.01612 | +0.00897 |
| 5 | threshold | 2 | paired | +0.00129 | -0.00255 |
| 5 | top_k | 2 | paired | +0.00129 | -0.00255 |
| 6 | – | 2 | paired | -0.18888 | -0.19196 |
| 8 | backward_elimination | 3 | paired | +0.00117 | -0.00051 |
| 8 | best_party | 3 | paired | +0.00117 | -0.00051 |
| 8 | cost_aware | 3 | paired | +0.00117 | -0.00051 |
| 8 | diversity_selection | 3 | paired | +0.00117 | -0.00051 |
| 8 | dynamic_selection | 3 | paired | -0.07437 | -0.05111 |
| 8 | equal_weights | 3 | paired | -0.09802 | -0.07999 |
| 8 | exhaustive_selection | 3 | paired | +0.00117 | -0.00051 |
| 8 | forward_selection | 3 | paired | +0.00117 | -0.00051 |
| 8 | learned_weights | 3 | paired | +0.00116 | -0.00052 |
| 8 | stacking | 3 | paired | +0.00948 | +0.01467 |
| 8 | threshold | 3 | paired | +0.00117 | -0.00051 |
| 8 | top_k | 3 | paired | +0.00117 | -0.00051 |
| 9 | – | 7 | paired | -0.27040 | -0.37443 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.15270 | -0.18897 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00113 | -0.00164 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01201 | +0.01245 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09084 | -0.06529 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10383 | -0.08538 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | -0.00161 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 33.0572 | – | backward_elimination 0.5189, best_party 0.4195, cost_aware 0.4032, diversity_selection 0.4071, dynamic_selection 1.2036, equal_weights 1.1357, exhaustive_selection 0.4206, forward_selection 0.4097, learned_weights 1.1368, stacking 1.1801, threshold 0.4018, top_k 0.4043 | – | – |
| 2 | – | – | 162.0771 | 0.5583 | – | – | – |
| 3 | – | – | 148.3833 | 0.5741 | – | – | – |
| 4 | – | – | 0.0192 | 0.5695 | – | – | – |
| 5 | – | – | 73.6147 | – | backward_elimination 0.4194, best_party 0.4145, cost_aware 0.4096, diversity_selection 0.4051, dynamic_selection 1.1659, equal_weights 1.1219, exhaustive_selection 0.4221, forward_selection 0.4070, learned_weights 1.1150, stacking 1.2686, threshold 0.4503, top_k 0.3958 | – | – |
| 6 | – | – | 0.0099 | 0.4940 | – | – | – |
| 7 | – | – | 116.4154 | 0.5501 | – | – | – |
| 8 | – | – | 141.1728 | – | backward_elimination 0.4407, best_party 0.4260, cost_aware 0.4198, diversity_selection 0.4132, dynamic_selection 1.2539, equal_weights 1.1052, exhaustive_selection 0.4194, forward_selection 0.4062, learned_weights 1.1079, stacking 1.1767, threshold 0.4497, top_k 0.4469 | – | – |
| 9 | – | – | 0.0125 | 0.4618 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
