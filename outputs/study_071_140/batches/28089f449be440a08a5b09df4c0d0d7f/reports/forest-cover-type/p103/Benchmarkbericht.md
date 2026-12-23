# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | linear_svm | 456 | central | identity / 1 | 0.49712 | 0.71422 |
| 2 | forest-cover-type | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.12953 | 0.50028 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30602 | 0.67839 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27838 | 0.65487 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.35662 | 0.68487 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51747 | 0.71222 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 3 | forest-cover-type | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36287 | 0.68426 |
| 4 | forest-cover-type | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.15562 | 0.51197 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30376 | 0.67232 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.28113 | 0.65200 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36203 | 0.68755 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.51515 | 0.71952 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 5 | forest-cover-type | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36222 | 0.68745 |
| 6 | forest-cover-type | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.13809 | 0.49984 |
| 7 | forest-cover-type | linear_svm | 42 | central | identity / 1 | 0.50102 | 0.71216 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.30646 | 0.67341 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.27798 | 0.65122 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.36923 | 0.67942 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.50139 | 0.71181 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 8 | forest-cover-type | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.38405 | 0.67913 |
| 9 | forest-cover-type | linear_svm | 123 | central | identity / 1 | 0.49474 | 0.71491 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.37150 | -0.21188 |
| 3 | backward_elimination | 1 | paired | -0.13425 | -0.02996 |
| 3 | best_party | 1 | paired | -0.13425 | -0.02996 |
| 3 | cost_aware | 1 | paired | -0.13425 | -0.02996 |
| 3 | diversity_selection | 1 | paired | -0.13425 | -0.02996 |
| 3 | dynamic_selection | 1 | paired | -0.19110 | -0.03583 |
| 3 | equal_weights | 1 | paired | -0.21874 | -0.05934 |
| 3 | exhaustive_selection | 1 | paired | -0.13425 | -0.02996 |
| 3 | forward_selection | 1 | paired | -0.13425 | -0.02996 |
| 3 | learned_weights | 1 | paired | -0.14050 | -0.02935 |
| 3 | stacking | 1 | paired | +0.02035 | -0.00200 |
| 3 | threshold | 1 | paired | -0.13425 | -0.02996 |
| 3 | top_k | 1 | paired | -0.13425 | -0.02996 |
| 4 | – | 9 | paired | -0.33912 | -0.20295 |
| 5 | backward_elimination | 9 | paired | -0.13252 | -0.02746 |
| 5 | best_party | 9 | paired | -0.13252 | -0.02746 |
| 5 | cost_aware | 9 | paired | -0.13252 | -0.02746 |
| 5 | diversity_selection | 9 | paired | -0.13252 | -0.02746 |
| 5 | dynamic_selection | 9 | paired | -0.19098 | -0.04259 |
| 5 | equal_weights | 9 | paired | -0.21361 | -0.06292 |
| 5 | exhaustive_selection | 9 | paired | -0.13252 | -0.02746 |
| 5 | forward_selection | 9 | paired | -0.13252 | -0.02746 |
| 5 | learned_weights | 9 | paired | -0.13271 | -0.02737 |
| 5 | stacking | 9 | paired | +0.02041 | +0.00460 |
| 5 | threshold | 9 | paired | -0.13252 | -0.02746 |
| 5 | top_k | 9 | paired | -0.13252 | -0.02746 |
| 6 | – | 1 | paired | -0.35903 | -0.21437 |
| 8 | backward_elimination | 7 | paired | -0.11697 | -0.03303 |
| 8 | best_party | 7 | paired | -0.11697 | -0.03303 |
| 8 | cost_aware | 7 | paired | -0.11697 | -0.03303 |
| 8 | diversity_selection | 7 | paired | -0.11697 | -0.03303 |
| 8 | dynamic_selection | 7 | paired | -0.19456 | -0.03875 |
| 8 | equal_weights | 7 | paired | -0.22305 | -0.06094 |
| 8 | exhaustive_selection | 7 | paired | -0.11697 | -0.03303 |
| 8 | forward_selection | 7 | paired | -0.11697 | -0.03303 |
| 8 | learned_weights | 7 | paired | -0.13179 | -0.03274 |
| 8 | stacking | 7 | paired | +0.00037 | -0.00035 |
| 8 | threshold | 7 | paired | -0.11697 | -0.03303 |
| 8 | top_k | 7 | paired | -0.11697 | -0.03303 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.21847 | -0.06107 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13500 | -0.02982 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.35655 | -0.20973 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.12791 | -0.03015 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01371 | +0.00075 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19221 | -0.03906 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 107.8912 | 0.1952 | – | – | – |
| 2 | – | – | 0.0293 | 0.1595 | – | – | – |
| 3 | – | – | 46.4506 | – | backward_elimination 0.1061, best_party 0.0900, cost_aware 0.0827, diversity_selection 0.0796, dynamic_selection 0.2395, equal_weights 0.2203, exhaustive_selection 0.0778, forward_selection 0.0783, learned_weights 0.2216, stacking 0.2311, threshold 0.0794, top_k 0.0879 | – | – |
| 4 | – | – | 0.0267 | 0.1495 | – | – | – |
| 5 | – | – | 42.2368 | – | backward_elimination 0.0888, best_party 0.0793, cost_aware 0.0785, diversity_selection 0.0865, dynamic_selection 0.2343, equal_weights 0.2184, exhaustive_selection 0.0809, forward_selection 0.0879, learned_weights 0.2355, stacking 0.2497, threshold 0.0855, top_k 0.0856 | – | – |
| 6 | – | – | 0.0357 | 0.1561 | – | – | – |
| 7 | – | – | 108.6644 | 0.1798 | – | – | – |
| 8 | – | – | 46.9399 | – | backward_elimination 0.0937, best_party 0.0793, cost_aware 0.0801, diversity_selection 0.0791, dynamic_selection 0.2383, equal_weights 0.2223, exhaustive_selection 0.0805, forward_selection 0.0813, learned_weights 0.2281, stacking 0.2327, threshold 0.0844, top_k 0.0835 | – | – |
| 9 | – | – | 114.8276 | 0.1782 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
