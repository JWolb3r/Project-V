# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70431 | 0.75373 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70431 | 0.75373 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72185 | 0.77502 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70745 | 0.74947 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71651 | 0.78708 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 1 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69954 | 0.72037 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70088 | 0.72463 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70088 | 0.72463 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72166 | 0.76224 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.64531 | 0.66430 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72440 | 0.78992 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70088 | 0.72463 |
| 2 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69589 | 0.71824 |
| 3 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 4 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 5 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60830 | 0.61604 |
| 6 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.67576 | 0.69269 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69258 | 0.74166 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69455 | 0.71966 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69057 | 0.73669 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69306 | 0.75798 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68999 | 0.73740 |
| 9 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.70088 | 0.72463 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | +0.01082 | +0.01278 |
| 1 | best_party | 7 | paired | +0.01560 | +0.04613 |
| 1 | cost_aware | 7 | paired | +0.01560 | +0.04613 |
| 1 | diversity_selection | 7 | paired | +0.01082 | +0.01278 |
| 1 | dynamic_selection | 7 | paired | +0.03314 | +0.06742 |
| 1 | equal_weights | 7 | paired | +0.01082 | +0.01278 |
| 1 | exhaustive_selection | 7 | paired | +0.01082 | +0.01278 |
| 1 | forward_selection | 7 | paired | +0.01082 | +0.01278 |
| 1 | learned_weights | 7 | paired | +0.01873 | +0.04187 |
| 1 | stacking | 7 | paired | +0.02780 | +0.07949 |
| 1 | threshold | 7 | paired | +0.01082 | +0.01278 |
| 1 | top_k | 7 | paired | +0.01082 | +0.01278 |
| 2 | backward_elimination | 3 | paired | +0.00692 | +0.00852 |
| 2 | best_party | 3 | paired | +0.01192 | +0.01490 |
| 2 | cost_aware | 3 | paired | +0.01192 | +0.01490 |
| 2 | diversity_selection | 3 | paired | +0.00692 | +0.00852 |
| 2 | dynamic_selection | 3 | paired | +0.03270 | +0.05252 |
| 2 | equal_weights | 3 | paired | +0.00692 | +0.00852 |
| 2 | exhaustive_selection | 3 | paired | +0.00692 | +0.00852 |
| 2 | forward_selection | 3 | paired | +0.00692 | +0.00852 |
| 2 | learned_weights | 3 | paired | -0.04365 | -0.04542 |
| 2 | stacking | 3 | paired | +0.03544 | +0.08020 |
| 2 | threshold | 3 | paired | +0.01192 | +0.01490 |
| 2 | top_k | 3 | paired | +0.00692 | +0.00852 |
| 5 | – | 4 | paired | -0.08157 | -0.09723 |
| 6 | – | 7 | paired | -0.01296 | -0.01490 |
| 8 | backward_elimination | 4 | paired | +0.00012 | +0.02413 |
| 8 | best_party | 4 | paired | +0.00012 | +0.02413 |
| 8 | cost_aware | 4 | paired | +0.00012 | +0.02413 |
| 8 | diversity_selection | 4 | paired | +0.00012 | +0.02413 |
| 8 | dynamic_selection | 4 | paired | +0.00270 | +0.02839 |
| 8 | equal_weights | 4 | paired | +0.00467 | +0.00639 |
| 8 | exhaustive_selection | 4 | paired | +0.00012 | +0.02413 |
| 8 | forward_selection | 4 | paired | +0.00012 | +0.02413 |
| 8 | learned_weights | 4 | paired | +0.00069 | +0.02342 |
| 8 | stacking | 4 | paired | +0.00319 | +0.04471 |
| 8 | threshold | 4 | paired | +0.00012 | +0.02413 |
| 8 | top_k | 4 | paired | +0.00012 | +0.02413 |
| 9 | – | 3 | paired | +0.01192 | +0.01490 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00595 | +0.01514 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00808 | +0.00662 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00762 | +0.01727 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02285 | +0.04944 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00595 | +0.01514 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02754 | -0.03241 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00921 | +0.02839 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00595 | +0.01514 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00595 | +0.01514 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00595 | +0.01514 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02214 | +0.06813 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00921 | +0.02839 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1578 | – | backward_elimination 0.1167, best_party 0.0200, cost_aware 0.0414, diversity_selection 0.0664, dynamic_selection 0.0597, equal_weights 0.0762, exhaustive_selection 0.0745, forward_selection 0.0570, learned_weights 0.0570, stacking 0.0801, threshold 0.0698, top_k 0.0544 | 6037504 | – |
| 2 | – | – | 0.1515 | – | backward_elimination 0.0565, best_party 0.0242, cost_aware 0.0213, diversity_selection 0.0582, dynamic_selection 0.0552, equal_weights 0.1630, exhaustive_selection 0.0622, forward_selection 0.0666, learned_weights 0.0574, stacking 0.0639, threshold 0.0487, top_k 0.0429 | 5505024 | – |
| 3 | – | – | 0.2156 | 0.0450 | – | – | – |
| 4 | – | – | 0.2674 | 0.0252 | – | – | – |
| 5 | – | – | 0.0228 | 0.0560 | – | 61440 | – |
| 6 | – | – | 0.0214 | 0.0344 | – | 151552 | – |
| 7 | – | – | 0.1189 | 0.0806 | – | – | – |
| 8 | – | – | 0.1210 | – | backward_elimination 0.0233, best_party 0.0211, cost_aware 0.0247, diversity_selection 0.0319, dynamic_selection 0.0394, equal_weights 0.1241, exhaustive_selection 0.0302, forward_selection 0.0307, learned_weights 0.0733, stacking 0.0459, threshold 0.0238, top_k 0.0724 | 6742016 | – |
| 9 | – | – | 0.0195 | 0.0402 | – | 90112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
