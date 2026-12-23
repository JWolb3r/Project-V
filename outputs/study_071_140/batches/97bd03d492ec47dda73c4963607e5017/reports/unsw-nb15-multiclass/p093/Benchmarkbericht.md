# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07869 | 0.34098 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.07866 | 0.34115 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32259 | 0.68555 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26666 | 0.67942 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34088 | 0.70816 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35389 | 0.71995 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34093 | 0.70819 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31877 | 0.68021 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.26947 | 0.67721 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34136 | 0.70772 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35156 | 0.72225 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 4 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 6 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32202 | 0.68256 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.27178 | 0.67640 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70740 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34801 | 0.72285 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34130 | 0.70741 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.34143 | 0.70776 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.26173 | -0.36674 |
| 2 | – | 5 | paired | -0.26063 | -0.36822 |
| 3 | backward_elimination | 5 | paired | +0.00164 | -0.00118 |
| 3 | best_party | 5 | paired | +0.00164 | -0.00118 |
| 3 | cost_aware | 5 | paired | +0.00164 | -0.00118 |
| 3 | diversity_selection | 5 | paired | +0.00164 | -0.00118 |
| 3 | dynamic_selection | 5 | paired | -0.01670 | -0.02382 |
| 3 | equal_weights | 5 | paired | -0.07263 | -0.02994 |
| 3 | exhaustive_selection | 5 | paired | +0.00164 | -0.00118 |
| 3 | forward_selection | 5 | paired | +0.00164 | -0.00118 |
| 3 | learned_weights | 5 | paired | +0.00159 | -0.00120 |
| 3 | stacking | 5 | paired | +0.01460 | +0.01058 |
| 3 | threshold | 5 | paired | +0.00164 | -0.00118 |
| 3 | top_k | 5 | paired | +0.00164 | -0.00118 |
| 4 | backward_elimination | 8 | paired | +0.00121 | -0.00021 |
| 4 | best_party | 8 | paired | +0.00121 | -0.00021 |
| 4 | cost_aware | 8 | paired | +0.00121 | -0.00021 |
| 4 | diversity_selection | 8 | paired | +0.00121 | -0.00021 |
| 4 | dynamic_selection | 8 | paired | -0.02144 | -0.02776 |
| 4 | equal_weights | 8 | paired | -0.07075 | -0.03076 |
| 4 | exhaustive_selection | 8 | paired | +0.00121 | -0.00021 |
| 4 | forward_selection | 8 | paired | +0.00121 | -0.00021 |
| 4 | learned_weights | 8 | paired | +0.00114 | -0.00025 |
| 4 | stacking | 8 | paired | +0.01135 | +0.01428 |
| 4 | threshold | 8 | paired | +0.00121 | -0.00021 |
| 4 | top_k | 8 | paired | +0.00121 | -0.00021 |
| 7 | backward_elimination | 6 | paired | +0.00089 | -0.00031 |
| 7 | best_party | 6 | paired | +0.00089 | -0.00031 |
| 7 | cost_aware | 6 | paired | +0.00089 | -0.00031 |
| 7 | diversity_selection | 6 | paired | +0.00089 | -0.00031 |
| 7 | dynamic_selection | 6 | paired | -0.01839 | -0.02516 |
| 7 | equal_weights | 6 | paired | -0.06863 | -0.03132 |
| 7 | exhaustive_selection | 6 | paired | +0.00089 | -0.00031 |
| 7 | forward_selection | 6 | paired | +0.00089 | -0.00031 |
| 7 | learned_weights | 6 | paired | +0.00089 | -0.00031 |
| 7 | stacking | 6 | paired | +0.00760 | +0.01514 |
| 7 | threshold | 6 | paired | +0.00089 | -0.00031 |
| 7 | top_k | 6 | paired | +0.00089 | -0.00031 |
| 9 | – | 8 | paired | +0.00121 | -0.00021 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.17372 | -0.24505 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01884 | -0.02558 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01118 | +0.01333 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00121 | -0.00059 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07067 | -0.03067 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00124 | -0.00056 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0134 | 0.5170 | – | – | – |
| 2 | – | – | 0.0133 | 0.4807 | – | – | – |
| 3 | – | – | 163.9645 | – | backward_elimination 0.4537, best_party 0.4279, cost_aware 0.4317, diversity_selection 0.4257, dynamic_selection 0.8486, equal_weights 0.8192, exhaustive_selection 0.4357, forward_selection 0.4529, learned_weights 0.8577, stacking 0.8403, threshold 0.4497, top_k 0.4362 | – | – |
| 4 | – | – | 130.8827 | – | backward_elimination 0.4580, best_party 0.4446, cost_aware 0.4443, diversity_selection 0.4470, dynamic_selection 0.9202, equal_weights 0.8958, exhaustive_selection 0.4654, forward_selection 0.4511, learned_weights 0.8983, stacking 0.9038, threshold 0.4514, top_k 0.4775 | – | – |
| 5 | – | – | 162.1445 | 0.5556 | – | – | – |
| 6 | – | – | 161.6742 | 0.5580 | – | – | – |
| 7 | – | – | 174.5216 | – | backward_elimination 0.4678, best_party 0.4372, cost_aware 0.4477, diversity_selection 0.4821, dynamic_selection 0.8903, equal_weights 0.8409, exhaustive_selection 0.4197, forward_selection 0.4220, learned_weights 0.8175, stacking 0.8850, threshold 0.4389, top_k 0.4490 | – | – |
| 8 | – | – | 137.3794 | 0.6386 | – | – | – |
| 9 | – | – | 0.0131 | 0.5793 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
