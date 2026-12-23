# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68825 | 0.70759 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70918 | 0.74450 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69828 | 0.72321 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71258 | 0.74308 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70918 | 0.74450 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71933 | 0.78566 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71919 | 0.75302 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70918 | 0.74450 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70918 | 0.74450 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71402 | 0.76082 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71275 | 0.79134 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72507 | 0.76295 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72507 | 0.76295 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72307 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68825 | 0.70759 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72510 | 0.75302 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72307 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72857 | 0.78921 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71850 | 0.74734 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72307 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72307 | 0.75656 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70200 | 0.76082 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70016 | 0.77999 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72089 | 0.76295 |
| 4 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72089 | 0.76295 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69828 | 0.72321 |
| 7 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69197 | 0.71895 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69197 | 0.71895 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70312 | 0.74592 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68856 | 0.77147 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70339 | 0.74379 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69347 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69533 | 0.78211 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 8 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71681 | 0.76011 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.00047 | +0.00000 |
| 3 | backward_elimination | 2 | paired | +0.02022 | +0.03478 |
| 3 | best_party | 2 | paired | +0.00931 | +0.01348 |
| 3 | cost_aware | 2 | paired | +0.02361 | +0.03336 |
| 3 | diversity_selection | 2 | paired | +0.02022 | +0.03478 |
| 3 | dynamic_selection | 2 | paired | +0.03036 | +0.07594 |
| 3 | equal_weights | 2 | paired | +0.03023 | +0.04329 |
| 3 | exhaustive_selection | 2 | paired | +0.02022 | +0.03478 |
| 3 | forward_selection | 2 | paired | +0.02022 | +0.03478 |
| 3 | learned_weights | 2 | paired | +0.02506 | +0.05110 |
| 3 | stacking | 2 | paired | +0.02379 | +0.08162 |
| 3 | threshold | 2 | paired | +0.03611 | +0.05323 |
| 3 | top_k | 2 | paired | +0.03611 | +0.05323 |
| 4 | backward_elimination | 9 | paired | +0.03436 | +0.04897 |
| 4 | best_party | 9 | paired | -0.00047 | +0.00000 |
| 4 | cost_aware | 9 | paired | +0.03639 | +0.04542 |
| 4 | diversity_selection | 9 | paired | +0.03436 | +0.04897 |
| 4 | dynamic_selection | 9 | paired | +0.03985 | +0.08162 |
| 4 | equal_weights | 9 | paired | +0.02978 | +0.03974 |
| 4 | exhaustive_selection | 9 | paired | +0.03436 | +0.04897 |
| 4 | forward_selection | 9 | paired | +0.03436 | +0.04897 |
| 4 | learned_weights | 9 | paired | +0.01329 | +0.05323 |
| 4 | stacking | 9 | paired | +0.01145 | +0.07239 |
| 4 | threshold | 9 | paired | +0.03217 | +0.05536 |
| 4 | top_k | 9 | paired | +0.03217 | +0.05536 |
| 6 | – | 2 | paired | +0.00931 | +0.01348 |
| 7 | – | 5 | paired | +0.00209 | +0.00568 |
| 8 | backward_elimination | 5 | paired | +0.02693 | +0.04684 |
| 8 | best_party | 5 | paired | +0.00209 | +0.00568 |
| 8 | cost_aware | 5 | paired | +0.01324 | +0.03265 |
| 8 | diversity_selection | 5 | paired | +0.02693 | +0.04684 |
| 8 | dynamic_selection | 5 | paired | -0.00132 | +0.05820 |
| 8 | equal_weights | 5 | paired | +0.01351 | +0.03052 |
| 8 | exhaustive_selection | 5 | paired | +0.02693 | +0.04684 |
| 8 | forward_selection | 5 | paired | +0.02693 | +0.04684 |
| 8 | learned_weights | 5 | paired | +0.00359 | +0.04684 |
| 8 | stacking | 5 | paired | +0.00545 | +0.06884 |
| 8 | threshold | 5 | paired | +0.02693 | +0.04684 |
| 8 | top_k | 5 | paired | +0.02693 | +0.04684 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03174 | +0.05181 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02717 | +0.04353 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02451 | +0.03785 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01356 | +0.07428 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00365 | +0.00639 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00365 | +0.00639 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02717 | +0.04353 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02441 | +0.03714 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02717 | +0.04353 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01398 | +0.05039 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02717 | +0.04353 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.02296 | +0.07192 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.03174 | +0.05181 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0171 | 0.0132 | – | 20480 | – |
| 2 | – | – | 0.2134 | 0.1375 | – | – | – |
| 3 | – | – | 0.3296 | – | backward_elimination 0.0493, best_party 0.0096, cost_aware 0.0293, diversity_selection 0.0348, dynamic_selection 0.0620, equal_weights 0.0525, exhaustive_selection 0.0394, forward_selection 0.0332, learned_weights 0.0515, stacking 0.1254, threshold 0.0596, top_k 0.0606 | 4685824 | – |
| 4 | – | – | 0.2708 | – | backward_elimination 0.0598, best_party 0.0195, cost_aware 0.0183, diversity_selection 0.0530, dynamic_selection 0.0712, equal_weights 0.0652, exhaustive_selection 0.0306, forward_selection 0.0441, learned_weights 0.0501, stacking 0.0617, threshold 0.0371, top_k 0.0487 | 4923392 | – |
| 5 | – | – | 0.2222 | 0.0400 | – | – | – |
| 6 | – | – | 0.0178 | 0.0190 | – | 110592 | – |
| 7 | – | – | 0.0204 | 0.0216 | – | 36864 | – |
| 8 | – | – | 0.2587 | – | backward_elimination 0.0581, best_party 0.0130, cost_aware 0.0264, diversity_selection 0.0379, dynamic_selection 0.0527, equal_weights 0.0631, exhaustive_selection 0.0303, forward_selection 0.0450, learned_weights 0.0495, stacking 0.0566, threshold 0.0376, top_k 0.0593 | 6635520 | – |
| 9 | – | – | 0.1704 | 0.0423 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
