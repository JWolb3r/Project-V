# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69061 | 0.69157 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24742 | 0.32263 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64042 | 0.64043 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69065 | 0.69161 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64045 | 0.64045 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69371 | 0.69475 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24503 | 0.32117 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64163 | 0.64164 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.69512 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64169 | 0.64170 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69387 | 0.69494 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.24502 | 0.32117 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64208 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.69428 | 0.69537 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 6 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.64207 | 0.64209 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.32573 | 0.37325 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | +0.01871 | +0.01864 |
| 3 | backward_elimination | 9 | paired | +0.01871 | +0.01864 |
| 3 | best_party | 9 | paired | +0.01871 | +0.01864 |
| 3 | cost_aware | 9 | paired | +0.01871 | +0.01864 |
| 3 | diversity_selection | 9 | paired | +0.01871 | +0.01864 |
| 3 | dynamic_selection | 9 | paired | +0.06888 | +0.06976 |
| 3 | equal_weights | 9 | paired | -0.37431 | -0.29919 |
| 3 | exhaustive_selection | 9 | paired | +0.01871 | +0.01864 |
| 3 | forward_selection | 9 | paired | +0.01871 | +0.01864 |
| 3 | learned_weights | 9 | paired | +0.01869 | +0.01861 |
| 3 | stacking | 9 | paired | +0.06892 | +0.06980 |
| 3 | threshold | 9 | paired | +0.01871 | +0.01864 |
| 3 | top_k | 9 | paired | +0.01871 | +0.01864 |
| 4 | – | 8 | paired | +0.01997 | +0.01990 |
| 5 | backward_elimination | 8 | paired | +0.01997 | +0.01990 |
| 5 | best_party | 8 | paired | +0.01997 | +0.01990 |
| 5 | cost_aware | 8 | paired | +0.01997 | +0.01990 |
| 5 | diversity_selection | 8 | paired | +0.01997 | +0.01990 |
| 5 | dynamic_selection | 8 | paired | +0.07199 | +0.07295 |
| 5 | equal_weights | 8 | paired | -0.37669 | -0.30063 |
| 5 | exhaustive_selection | 8 | paired | +0.01997 | +0.01990 |
| 5 | forward_selection | 8 | paired | +0.01997 | +0.01990 |
| 5 | learned_weights | 8 | paired | +0.01991 | +0.01984 |
| 5 | stacking | 8 | paired | +0.07235 | +0.07332 |
| 5 | threshold | 8 | paired | +0.01997 | +0.01990 |
| 5 | top_k | 8 | paired | +0.01997 | +0.01990 |
| 6 | backward_elimination | 1 | paired | +0.02001 | +0.01994 |
| 6 | best_party | 1 | paired | +0.02001 | +0.01994 |
| 6 | cost_aware | 1 | paired | +0.02001 | +0.01994 |
| 6 | diversity_selection | 1 | paired | +0.02001 | +0.01994 |
| 6 | dynamic_selection | 1 | paired | +0.07181 | +0.07280 |
| 6 | equal_weights | 1 | paired | -0.37704 | -0.30097 |
| 6 | exhaustive_selection | 1 | paired | +0.02001 | +0.01994 |
| 6 | forward_selection | 1 | paired | +0.02001 | +0.01994 |
| 6 | learned_weights | 1 | paired | +0.02001 | +0.01994 |
| 6 | stacking | 1 | paired | +0.07222 | +0.07323 |
| 6 | threshold | 1 | paired | +0.02001 | +0.01994 |
| 6 | top_k | 1 | paired | +0.02001 | +0.01994 |
| 7 | – | 1 | paired | -0.29633 | -0.24889 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07116 | +0.07211 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08588 | -0.07012 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.37601 | -0.30026 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01957 | +0.01949 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07089 | +0.07184 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01953 | +0.01946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.5243 | 2.6428 | – | – | – |
| 2 | – | – | 0.0554 | 1.8978 | – | 4190208 | – |
| 3 | – | – | 0.8225 | – | backward_elimination 2.0316, best_party 2.2349, cost_aware 2.3275, diversity_selection 1.6741, dynamic_selection 4.1867, equal_weights 3.3844, exhaustive_selection 1.8338, forward_selection 2.0213, learned_weights 3.9114, stacking 5.0496, threshold 2.0248, top_k 2.1103 | 26193920 | – |
| 4 | – | – | 0.0805 | 2.9200 | – | 5140480 | – |
| 5 | – | – | 0.9948 | – | backward_elimination 1.9527, best_party 2.1203, cost_aware 1.9148, diversity_selection 2.2188, dynamic_selection 4.1558, equal_weights 3.4077, exhaustive_selection 1.7896, forward_selection 1.8182, learned_weights 3.4390, stacking 3.6879, threshold 2.2561, top_k 1.9036 | 25047040 | – |
| 6 | – | – | 0.6987 | – | backward_elimination 2.3912, best_party 2.2365, cost_aware 2.1093, diversity_selection 2.0789, dynamic_selection 4.1078, equal_weights 4.4446, exhaustive_selection 1.7485, forward_selection 2.1442, learned_weights 4.2771, stacking 4.4854, threshold 2.3433, top_k 2.2218 | 24662016 | – |
| 7 | – | – | 0.0499 | 1.9878 | – | 3088384 | – |
| 8 | – | – | 0.8656 | 2.9142 | – | – | – |
| 9 | – | – | 1.3449 | 3.1045 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
