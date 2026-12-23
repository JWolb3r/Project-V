# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27607 | 0.34048 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.66292 | 0.66340 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24207 | 0.31938 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65599 | 0.65633 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71853 | 0.72121 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65616 | 0.65650 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27779 | 0.34157 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64294 | 0.64318 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24207 | 0.31938 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64266 | 0.64293 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.71547 | 0.71859 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64268 | 0.64295 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27779 | 0.34157 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.65040 | 0.65065 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24207 | 0.31938 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64869 | 0.64894 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72046 | 0.72357 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.64877 | 0.64903 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27513 | 0.33988 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 8 | paired | -0.34564 | -0.28132 |
| 3 | backward_elimination | 8 | paired | +0.03444 | +0.03470 |
| 3 | best_party | 8 | paired | +0.03444 | +0.03470 |
| 3 | cost_aware | 8 | paired | +0.03444 | +0.03470 |
| 3 | diversity_selection | 8 | paired | +0.03444 | +0.03470 |
| 3 | dynamic_selection | 8 | paired | +0.04121 | +0.04160 |
| 3 | equal_weights | 8 | paired | -0.37965 | -0.30242 |
| 3 | exhaustive_selection | 8 | paired | +0.03444 | +0.03470 |
| 3 | forward_selection | 8 | paired | +0.03444 | +0.03470 |
| 3 | learned_weights | 8 | paired | +0.03427 | +0.03453 |
| 3 | stacking | 8 | paired | +0.09682 | +0.09941 |
| 3 | threshold | 8 | paired | +0.03444 | +0.03470 |
| 3 | top_k | 8 | paired | +0.03444 | +0.03470 |
| 4 | backward_elimination | 9 | paired | -0.34394 | -0.28024 |
| 4 | best_party | 9 | paired | +0.02095 | +0.02114 |
| 4 | cost_aware | 9 | paired | +0.02095 | +0.02114 |
| 4 | diversity_selection | 9 | paired | +0.02095 | +0.02114 |
| 4 | dynamic_selection | 9 | paired | +0.02120 | +0.02136 |
| 4 | equal_weights | 9 | paired | -0.37967 | -0.30244 |
| 4 | exhaustive_selection | 9 | paired | +0.02095 | +0.02114 |
| 4 | forward_selection | 9 | paired | +0.02095 | +0.02114 |
| 4 | learned_weights | 9 | paired | +0.02093 | +0.02111 |
| 4 | stacking | 9 | paired | +0.09374 | +0.09678 |
| 4 | threshold | 9 | paired | +0.02095 | +0.02114 |
| 4 | top_k | 9 | paired | +0.02095 | +0.02114 |
| 5 | – | 9 | paired | -0.34394 | -0.28024 |
| 6 | backward_elimination | 1 | paired | +0.02671 | +0.02689 |
| 6 | best_party | 1 | paired | +0.02671 | +0.02689 |
| 6 | cost_aware | 1 | paired | +0.02671 | +0.02689 |
| 6 | diversity_selection | 1 | paired | +0.02671 | +0.02689 |
| 6 | dynamic_selection | 1 | paired | +0.02834 | +0.02851 |
| 6 | equal_weights | 1 | paired | -0.37999 | -0.30276 |
| 6 | exhaustive_selection | 1 | paired | +0.02671 | +0.02689 |
| 6 | forward_selection | 1 | paired | +0.02671 | +0.02689 |
| 6 | learned_weights | 1 | paired | +0.02663 | +0.02680 |
| 6 | stacking | 1 | paired | +0.09840 | +0.10143 |
| 6 | threshold | 1 | paired | +0.02671 | +0.02689 |
| 6 | top_k | 1 | paired | +0.02671 | +0.02689 |
| 7 | – | 1 | paired | -0.34693 | -0.28226 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09426 | -0.07288 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37977 | -0.30254 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.34550 | -0.28127 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09632 | +0.09920 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03025 | +0.03049 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02728 | +0.02748 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02737 | +0.02758 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0120 | 3.0066 | – | – | – |
| 2 | – | – | 0.0395 | 1.5637 | – | 3424256 | – |
| 3 | – | – | 1.2147 | – | backward_elimination 1.5398, best_party 1.3073, cost_aware 1.8822, diversity_selection 1.5357, dynamic_selection 7.0717, equal_weights 7.2784, exhaustive_selection 1.4716, forward_selection 1.3315, learned_weights 6.1734, stacking 6.7227, threshold 1.6791, top_k 1.5916 | 23973888 | – |
| 4 | – | – | 1.3502 | – | backward_elimination 0.9761, best_party 1.4045, cost_aware 1.4091, diversity_selection 1.5759, dynamic_selection 6.2964, equal_weights 7.9384, exhaustive_selection 1.5940, forward_selection 1.4377, learned_weights 5.8988, stacking 6.8509, threshold 1.8304, top_k 1.3153 | 26521600 | – |
| 5 | – | – | 0.0363 | 1.4723 | – | 3416064 | – |
| 6 | – | – | 1.2621 | – | backward_elimination 1.7527, best_party 1.4543, cost_aware 1.8226, diversity_selection 1.6750, dynamic_selection 6.6898, equal_weights 6.2077, exhaustive_selection 1.4223, forward_selection 1.7377, learned_weights 6.0364, stacking 6.0097, threshold 1.5963, top_k 1.3633 | 23715840 | – |
| 7 | – | – | 0.0393 | 1.5461 | – | 3268608 | – |
| 8 | – | – | 0.8905 | 3.4550 | – | – | – |
| 9 | – | – | 0.8091 | 2.9999 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
