# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56677 | 0.83390 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62837 | 0.86376 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.50132 | 0.88422 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58170 | 0.88035 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58006 | 0.88090 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54997 | 0.88522 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58170 | 0.88035 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65792 | 0.86962 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65833 | 0.87360 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64265 | 0.87095 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64265 | 0.87095 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65833 | 0.87360 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56080 | 0.88488 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.62100 | 0.87747 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65833 | 0.87360 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65833 | 0.87360 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64509 | 0.87891 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57041 | 0.88455 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64265 | 0.87095 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.65833 | 0.87360 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57624 | 0.83424 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57617 | 0.83545 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64152 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63004 | 0.86653 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63004 | 0.86653 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64152 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55612 | 0.88256 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61460 | 0.87073 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64152 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64152 | 0.86531 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.61650 | 0.87206 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56465 | 0.88300 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64112 | 0.86642 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.64112 | 0.86642 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.09016 | -0.01039 |
| 4 | backward_elimination | 1 | paired | +0.00099 | +0.02532 |
| 4 | best_party | 1 | paired | -0.02855 | +0.01946 |
| 4 | cost_aware | 1 | paired | +0.00099 | +0.02532 |
| 4 | diversity_selection | 1 | paired | +0.00099 | +0.02532 |
| 4 | dynamic_selection | 1 | paired | -0.15561 | +0.03992 |
| 4 | equal_weights | 1 | paired | -0.07523 | +0.03605 |
| 4 | exhaustive_selection | 1 | paired | +0.00099 | +0.02532 |
| 4 | forward_selection | 1 | paired | +0.00099 | +0.02532 |
| 4 | learned_weights | 1 | paired | -0.07687 | +0.03660 |
| 4 | stacking | 1 | paired | -0.10696 | +0.04092 |
| 4 | threshold | 1 | paired | -0.07523 | +0.03605 |
| 4 | top_k | 1 | paired | +0.00099 | +0.02532 |
| 5 | backward_elimination | 6 | paired | -0.00445 | +0.02532 |
| 5 | best_party | 6 | paired | -0.02013 | +0.02267 |
| 5 | cost_aware | 6 | paired | -0.02013 | +0.02267 |
| 5 | diversity_selection | 6 | paired | -0.00445 | +0.02532 |
| 5 | dynamic_selection | 6 | paired | -0.10198 | +0.03660 |
| 5 | equal_weights | 6 | paired | -0.04178 | +0.02919 |
| 5 | exhaustive_selection | 6 | paired | -0.00445 | +0.02532 |
| 5 | forward_selection | 6 | paired | -0.00445 | +0.02532 |
| 5 | learned_weights | 6 | paired | -0.01769 | +0.03063 |
| 5 | stacking | 6 | paired | -0.09237 | +0.03627 |
| 5 | threshold | 6 | paired | -0.02013 | +0.02267 |
| 5 | top_k | 6 | paired | -0.00445 | +0.02532 |
| 7 | – | 6 | paired | -0.08654 | -0.01404 |
| 8 | – | 3 | paired | -0.07218 | -0.00243 |
| 9 | backward_elimination | 3 | paired | -0.00683 | +0.02742 |
| 9 | best_party | 3 | paired | -0.01831 | +0.02864 |
| 9 | cost_aware | 3 | paired | -0.01831 | +0.02864 |
| 9 | diversity_selection | 3 | paired | -0.00683 | +0.02742 |
| 9 | dynamic_selection | 3 | paired | -0.09223 | +0.04468 |
| 9 | equal_weights | 3 | paired | -0.03375 | +0.03284 |
| 9 | exhaustive_selection | 3 | paired | -0.00683 | +0.02742 |
| 9 | forward_selection | 3 | paired | -0.00683 | +0.02742 |
| 9 | learned_weights | 3 | paired | -0.03185 | +0.03417 |
| 9 | stacking | 3 | paired | -0.08370 | +0.04512 |
| 9 | threshold | 3 | paired | -0.00723 | +0.02853 |
| 9 | top_k | 3 | paired | -0.00723 | +0.02853 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00343 | +0.02602 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09434 | +0.04077 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00343 | +0.02602 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03420 | +0.02908 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11661 | +0.04040 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00343 | +0.02602 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00343 | +0.02602 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05025 | +0.03270 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01248 | +0.02554 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04214 | +0.03380 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08296 | -0.00896 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02233 | +0.02359 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00356 | +0.02639 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2083 | 0.0765 | – | – | – |
| 2 | – | – | 0.0187 | 0.0452 | – | 851968 | – |
| 3 | – | – | 0.2124 | 0.0669 | – | – | – |
| 4 | – | – | 0.2008 | – | backward_elimination 0.0710, best_party 0.0395, cost_aware 0.0656, diversity_selection 0.0714, dynamic_selection 0.1089, equal_weights 0.1441, exhaustive_selection 0.1052, forward_selection 0.0963, learned_weights 0.1307, stacking 0.1520, threshold 0.1107, top_k 0.0762 | 5451776 | – |
| 5 | – | – | 0.2252 | – | backward_elimination 0.0765, best_party 0.0360, cost_aware 0.0462, diversity_selection 0.1009, dynamic_selection 0.1245, equal_weights 0.1265, exhaustive_selection 0.1164, forward_selection 0.0822, learned_weights 0.1751, stacking 0.1513, threshold 0.0465, top_k 0.0840 | 5017600 | – |
| 6 | – | – | 0.2336 | 0.0949 | – | – | – |
| 7 | – | – | 0.0194 | 0.0540 | – | 1388544 | – |
| 8 | – | – | 0.0189 | 0.0490 | – | 872448 | – |
| 9 | – | – | 0.2222 | – | backward_elimination 0.1106, best_party 0.0362, cost_aware 0.0345, diversity_selection 0.0822, dynamic_selection 0.1331, equal_weights 0.1711, exhaustive_selection 0.1077, forward_selection 0.2235, learned_weights 0.1877, stacking 0.1877, threshold 0.1249, top_k 0.0996 | 5677056 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
