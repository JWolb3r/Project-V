# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68600 | 0.72321 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70854 | 0.74947 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70634 | 0.75373 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68667 | 0.72676 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70470 | 0.78353 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71608 | 0.74024 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69673 | 0.72179 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66584 | 0.69553 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69132 | 0.74166 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70258 | 0.72889 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69904 | 0.75656 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70258 | 0.72889 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69673 | 0.72179 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70258 | 0.72889 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69427 | 0.74308 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68326 | 0.77786 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70258 | 0.72889 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70258 | 0.72889 |
| 3 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67002 | 0.68488 |
| 4 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70984 | 0.74450 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69205 | 0.74734 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69205 | 0.74734 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70984 | 0.74450 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70657 | 0.76579 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70984 | 0.74450 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69205 | 0.74734 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69205 | 0.74734 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70850 | 0.76153 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68738 | 0.77431 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67857 | 0.69979 |
| 5 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.69205 | 0.74734 |
| 6 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.64311 | 0.65791 |
| 7 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 8 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67045 | 0.68559 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.02737 | +0.03265 |
| 1 | best_party | 9 | paired | -0.00271 | +0.01561 |
| 1 | cost_aware | 9 | paired | +0.01982 | +0.04187 |
| 1 | diversity_selection | 9 | paired | +0.02737 | +0.03265 |
| 1 | dynamic_selection | 9 | paired | +0.01763 | +0.04613 |
| 1 | equal_weights | 9 | paired | +0.02737 | +0.03265 |
| 1 | exhaustive_selection | 9 | paired | +0.02737 | +0.03265 |
| 1 | forward_selection | 9 | paired | +0.02737 | +0.03265 |
| 1 | learned_weights | 9 | paired | -0.00205 | +0.01916 |
| 1 | stacking | 9 | paired | +0.01599 | +0.07594 |
| 1 | threshold | 9 | paired | +0.02737 | +0.03265 |
| 1 | top_k | 9 | paired | +0.02737 | +0.03265 |
| 2 | backward_elimination | 4 | paired | +0.00777 | +0.01207 |
| 2 | best_party | 4 | paired | -0.02313 | -0.01419 |
| 2 | cost_aware | 4 | paired | +0.00236 | +0.03194 |
| 2 | diversity_selection | 4 | paired | +0.01362 | +0.01916 |
| 2 | dynamic_selection | 4 | paired | +0.01008 | +0.04684 |
| 2 | equal_weights | 4 | paired | +0.01362 | +0.01916 |
| 2 | exhaustive_selection | 4 | paired | +0.00777 | +0.01207 |
| 2 | forward_selection | 4 | paired | +0.01362 | +0.01916 |
| 2 | learned_weights | 4 | paired | +0.00530 | +0.03336 |
| 2 | stacking | 4 | paired | -0.00570 | +0.06813 |
| 2 | threshold | 4 | paired | +0.01362 | +0.01916 |
| 2 | top_k | 4 | paired | +0.01362 | +0.01916 |
| 3 | – | 9 | paired | -0.01869 | -0.02271 |
| 5 | backward_elimination | 7 | paired | +0.01996 | +0.03123 |
| 5 | best_party | 7 | paired | +0.00218 | +0.03407 |
| 5 | cost_aware | 7 | paired | +0.00218 | +0.03407 |
| 5 | diversity_selection | 7 | paired | +0.01996 | +0.03123 |
| 5 | dynamic_selection | 7 | paired | +0.01669 | +0.05252 |
| 5 | equal_weights | 7 | paired | +0.01996 | +0.03123 |
| 5 | exhaustive_selection | 7 | paired | +0.00218 | +0.03407 |
| 5 | forward_selection | 7 | paired | +0.00218 | +0.03407 |
| 5 | learned_weights | 7 | paired | +0.01862 | +0.04826 |
| 5 | stacking | 7 | paired | -0.00250 | +0.06104 |
| 5 | threshold | 7 | paired | -0.01131 | -0.01348 |
| 5 | top_k | 7 | paired | +0.00218 | +0.03407 |
| 6 | – | 7 | paired | -0.04677 | -0.05536 |
| 8 | – | 4 | paired | -0.01851 | -0.02413 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02032 | +0.02768 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01480 | +0.04850 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01244 | +0.02626 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00989 | +0.01278 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01439 | +0.02863 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01439 | +0.02863 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00789 | +0.01183 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02799 | -0.03407 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00812 | +0.03596 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02032 | +0.02768 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00260 | +0.06837 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00729 | +0.03359 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01837 | +0.02531 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1900 | – | backward_elimination 0.0739, best_party 0.0286, cost_aware 0.0652, diversity_selection 0.0515, dynamic_selection 0.0876, equal_weights 0.1106, exhaustive_selection 0.0807, forward_selection 0.0915, learned_weights 0.0880, stacking 0.2105, threshold 0.0764, top_k 0.0822 | 5386240 | – |
| 2 | – | – | 0.2288 | – | backward_elimination 0.0408, best_party 0.0419, cost_aware 0.0406, diversity_selection 0.1107, dynamic_selection 0.0683, equal_weights 0.0994, exhaustive_selection 0.0803, forward_selection 0.0841, learned_weights 0.0889, stacking 0.1058, threshold 0.1070, top_k 0.0988 | 6225920 | – |
| 3 | – | – | 0.0146 | 0.0194 | – | 24576 | – |
| 4 | – | – | 0.2947 | 0.0319 | – | – | – |
| 5 | – | – | 0.1641 | – | backward_elimination 0.1045, best_party 0.0296, cost_aware 0.0195, diversity_selection 0.0975, dynamic_selection 0.0665, equal_weights 0.0981, exhaustive_selection 0.0236, forward_selection 0.0169, learned_weights 0.0906, stacking 0.0855, threshold 0.0536, top_k 0.0311 | 6651904 | – |
| 6 | – | – | 0.0145 | 0.0190 | – | 143360 | – |
| 7 | – | – | 0.1529 | 0.0611 | – | – | – |
| 8 | – | – | 0.0171 | 0.0219 | – | 24576 | – |
| 9 | – | – | 0.1193 | 0.0383 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
