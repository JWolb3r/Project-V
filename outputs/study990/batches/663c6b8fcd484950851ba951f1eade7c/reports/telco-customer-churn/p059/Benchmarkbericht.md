# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71590 | 0.74805 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71439 | 0.76295 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69569 | 0.72605 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70550 | 0.73527 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70584 | 0.77928 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70528 | 0.73669 |
| 1 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 2 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70537 | 0.72960 |
| 3 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70747 | 0.73811 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71984 | 0.74379 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71984 | 0.74379 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73483 | 0.78070 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71904 | 0.74521 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71669 | 0.76721 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73885 | 0.79986 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.73022 | 0.76011 |
| 5 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 6 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71984 | 0.74379 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72182 | 0.75727 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70537 | 0.72960 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70537 | 0.72960 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72182 | 0.75727 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.74515 | 0.79276 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70959 | 0.73882 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72182 | 0.75727 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72182 | 0.75727 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.70285 | 0.74521 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71747 | 0.78921 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71521 | 0.74663 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71444 | 0.74166 |
| 8 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.01760 | +0.02484 |
| 1 | best_party | 8 | paired | +0.01760 | +0.02484 |
| 1 | cost_aware | 8 | paired | +0.01760 | +0.02484 |
| 1 | diversity_selection | 8 | paired | +0.02602 | +0.03478 |
| 1 | dynamic_selection | 8 | paired | +0.02451 | +0.04968 |
| 1 | equal_weights | 8 | paired | +0.00582 | +0.01278 |
| 1 | exhaustive_selection | 8 | paired | +0.01760 | +0.02484 |
| 1 | forward_selection | 8 | paired | +0.01760 | +0.02484 |
| 1 | learned_weights | 8 | paired | +0.01562 | +0.02200 |
| 1 | stacking | 8 | paired | +0.01596 | +0.06600 |
| 1 | threshold | 8 | paired | +0.01540 | +0.02342 |
| 1 | top_k | 8 | paired | +0.01760 | +0.02484 |
| 2 | – | 5 | paired | +0.01641 | +0.01987 |
| 3 | – | 8 | paired | +0.01760 | +0.02484 |
| 4 | backward_elimination | 9 | paired | +0.04151 | +0.05252 |
| 4 | best_party | 9 | paired | +0.03112 | +0.03620 |
| 4 | cost_aware | 9 | paired | +0.03112 | +0.03620 |
| 4 | diversity_selection | 9 | paired | +0.04151 | +0.05252 |
| 4 | dynamic_selection | 9 | paired | +0.04611 | +0.07310 |
| 4 | equal_weights | 9 | paired | +0.03033 | +0.03762 |
| 4 | exhaustive_selection | 9 | paired | +0.04151 | +0.05252 |
| 4 | forward_selection | 9 | paired | +0.04151 | +0.05252 |
| 4 | learned_weights | 9 | paired | +0.02798 | +0.05962 |
| 4 | stacking | 9 | paired | +0.05014 | +0.09226 |
| 4 | threshold | 9 | paired | +0.04151 | +0.05252 |
| 4 | top_k | 9 | paired | +0.04151 | +0.05252 |
| 6 | – | 9 | paired | +0.03112 | +0.03620 |
| 7 | backward_elimination | 5 | paired | +0.03286 | +0.04755 |
| 7 | best_party | 5 | paired | +0.01641 | +0.01987 |
| 7 | cost_aware | 5 | paired | +0.01641 | +0.01987 |
| 7 | diversity_selection | 5 | paired | +0.03286 | +0.04755 |
| 7 | dynamic_selection | 5 | paired | +0.05619 | +0.08304 |
| 7 | equal_weights | 5 | paired | +0.02063 | +0.02910 |
| 7 | exhaustive_selection | 5 | paired | +0.03286 | +0.04755 |
| 7 | forward_selection | 5 | paired | +0.03286 | +0.04755 |
| 7 | learned_weights | 5 | paired | +0.01388 | +0.03549 |
| 7 | stacking | 5 | paired | +0.02851 | +0.07949 |
| 7 | threshold | 5 | paired | +0.02624 | +0.03691 |
| 7 | top_k | 5 | paired | +0.02548 | +0.03194 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01916 | +0.03903 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03346 | +0.04495 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02819 | +0.03643 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01892 | +0.02650 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03065 | +0.04164 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02171 | +0.02697 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02772 | +0.03762 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03065 | +0.04164 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.04227 | +0.06861 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03154 | +0.07925 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02171 | +0.02697 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02171 | +0.02697 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.03065 | +0.04164 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3245 | – | backward_elimination 0.0277, best_party 0.0159, cost_aware 0.0147, diversity_selection 0.0481, dynamic_selection 0.1037, equal_weights 0.1833, exhaustive_selection 0.0227, forward_selection 0.0272, learned_weights 0.0929, stacking 0.1270, threshold 0.0744, top_k 0.0134 | 6725632 | – |
| 2 | – | – | 0.0242 | 0.0173 | – | 98304 | – |
| 3 | – | – | 0.0228 | 0.0169 | – | 167936 | – |
| 4 | – | – | 0.2438 | – | backward_elimination 0.1008, best_party 0.0144, cost_aware 0.0146, diversity_selection 0.0497, dynamic_selection 0.0788, equal_weights 0.1098, exhaustive_selection 0.0516, forward_selection 0.0647, learned_weights 0.1146, stacking 0.0953, threshold 0.0682, top_k 0.0572 | 4751360 | – |
| 5 | – | – | 0.1889 | 0.0320 | – | – | – |
| 6 | – | – | 0.0155 | 0.0170 | – | 16384 | – |
| 7 | – | – | 0.2072 | – | backward_elimination 0.0858, best_party 0.0185, cost_aware 0.0158, diversity_selection 0.0485, dynamic_selection 0.0815, equal_weights 0.0806, exhaustive_selection 0.0536, forward_selection 0.0619, learned_weights 0.1047, stacking 0.0891, threshold 0.1351, top_k 0.0692 | 5787648 | – |
| 8 | – | – | 0.1147 | 0.0442 | – | – | – |
| 9 | – | – | 0.1052 | 0.0596 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
