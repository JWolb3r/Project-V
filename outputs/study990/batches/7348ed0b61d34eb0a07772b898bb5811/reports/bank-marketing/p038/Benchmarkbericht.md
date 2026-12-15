# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62216 | 0.85547 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.60952 | 0.83103 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62381 | 0.85226 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.58155 | 0.88289 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65899 | 0.85856 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56978 | 0.88577 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 6 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61547 | 0.85105 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.61547 | 0.85105 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57574 | 0.88278 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.64577 | 0.85392 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56470 | 0.88566 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62216 | 0.85547 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.57857 | 0.87725 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.62166 | 0.86498 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.56680 | 0.88334 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 0.65437 | 0.85525 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.02619 | +0.01758 |
| 4 | – | 5 | paired | -0.05326 | -0.01725 |
| 6 | backward_elimination | 5 | paired | +0.00454 | +0.01526 |
| 6 | best_party | 5 | paired | -0.03897 | +0.00398 |
| 6 | cost_aware | 5 | paired | +0.00454 | +0.01526 |
| 6 | diversity_selection | 5 | paired | +0.00454 | +0.01526 |
| 6 | dynamic_selection | 5 | paired | -0.08123 | +0.03461 |
| 6 | equal_weights | 5 | paired | +0.00454 | +0.01526 |
| 6 | exhaustive_selection | 5 | paired | +0.00454 | +0.01526 |
| 6 | forward_selection | 5 | paired | +0.00454 | +0.01526 |
| 6 | learned_weights | 5 | paired | -0.00379 | +0.01028 |
| 6 | stacking | 5 | paired | -0.09300 | +0.03749 |
| 6 | threshold | 5 | paired | +0.00454 | +0.01526 |
| 6 | top_k | 5 | paired | +0.00454 | +0.01526 |
| 7 | – | 1 | paired | -0.04145 | +0.00675 |
| 8 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 8 | best_party | 1 | paired | -0.04145 | +0.00675 |
| 8 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 8 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | dynamic_selection | 1 | paired | -0.08119 | +0.03848 |
| 8 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 8 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 8 | learned_weights | 1 | paired | -0.01116 | +0.00962 |
| 8 | stacking | 1 | paired | -0.09223 | +0.04136 |
| 8 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 8 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 9 | backward_elimination | 3 | paired | +0.00602 | +0.01736 |
| 9 | best_party | 3 | paired | -0.02619 | +0.01758 |
| 9 | cost_aware | 3 | paired | +0.00602 | +0.01736 |
| 9 | diversity_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | dynamic_selection | 3 | paired | -0.06978 | +0.03937 |
| 9 | equal_weights | 3 | paired | +0.00602 | +0.01736 |
| 9 | exhaustive_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | forward_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | learned_weights | 3 | paired | -0.02669 | +0.02709 |
| 9 | stacking | 3 | paired | -0.08155 | +0.04545 |
| 9 | threshold | 3 | paired | +0.00602 | +0.01736 |
| 9 | top_k | 3 | paired | +0.00602 | +0.01736 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.07740 | +0.03749 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.04030 | +0.00236 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.03554 | +0.00944 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.01388 | +0.01567 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / raw_feature_group / BALANCED | 3/3 | -0.08892 | +0.04143 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1800 | 0.0712 | – | – | – |
| 2 | – | – | 0.0225 | 0.0459 | – | 1204224 | – |
| 3 | – | – | 0.2354 | 0.1033 | – | – | – |
| 4 | – | – | 0.0187 | 0.0473 | – | 516096 | – |
| 5 | – | – | 0.1901 | 0.0983 | – | – | – |
| 6 | – | – | 0.1788 | – | backward_elimination 0.0865, best_party 0.0444, cost_aware 0.0887, diversity_selection 0.0859, dynamic_selection 0.0779, equal_weights 0.0986, exhaustive_selection 0.0840, forward_selection 0.0887, learned_weights 0.0687, stacking 0.0999, threshold 0.0714, top_k 0.0907 | 6590464 | – |
| 7 | – | – | 0.0172 | 0.0483 | – | 839680 | – |
| 8 | – | – | 0.1804 | – | backward_elimination 0.0931, best_party 0.0428, cost_aware 0.0800, diversity_selection 0.0930, dynamic_selection 0.0853, equal_weights 0.0758, exhaustive_selection 0.0837, forward_selection 0.1095, learned_weights 0.0850, stacking 0.0788, threshold 0.0816, top_k 0.0646 | 6971392 | – |
| 9 | – | – | 0.1559 | – | backward_elimination 0.0784, best_party 0.0341, cost_aware 0.0812, diversity_selection 0.0893, dynamic_selection 0.0950, equal_weights 0.0804, exhaustive_selection 0.0811, forward_selection 0.0661, learned_weights 0.0686, stacking 0.0789, threshold 0.0708, top_k 0.0818 | 5799936 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
