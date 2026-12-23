# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | knn | 42 | central | identity / 1 | 0.69579 | 0.76437 |
| 2 | telco-customer-churn | knn | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 3 | telco-customer-churn | knn | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 4 | telco-customer-churn | knn | 123 | central | identity / 1 | 0.70195 | 0.77573 |
| 5 | telco-customer-churn | knn | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56016 | 0.75302 |
| 6 | telco-customer-churn | knn | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.61415 | 0.76295 |
| 6 | telco-customer-churn | knn | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66013 | 0.76295 |
| 6 | telco-customer-churn | knn | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64818 | 0.77502 |
| 6 | telco-customer-churn | knn | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 6 | telco-customer-churn | knn | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67437 | 0.75798 |
| 7 | telco-customer-churn | knn | 456 | central | identity / 1 | 0.70844 | 0.77857 |
| 8 | telco-customer-churn | knn | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.59732 | 0.75798 |
| 8 | telco-customer-churn | knn | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65376 | 0.77218 |
| 8 | telco-customer-churn | knn | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 8 | telco-customer-churn | knn | 123 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68343 | 0.77289 |
| 8 | telco-customer-churn | knn | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65571 | 0.77147 |
| 8 | telco-customer-churn | knn | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65376 | 0.77218 |
| 8 | telco-customer-churn | knn | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68587 | 0.76721 |
| 9 | telco-customer-churn | knn | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64340 | 0.77502 |
| 9 | telco-customer-churn | knn | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67229 | 0.77715 |
| 9 | telco-customer-churn | knn | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |
| 9 | telco-customer-churn | knn | 456 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.69716 | 0.78070 |
| 9 | telco-customer-churn | knn | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67229 | 0.77715 |
| 9 | telco-customer-churn | knn | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.67229 | 0.77715 |
| 9 | telco-customer-churn | knn | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.68472 | 0.76011 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.02372 | -0.01845 |
| 3 | – | 4 | paired | -0.01609 | -0.00852 |
| 5 | – | 1 | paired | -0.02143 | -0.00639 |
| 6 | backward_elimination | 1 | paired | -0.02143 | -0.00639 |
| 6 | best_party | 1 | paired | -0.02143 | -0.00639 |
| 6 | cost_aware | 1 | paired | -0.02143 | -0.00639 |
| 6 | diversity_selection | 1 | paired | -0.02143 | -0.00639 |
| 6 | dynamic_selection | 1 | paired | -0.13563 | -0.01136 |
| 6 | equal_weights | 1 | paired | -0.08164 | -0.00142 |
| 6 | exhaustive_selection | 1 | paired | -0.02143 | -0.00639 |
| 6 | forward_selection | 1 | paired | -0.02143 | -0.00639 |
| 6 | learned_weights | 1 | paired | -0.03566 | -0.00142 |
| 6 | stacking | 1 | paired | -0.04761 | +0.01065 |
| 6 | threshold | 1 | paired | -0.02143 | -0.00639 |
| 6 | top_k | 1 | paired | -0.02143 | -0.00639 |
| 8 | backward_elimination | 4 | paired | -0.01609 | -0.00852 |
| 8 | best_party | 4 | paired | -0.01609 | -0.00852 |
| 8 | cost_aware | 4 | paired | -0.01609 | -0.00852 |
| 8 | diversity_selection | 4 | paired | -0.01609 | -0.00852 |
| 8 | dynamic_selection | 4 | paired | -0.10463 | -0.01774 |
| 8 | equal_weights | 4 | paired | -0.04819 | -0.00355 |
| 8 | exhaustive_selection | 4 | paired | -0.01609 | -0.00852 |
| 8 | forward_selection | 4 | paired | -0.01609 | -0.00852 |
| 8 | learned_weights | 4 | paired | -0.01852 | -0.00284 |
| 8 | stacking | 4 | paired | -0.04624 | -0.00426 |
| 8 | threshold | 4 | paired | -0.04819 | -0.00355 |
| 8 | top_k | 4 | paired | -0.01609 | -0.00852 |
| 9 | backward_elimination | 7 | paired | -0.02372 | -0.01845 |
| 9 | best_party | 7 | paired | -0.02372 | -0.01845 |
| 9 | cost_aware | 7 | paired | -0.02372 | -0.01845 |
| 9 | diversity_selection | 7 | paired | -0.02372 | -0.01845 |
| 9 | dynamic_selection | 7 | paired | -0.06504 | -0.00355 |
| 9 | equal_weights | 7 | paired | -0.03615 | -0.00142 |
| 9 | exhaustive_selection | 7 | paired | -0.02372 | -0.01845 |
| 9 | forward_selection | 7 | paired | -0.02372 | -0.01845 |
| 9 | learned_weights | 7 | paired | -0.01128 | +0.00213 |
| 9 | stacking | 7 | paired | -0.03615 | -0.00142 |
| 9 | threshold | 7 | paired | -0.03615 | -0.00142 |
| 9 | top_k | 7 | paired | -0.02372 | -0.01845 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| knn | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.10177 | -0.01088 |
| knn | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.05533 | -0.00213 |
| knn | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04333 | +0.00166 |
| knn | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.03526 | -0.00379 |
| knn | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02182 | -0.00071 |
| knn | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |
| knn | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.02041 | -0.01112 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1763 | 0.1448 | – | – | – |
| 2 | – | – | 0.0257 | 0.0945 | – | 204800 | – |
| 3 | – | – | 0.0242 | 0.0728 | – | 167936 | – |
| 4 | – | – | 0.2030 | 0.1219 | – | – | – |
| 5 | – | – | 0.0246 | 0.0459 | – | 180224 | – |
| 6 | – | – | 0.1118 | – | backward_elimination 0.1155, best_party 0.0430, cost_aware 0.0408, diversity_selection 0.0402, dynamic_selection 0.1220, equal_weights 0.0787, exhaustive_selection 0.0412, forward_selection 0.0550, learned_weights 0.0748, stacking 0.0796, threshold 0.0710, top_k 0.0456 | 6713344 | – |
| 7 | – | – | 0.1309 | 0.0987 | – | – | – |
| 8 | – | – | 0.1277 | – | backward_elimination 0.0434, best_party 0.0616, cost_aware 0.0395, diversity_selection 0.0392, dynamic_selection 0.0750, equal_weights 0.0772, exhaustive_selection 0.0396, forward_selection 0.0393, learned_weights 0.0883, stacking 0.0947, threshold 0.0746, top_k 0.0391 | 6238208 | – |
| 9 | – | – | 0.1366 | – | backward_elimination 0.0413, best_party 0.0413, cost_aware 0.0416, diversity_selection 0.0421, dynamic_selection 0.0745, equal_weights 0.0743, exhaustive_selection 0.0538, forward_selection 0.0517, learned_weights 0.0895, stacking 0.0935, threshold 0.0835, top_k 0.0540 | 5263360 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
