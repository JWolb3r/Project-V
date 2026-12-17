# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.45671 | 0.45706 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68241 | 0.72889 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.73187 | 0.77715 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.67591 | 0.69766 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70918 | 0.74450 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72992 | 0.79773 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72048 | 0.75869 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44022 | 0.44216 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.44978 | 0.45138 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69288 | 0.72463 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69816 | 0.75869 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68781 | 0.71185 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68645 | 0.73669 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.66817 | 0.76934 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 6 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70687 | 0.75089 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69388 | 0.72108 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.69388 | 0.72108 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.72814 | 0.78353 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.68352 | 0.70476 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71051 | 0.75656 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71164 | 0.78424 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71725 | 0.75089 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23226 | -0.25266 |
| 3 | backward_elimination | 1 | paired | +0.03151 | +0.04897 |
| 3 | best_party | 1 | paired | -0.00655 | +0.01916 |
| 3 | cost_aware | 1 | paired | +0.03151 | +0.04897 |
| 3 | diversity_selection | 1 | paired | +0.03151 | +0.04897 |
| 3 | dynamic_selection | 1 | paired | +0.04290 | +0.06742 |
| 3 | equal_weights | 1 | paired | -0.01306 | -0.01207 |
| 3 | exhaustive_selection | 1 | paired | +0.03151 | +0.04897 |
| 3 | forward_selection | 1 | paired | +0.03151 | +0.04897 |
| 3 | learned_weights | 1 | paired | +0.02022 | +0.03478 |
| 3 | stacking | 1 | paired | +0.04096 | +0.08801 |
| 3 | threshold | 1 | paired | +0.03151 | +0.04897 |
| 3 | top_k | 1 | paired | +0.03151 | +0.04897 |
| 4 | – | 7 | paired | -0.24966 | -0.27111 |
| 5 | – | 8 | paired | -0.23893 | -0.25621 |
| 6 | backward_elimination | 7 | paired | +0.01699 | +0.03762 |
| 6 | best_party | 7 | paired | +0.00301 | +0.01136 |
| 6 | cost_aware | 7 | paired | +0.01699 | +0.03762 |
| 6 | diversity_selection | 7 | paired | +0.01699 | +0.03762 |
| 6 | dynamic_selection | 7 | paired | +0.00828 | +0.04542 |
| 6 | equal_weights | 7 | paired | -0.00206 | -0.00142 |
| 6 | exhaustive_selection | 7 | paired | +0.01699 | +0.03762 |
| 6 | forward_selection | 7 | paired | +0.01699 | +0.03762 |
| 6 | learned_weights | 7 | paired | -0.00342 | +0.02342 |
| 6 | stacking | 7 | paired | -0.02171 | +0.05607 |
| 6 | threshold | 7 | paired | +0.01699 | +0.03762 |
| 6 | top_k | 7 | paired | +0.01699 | +0.03762 |
| 9 | backward_elimination | 8 | paired | +0.02853 | +0.04329 |
| 9 | best_party | 8 | paired | +0.00516 | +0.01348 |
| 9 | cost_aware | 8 | paired | +0.00516 | +0.01348 |
| 9 | diversity_selection | 8 | paired | +0.02853 | +0.04329 |
| 9 | dynamic_selection | 8 | paired | +0.03943 | +0.07594 |
| 9 | equal_weights | 8 | paired | -0.00520 | -0.00284 |
| 9 | exhaustive_selection | 8 | paired | +0.02853 | +0.04329 |
| 9 | forward_selection | 8 | paired | +0.02853 | +0.04329 |
| 9 | learned_weights | 8 | paired | +0.02179 | +0.04897 |
| 9 | stacking | 8 | paired | +0.02293 | +0.07665 |
| 9 | threshold | 8 | paired | +0.02853 | +0.04329 |
| 9 | top_k | 8 | paired | +0.02853 | +0.04329 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01286 | +0.03572 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00054 | +0.01467 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24028 | -0.26000 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03021 | +0.06293 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01789 | +0.03336 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01406 | +0.07357 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00677 | -0.00544 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02568 | +0.04329 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0928 | 0.0850 | – | – | – |
| 2 | – | – | 0.0153 | 0.0201 | – | 32768 | – |
| 3 | – | – | 0.1191 | – | backward_elimination 0.0645, best_party 0.0244, cost_aware 0.0657, diversity_selection 0.0446, dynamic_selection 0.0874, equal_weights 0.0816, exhaustive_selection 0.0508, forward_selection 0.0480, learned_weights 0.0732, stacking 0.0558, threshold 0.0549, top_k 0.0477 | 5517312 | – |
| 4 | – | – | 0.0507 | 0.0178 | – | 20480 | – |
| 5 | – | – | 0.0146 | 0.0170 | – | 20480 | – |
| 6 | – | – | 0.2025 | – | backward_elimination 0.0582, best_party 0.0258, cost_aware 0.1149, diversity_selection 0.0434, dynamic_selection 0.1344, equal_weights 0.0995, exhaustive_selection 0.0474, forward_selection 0.0263, learned_weights 0.0506, stacking 0.0543, threshold 0.0540, top_k 0.0427 | 6586368 | – |
| 7 | – | – | 0.1201 | 0.0379 | – | – | – |
| 8 | – | – | 0.0912 | 0.0345 | – | – | – |
| 9 | – | – | 0.1021 | – | backward_elimination 0.0762, best_party 0.1029, cost_aware 0.0534, diversity_selection 0.0259, dynamic_selection 0.0866, equal_weights 0.0670, exhaustive_selection 0.0373, forward_selection 0.0552, learned_weights 0.0675, stacking 0.0748, threshold 0.0506, top_k 0.0461 | 5214208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
