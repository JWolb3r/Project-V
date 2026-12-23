# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67793 | 0.70050 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71000 | 0.74024 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71403 | 0.74947 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67198 | 0.69411 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70528 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71529 | 0.78141 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.67198 | 0.69411 |
| 3 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71015 | 0.74379 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.63619 | 0.65507 |
| 5 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.60846 | 0.61604 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70881 | 0.73456 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70190 | 0.72605 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70190 | 0.72605 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70881 | 0.73456 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72344 | 0.75798 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68251 | 0.70476 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70881 | 0.73456 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70881 | 0.73456 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.69269 | 0.71611 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72493 | 0.79205 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68251 | 0.70476 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70881 | 0.73456 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72454 | 0.75302 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70949 | 0.73243 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72202 | 0.74876 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.75107 | 0.79773 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72397 | 0.75089 |
| 9 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.73153 | 0.75940 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01104 | -0.00923 |
| 3 | backward_elimination | 6 | paired | +0.02028 | +0.03052 |
| 3 | best_party | 6 | paired | +0.02028 | +0.03052 |
| 3 | cost_aware | 6 | paired | +0.02028 | +0.03052 |
| 3 | diversity_selection | 6 | paired | +0.02012 | +0.02697 |
| 3 | dynamic_selection | 6 | paired | +0.02415 | +0.03620 |
| 3 | equal_weights | 6 | paired | -0.01790 | -0.01916 |
| 3 | exhaustive_selection | 6 | paired | +0.02028 | +0.03052 |
| 3 | forward_selection | 6 | paired | +0.02028 | +0.03052 |
| 3 | learned_weights | 6 | paired | +0.01540 | +0.02342 |
| 3 | stacking | 6 | paired | +0.02541 | +0.06813 |
| 3 | threshold | 6 | paired | -0.01790 | -0.01916 |
| 3 | top_k | 6 | paired | +0.02028 | +0.03052 |
| 4 | – | 6 | paired | -0.05368 | -0.05820 |
| 5 | – | 8 | paired | -0.08025 | -0.09155 |
| 7 | backward_elimination | 1 | paired | +0.01985 | +0.02484 |
| 7 | best_party | 1 | paired | +0.01294 | +0.01632 |
| 7 | cost_aware | 1 | paired | +0.01294 | +0.01632 |
| 7 | diversity_selection | 1 | paired | +0.01985 | +0.02484 |
| 7 | dynamic_selection | 1 | paired | +0.03447 | +0.04826 |
| 7 | equal_weights | 1 | paired | -0.00646 | -0.00497 |
| 7 | exhaustive_selection | 1 | paired | +0.01985 | +0.02484 |
| 7 | forward_selection | 1 | paired | +0.01985 | +0.02484 |
| 7 | learned_weights | 1 | paired | +0.00372 | +0.00639 |
| 7 | stacking | 1 | paired | +0.03597 | +0.08233 |
| 7 | threshold | 1 | paired | -0.00646 | -0.00497 |
| 7 | top_k | 1 | paired | +0.01985 | +0.02484 |
| 9 | backward_elimination | 8 | paired | +0.04282 | +0.05181 |
| 9 | best_party | 8 | paired | +0.04282 | +0.05181 |
| 9 | cost_aware | 8 | paired | +0.04282 | +0.05181 |
| 9 | diversity_selection | 8 | paired | +0.04282 | +0.05181 |
| 9 | dynamic_selection | 8 | paired | +0.03583 | +0.04542 |
| 9 | equal_weights | 8 | paired | +0.02077 | +0.02484 |
| 9 | exhaustive_selection | 8 | paired | +0.04282 | +0.05181 |
| 9 | forward_selection | 8 | paired | +0.04282 | +0.05181 |
| 9 | learned_weights | 8 | paired | +0.03330 | +0.04116 |
| 9 | stacking | 8 | paired | +0.06236 | +0.09013 |
| 9 | threshold | 8 | paired | +0.03525 | +0.04329 |
| 9 | top_k | 8 | paired | +0.04282 | +0.05181 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02765 | +0.03572 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03148 | +0.04329 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.04125 | +0.08020 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02534 | +0.03288 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02765 | +0.03572 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02534 | +0.03288 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02765 | +0.03572 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01748 | +0.02366 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04832 | -0.05299 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00363 | +0.00639 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00120 | +0.00024 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02760 | +0.03454 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02765 | +0.03572 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2290 | 0.0680 | – | – | – |
| 2 | – | – | 0.0819 | 0.0214 | – | 36864 | – |
| 3 | – | – | 0.1823 | – | backward_elimination 0.0300, best_party 0.0525, cost_aware 0.0290, diversity_selection 0.0547, dynamic_selection 0.1111, equal_weights 0.1311, exhaustive_selection 0.0369, forward_selection 0.0261, learned_weights 0.1562, stacking 0.0915, threshold 0.1854, top_k 0.0195 | 6471680 | – |
| 4 | – | – | 0.0224 | 0.0229 | – | 270336 | – |
| 5 | – | – | 0.0211 | 0.0231 | – | 49152 | – |
| 6 | – | – | 0.1539 | 0.0422 | – | – | – |
| 7 | – | – | 0.2101 | – | backward_elimination 0.0622, best_party 0.0323, cost_aware 0.0270, diversity_selection 0.0610, dynamic_selection 0.0817, equal_weights 0.1286, exhaustive_selection 0.0580, forward_selection 0.0612, learned_weights 0.0867, stacking 0.1539, threshold 0.0706, top_k 0.0706 | 6197248 | – |
| 8 | – | – | 0.1065 | 0.0612 | – | – | – |
| 9 | – | – | 0.1157 | – | backward_elimination 0.0334, best_party 0.0329, cost_aware 0.0480, diversity_selection 0.0184, dynamic_selection 0.0741, equal_weights 0.1365, exhaustive_selection 0.0354, forward_selection 0.0316, learned_weights 0.1692, stacking 0.1008, threshold 0.0525, top_k 0.0428 | 6373376 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
