# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | naive_bayes | 123 | central | identity / 1 | 0.21336 | 0.52573 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18973 | 0.50462 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18400 | 0.50184 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18400 | 0.50184 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19520 | 0.48650 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18886 | 0.50423 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19520 | 0.48650 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18973 | 0.50462 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18973 | 0.50462 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18399 | 0.50182 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24560 | 0.63623 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18973 | 0.50462 |
| 2 | unsw-nb15-multiclass | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18973 | 0.50462 |
| 3 | unsw-nb15-multiclass | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17768 | 0.37196 |
| 4 | unsw-nb15-multiclass | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.16950 | 0.37240 |
| 5 | unsw-nb15-multiclass | naive_bayes | 456 | central | identity / 1 | 0.21190 | 0.52523 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20041 | 0.49119 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18807 | 0.51323 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17684 | 0.41810 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20129 | 0.49436 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24358 | 0.63390 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 6 | unsw-nb15-multiclass | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19912 | 0.50599 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19897 | 0.50961 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20434 | 0.51868 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.18195 | 0.44975 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19469 | 0.50555 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25006 | 0.63510 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 7 | unsw-nb15-multiclass | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.19468 | 0.50553 |
| 8 | unsw-nb15-multiclass | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15878 | 0.32857 |
| 9 | unsw-nb15-multiclass | naive_bayes | 42 | central | identity / 1 | 0.21129 | 0.52891 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 5 | paired | -0.02217 | -0.02061 |
| 2 | best_party | 5 | paired | -0.02789 | -0.02339 |
| 2 | cost_aware | 5 | paired | -0.02789 | -0.02339 |
| 2 | diversity_selection | 5 | paired | -0.01670 | -0.03873 |
| 2 | dynamic_selection | 5 | paired | -0.02304 | -0.02100 |
| 2 | equal_weights | 5 | paired | -0.01670 | -0.03873 |
| 2 | exhaustive_selection | 5 | paired | -0.02217 | -0.02061 |
| 2 | forward_selection | 5 | paired | -0.02217 | -0.02061 |
| 2 | learned_weights | 5 | paired | -0.02791 | -0.02341 |
| 2 | stacking | 5 | paired | +0.03370 | +0.11100 |
| 2 | threshold | 5 | paired | -0.02217 | -0.02061 |
| 2 | top_k | 5 | paired | -0.02217 | -0.02061 |
| 3 | – | 9 | paired | -0.03361 | -0.15696 |
| 4 | – | 5 | paired | -0.04240 | -0.15283 |
| 6 | backward_elimination | 1 | paired | -0.01424 | -0.01974 |
| 6 | best_party | 1 | paired | -0.01295 | -0.03454 |
| 6 | cost_aware | 1 | paired | -0.01424 | -0.01974 |
| 6 | diversity_selection | 1 | paired | -0.01424 | -0.01974 |
| 6 | dynamic_selection | 1 | paired | -0.02529 | -0.01250 |
| 6 | equal_weights | 1 | paired | -0.03652 | -0.10763 |
| 6 | exhaustive_selection | 1 | paired | -0.01424 | -0.01974 |
| 6 | forward_selection | 1 | paired | -0.01424 | -0.01974 |
| 6 | learned_weights | 1 | paired | -0.01207 | -0.03137 |
| 6 | stacking | 1 | paired | +0.03022 | +0.10817 |
| 6 | threshold | 1 | paired | -0.01424 | -0.01974 |
| 6 | top_k | 1 | paired | -0.01424 | -0.01974 |
| 7 | backward_elimination | 9 | paired | -0.01660 | -0.02338 |
| 7 | best_party | 9 | paired | -0.01660 | -0.02338 |
| 7 | cost_aware | 9 | paired | -0.01660 | -0.02338 |
| 7 | diversity_selection | 9 | paired | -0.01231 | -0.01931 |
| 7 | dynamic_selection | 9 | paired | -0.00695 | -0.01024 |
| 7 | equal_weights | 9 | paired | -0.02934 | -0.07917 |
| 7 | exhaustive_selection | 9 | paired | -0.01660 | -0.02338 |
| 7 | forward_selection | 9 | paired | -0.01660 | -0.02338 |
| 7 | learned_weights | 9 | paired | -0.01659 | -0.02336 |
| 7 | stacking | 9 | paired | +0.03877 | +0.10619 |
| 7 | threshold | 9 | paired | -0.01660 | -0.02338 |
| 7 | top_k | 9 | paired | -0.01660 | -0.02338 |
| 8 | – | 1 | paired | -0.05457 | -0.19716 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04353 | -0.16899 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01767 | -0.02124 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01767 | -0.02124 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01915 | -0.02710 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01842 | -0.01458 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01767 | -0.02124 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01442 | -0.02593 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01958 | -0.02217 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.03423 | +0.10845 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01885 | -0.02605 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01767 | -0.02124 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01767 | -0.02124 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02752 | -0.07518 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2966 | 8.9551 | – | – | – |
| 2 | – | – | 1.9294 | – | backward_elimination 7.9140, best_party 4.1472, cost_aware 3.6145, diversity_selection 11.3702, dynamic_selection 10.2384, equal_weights 11.4622, exhaustive_selection 7.8759, forward_selection 7.6288, learned_weights 11.8167, stacking 10.6982, threshold 6.5660, top_k 7.9233 | 24997888 | – |
| 3 | – | – | 0.0924 | 4.0887 | – | 2244608 | – |
| 4 | – | – | 0.1194 | 4.6557 | – | 5062656 | – |
| 5 | – | – | 1.7590 | 8.7571 | – | – | – |
| 6 | – | – | 1.9001 | – | backward_elimination 8.2810, best_party 3.2606, cost_aware 7.1942, diversity_selection 7.6473, dynamic_selection 11.1542, equal_weights 10.3129, exhaustive_selection 6.9119, forward_selection 7.6358, learned_weights 11.1498, stacking 10.2994, threshold 7.3529, top_k 9.3571 | 25403392 | – |
| 7 | – | – | 1.8506 | – | backward_elimination 4.0322, best_party 4.1614, cost_aware 4.5797, diversity_selection 7.2375, dynamic_selection 10.5035, equal_weights 11.1716, exhaustive_selection 4.1478, forward_selection 3.8251, learned_weights 10.5915, stacking 10.7407, threshold 4.0976, top_k 3.9943 | 25645056 | – |
| 8 | – | – | 0.0759 | 4.9860 | – | 5505024 | – |
| 9 | – | – | 1.1978 | 8.8107 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
