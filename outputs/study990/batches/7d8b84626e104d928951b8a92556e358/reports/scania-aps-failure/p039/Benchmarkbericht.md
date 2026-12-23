# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76759 | 0.96669 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76759 | 0.96669 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78959 | 0.97275 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76697 | 0.96644 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 2 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78316 | 0.97000 |
| 3 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77428 | 0.96744 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77402 | 0.97081 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76973 | 0.96788 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77250 | 0.96681 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76973 | 0.96788 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77187 | 0.96656 |
| 7 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.76759 | 0.96669 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77428 | 0.96744 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77428 | 0.96744 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.78205 | 0.97188 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77377 | 0.96731 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |
| 9 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.77148 | 0.96756 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.00934 | +0.00244 |
| 2 | backward_elimination | 5 | paired | +0.01580 | +0.00450 |
| 2 | best_party | 5 | paired | +0.00022 | +0.00119 |
| 2 | cost_aware | 5 | paired | +0.00022 | +0.00119 |
| 2 | diversity_selection | 5 | paired | +0.01580 | +0.00450 |
| 2 | dynamic_selection | 5 | paired | +0.02223 | +0.00725 |
| 2 | equal_weights | 5 | paired | +0.01580 | +0.00450 |
| 2 | exhaustive_selection | 5 | paired | +0.01580 | +0.00450 |
| 2 | forward_selection | 5 | paired | +0.01580 | +0.00450 |
| 2 | learned_weights | 5 | paired | -0.00039 | +0.00094 |
| 2 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 2 | threshold | 5 | paired | +0.01580 | +0.00450 |
| 2 | top_k | 5 | paired | +0.01580 | +0.00450 |
| 4 | – | 8 | paired | +0.01268 | +0.00356 |
| 6 | backward_elimination | 3 | paired | +0.00934 | +0.00244 |
| 6 | best_party | 3 | paired | +0.00934 | +0.00244 |
| 6 | cost_aware | 3 | paired | +0.00934 | +0.00244 |
| 6 | diversity_selection | 3 | paired | +0.00934 | +0.00244 |
| 6 | dynamic_selection | 3 | paired | +0.01150 | +0.00669 |
| 6 | equal_weights | 3 | paired | +0.00721 | +0.00375 |
| 6 | exhaustive_selection | 3 | paired | +0.00934 | +0.00244 |
| 6 | forward_selection | 3 | paired | +0.00934 | +0.00244 |
| 6 | learned_weights | 3 | paired | +0.00997 | +0.00269 |
| 6 | stacking | 3 | paired | -0.26845 | +0.01244 |
| 6 | threshold | 3 | paired | +0.00721 | +0.00375 |
| 6 | top_k | 3 | paired | +0.00934 | +0.00244 |
| 7 | – | 5 | paired | +0.00022 | +0.00119 |
| 9 | backward_elimination | 8 | paired | +0.00988 | +0.00369 |
| 9 | best_party | 8 | paired | +0.01268 | +0.00356 |
| 9 | cost_aware | 8 | paired | +0.01268 | +0.00356 |
| 9 | diversity_selection | 8 | paired | +0.00988 | +0.00369 |
| 9 | dynamic_selection | 8 | paired | +0.02046 | +0.00800 |
| 9 | equal_weights | 8 | paired | +0.00988 | +0.00369 |
| 9 | exhaustive_selection | 8 | paired | +0.00988 | +0.00369 |
| 9 | forward_selection | 8 | paired | +0.00988 | +0.00369 |
| 9 | learned_weights | 8 | paired | +0.01218 | +0.00344 |
| 9 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 9 | threshold | 8 | paired | +0.00988 | +0.00369 |
| 9 | top_k | 8 | paired | +0.00988 | +0.00369 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01806 | +0.00731 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00725 | +0.00235 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01167 | +0.00354 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01167 | +0.00354 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01167 | +0.00354 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01167 | +0.00354 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00742 | +0.00240 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01096 | +0.00398 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01167 | +0.00354 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00742 | +0.00240 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00742 | +0.00240 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01096 | +0.00398 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0514 | 0.1885 | – | 3588096 | – |
| 2 | – | – | 0.6868 | – | backward_elimination 0.3768, best_party 0.1252, cost_aware 0.1774, diversity_selection 0.2790, dynamic_selection 0.3436, equal_weights 0.3209, exhaustive_selection 0.3420, forward_selection 0.3077, learned_weights 0.3126, stacking 0.2879, threshold 0.3366, top_k 0.3922 | 24215552 | – |
| 3 | – | – | 1.3501 | 0.3829 | – | – | – |
| 4 | – | – | 0.0848 | 0.1815 | – | 5738496 | – |
| 5 | – | – | 1.7815 | 0.3198 | – | – | – |
| 6 | – | – | 0.7851 | – | backward_elimination 0.1929, best_party 0.2069, cost_aware 0.1697, diversity_selection 0.1644, dynamic_selection 0.3549, equal_weights 0.3199, exhaustive_selection 0.1632, forward_selection 0.1605, learned_weights 0.3428, stacking 0.3484, threshold 0.4275, top_k 0.1414 | 24006656 | – |
| 7 | – | – | 0.0658 | 0.1996 | – | 4734976 | – |
| 8 | – | – | 1.8809 | 0.3671 | – | – | – |
| 9 | – | – | 0.8066 | – | backward_elimination 0.3624, best_party 0.1435, cost_aware 0.1328, diversity_selection 0.2821, dynamic_selection 0.2721, equal_weights 0.3339, exhaustive_selection 0.3803, forward_selection 0.3890, learned_weights 0.5535, stacking 0.4596, threshold 0.3586, top_k 0.3350 | 23703552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
