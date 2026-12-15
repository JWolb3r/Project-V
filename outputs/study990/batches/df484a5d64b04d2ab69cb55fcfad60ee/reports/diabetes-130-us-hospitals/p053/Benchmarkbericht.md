# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34630 | 0.38099 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34440 | 0.41231 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34440 | 0.41231 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34630 | 0.38099 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.38959 | 0.45894 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.13301 | 0.14744 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34630 | 0.38099 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34630 | 0.38099 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35311 | 0.41256 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29863 | 0.54125 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34440 | 0.41231 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34630 | 0.38099 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28493 | 0.36603 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.35524 | 0.42682 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.08245 | 0.11838 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16675 | 0.17351 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.24112 | 0.54308 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28493 | 0.36603 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29620 | 0.30814 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29498 | 0.35122 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36167 | 0.42184 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.09865 | 0.12778 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28040 | 0.32224 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.29498 | 0.35122 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31847 | 0.35837 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.21961 | 0.22539 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.23698 | 0.23864 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.13839 | 0.15779 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.10210 | +0.13809 |
| 2 | best_party | 1 | paired | +0.10021 | +0.16941 |
| 2 | cost_aware | 1 | paired | +0.10021 | +0.16941 |
| 2 | diversity_selection | 1 | paired | +0.10210 | +0.13809 |
| 2 | dynamic_selection | 1 | paired | +0.14539 | +0.21604 |
| 2 | equal_weights | 1 | paired | -0.11119 | -0.09547 |
| 2 | exhaustive_selection | 1 | paired | +0.10210 | +0.13809 |
| 2 | forward_selection | 1 | paired | +0.10210 | +0.13809 |
| 2 | learned_weights | 1 | paired | +0.10891 | +0.16965 |
| 2 | stacking | 1 | paired | +0.05444 | +0.29835 |
| 2 | threshold | 1 | paired | +0.10021 | +0.16941 |
| 2 | top_k | 1 | paired | +0.10210 | +0.13809 |
| 3 | backward_elimination | 5 | paired | +0.09204 | +0.10020 |
| 3 | best_party | 5 | paired | +0.08078 | +0.15809 |
| 3 | cost_aware | 5 | paired | +0.09204 | +0.10020 |
| 3 | diversity_selection | 5 | paired | +0.09204 | +0.10020 |
| 3 | dynamic_selection | 5 | paired | +0.15108 | +0.21888 |
| 3 | equal_weights | 5 | paired | -0.12171 | -0.08956 |
| 3 | exhaustive_selection | 5 | paired | +0.09204 | +0.10020 |
| 3 | forward_selection | 5 | paired | +0.09204 | +0.10020 |
| 3 | learned_weights | 5 | paired | -0.03741 | -0.03444 |
| 3 | stacking | 5 | paired | +0.03696 | +0.33514 |
| 3 | threshold | 5 | paired | +0.08078 | +0.15809 |
| 3 | top_k | 5 | paired | +0.09204 | +0.10020 |
| 4 | backward_elimination | 9 | paired | +0.10583 | +0.14027 |
| 4 | best_party | 9 | paired | +0.08233 | +0.13311 |
| 4 | cost_aware | 9 | paired | +0.10583 | +0.14027 |
| 4 | diversity_selection | 9 | paired | +0.10583 | +0.14027 |
| 4 | dynamic_selection | 9 | paired | +0.14902 | +0.20374 |
| 4 | equal_weights | 9 | paired | -0.11400 | -0.09032 |
| 4 | exhaustive_selection | 9 | paired | +0.10583 | +0.14027 |
| 4 | forward_selection | 9 | paired | +0.10583 | +0.14027 |
| 4 | learned_weights | 9 | paired | +0.06775 | +0.10414 |
| 4 | stacking | 9 | paired | +0.02203 | +0.32516 |
| 4 | threshold | 9 | paired | +0.08233 | +0.13311 |
| 4 | top_k | 9 | paired | +0.10583 | +0.14027 |
| 6 | – | 1 | paired | -0.02459 | -0.01752 |
| 7 | – | 9 | paired | +0.02434 | +0.02053 |
| 8 | – | 5 | paired | -0.06577 | -0.05015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09999 | +0.12619 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03781 | +0.31955 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14850 | +0.21289 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09936 | +0.13663 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09999 | +0.12619 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09999 | +0.12619 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02201 | -0.01571 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08777 | +0.15354 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09999 | +0.12619 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11563 | -0.09178 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.08777 | +0.15354 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09999 | +0.12619 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04642 | +0.07979 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.6941 | 1.2934 | – | – | – |
| 2 | – | – | 2.6088 | – | backward_elimination 0.9903, best_party 0.3540, cost_aware 0.6552, diversity_selection 0.8305, dynamic_selection 2.7363, equal_weights 2.7434, exhaustive_selection 0.9141, forward_selection 0.7751, learned_weights 2.8996, stacking 3.5751, threshold 0.6314, top_k 0.9892 | 101117952 | – |
| 3 | – | – | 2.7253 | – | backward_elimination 1.4625, best_party 0.3720, cost_aware 0.8893, diversity_selection 0.7227, dynamic_selection 2.8634, equal_weights 2.7687, exhaustive_selection 0.7872, forward_selection 1.0565, learned_weights 2.2436, stacking 2.0293, threshold 0.4049, top_k 0.7520 | 96980992 | – |
| 4 | – | – | 2.4188 | – | backward_elimination 0.8349, best_party 0.4070, cost_aware 0.6897, diversity_selection 0.9088, dynamic_selection 2.0436, equal_weights 1.7929, exhaustive_selection 0.7325, forward_selection 0.9574, learned_weights 1.8298, stacking 2.3883, threshold 0.5082, top_k 0.9480 | 98447360 | – |
| 5 | – | – | 5.3216 | 1.3396 | – | – | – |
| 6 | – | – | 0.0517 | 0.8441 | – | 31485952 | – |
| 7 | – | – | 0.0793 | 0.4735 | – | 29536256 | – |
| 8 | – | – | 0.0488 | 0.5376 | – | 31154176 | – |
| 9 | – | – | 5.0526 | 1.4140 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
