# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78257 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78588 | 0.97062 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78588 | 0.97062 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78257 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77557 | 0.97525 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77736 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78257 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78257 | 0.97250 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77764 | 0.97081 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77736 | 0.97075 |
| 1 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78257 | 0.97250 |
| 2 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 3 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78588 | 0.97062 |
| 4 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 5 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78573 | 0.97200 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77918 | 0.96950 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77918 | 0.96950 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78573 | 0.97200 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78748 | 0.97594 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78032 | 0.97106 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78573 | 0.97200 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78573 | 0.97200 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78071 | 0.97106 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78032 | 0.97106 |
| 6 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78573 | 0.97200 |
| 7 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78072 | 0.97525 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.76731 | 0.96737 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.76692 | 0.96737 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77565 | 0.97162 |
| 8 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78082 | 0.96962 |
| 9 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.77918 | 0.96950 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01520 | +0.00700 |
| 1 | best_party | 5 | paired | +0.01852 | +0.00512 |
| 1 | cost_aware | 5 | paired | +0.01852 | +0.00512 |
| 1 | diversity_selection | 5 | paired | +0.01520 | +0.00700 |
| 1 | dynamic_selection | 5 | paired | +0.00820 | +0.00975 |
| 1 | equal_weights | 5 | paired | +0.00999 | +0.00525 |
| 1 | exhaustive_selection | 5 | paired | +0.01520 | +0.00700 |
| 1 | forward_selection | 5 | paired | +0.01520 | +0.00700 |
| 1 | learned_weights | 5 | paired | +0.01027 | +0.00531 |
| 1 | stacking | 5 | paired | -0.27330 | +0.01106 |
| 1 | threshold | 5 | paired | +0.00999 | +0.00525 |
| 1 | top_k | 5 | paired | +0.01520 | +0.00700 |
| 3 | – | 5 | paired | +0.01852 | +0.00512 |
| 4 | – | 7 | paired | +0.01922 | +0.00575 |
| 6 | backward_elimination | 2 | paired | +0.02321 | +0.00787 |
| 6 | best_party | 2 | paired | +0.01665 | +0.00538 |
| 6 | cost_aware | 2 | paired | +0.01665 | +0.00538 |
| 6 | diversity_selection | 2 | paired | +0.02321 | +0.00787 |
| 6 | dynamic_selection | 2 | paired | +0.02496 | +0.01181 |
| 6 | equal_weights | 2 | paired | +0.01780 | +0.00694 |
| 6 | exhaustive_selection | 2 | paired | +0.02321 | +0.00787 |
| 6 | forward_selection | 2 | paired | +0.02321 | +0.00787 |
| 6 | learned_weights | 2 | paired | +0.01818 | +0.00694 |
| 6 | stacking | 2 | paired | -0.26845 | +0.01244 |
| 6 | threshold | 2 | paired | +0.01780 | +0.00694 |
| 6 | top_k | 2 | paired | +0.02321 | +0.00787 |
| 8 | backward_elimination | 7 | paired | +0.01922 | +0.00575 |
| 8 | best_party | 7 | paired | +0.01922 | +0.00575 |
| 8 | cost_aware | 7 | paired | +0.01922 | +0.00575 |
| 8 | diversity_selection | 7 | paired | +0.01922 | +0.00575 |
| 8 | dynamic_selection | 7 | paired | +0.01913 | +0.01137 |
| 8 | equal_weights | 7 | paired | +0.00571 | +0.00350 |
| 8 | exhaustive_selection | 7 | paired | +0.01922 | +0.00575 |
| 8 | forward_selection | 7 | paired | +0.01922 | +0.00575 |
| 8 | learned_weights | 7 | paired | +0.00533 | +0.00350 |
| 8 | stacking | 7 | paired | -0.26753 | +0.01269 |
| 8 | threshold | 7 | paired | +0.01405 | +0.00775 |
| 8 | top_k | 7 | paired | +0.01922 | +0.00575 |
| 9 | – | 2 | paired | +0.01665 | +0.00538 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.26976 | +0.01206 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01117 | +0.00523 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01395 | +0.00665 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01743 | +0.01098 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01126 | +0.00525 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01813 | +0.00542 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01921 | +0.00687 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.8326 | – | backward_elimination 0.2162, best_party 0.0894, cost_aware 0.1039, diversity_selection 0.2040, dynamic_selection 0.4603, equal_weights 0.2933, exhaustive_selection 0.2009, forward_selection 0.2772, learned_weights 0.5406, stacking 0.2612, threshold 0.4314, top_k 0.2279 | 21897216 | – |
| 2 | – | – | 1.6372 | 0.6197 | – | – | – |
| 3 | – | – | 0.0470 | 0.3608 | – | 4276224 | – |
| 4 | – | – | 0.0536 | 0.1440 | – | 5021696 | – |
| 5 | – | – | 1.8359 | 0.5233 | – | – | – |
| 6 | – | – | 0.9570 | – | backward_elimination 0.1837, best_party 0.1066, cost_aware 0.0797, diversity_selection 0.2147, dynamic_selection 0.3128, equal_weights 0.4849, exhaustive_selection 0.2032, forward_selection 0.2090, learned_weights 0.4355, stacking 0.3505, threshold 0.3892, top_k 0.2562 | 25440256 | – |
| 7 | – | – | 1.8622 | 0.5545 | – | – | – |
| 8 | – | – | 0.9901 | – | backward_elimination 0.0876, best_party 0.0990, cost_aware 0.1277, diversity_selection 0.0966, dynamic_selection 0.2782, equal_weights 0.3874, exhaustive_selection 0.0928, forward_selection 0.1276, learned_weights 0.2397, stacking 0.3042, threshold 0.1977, top_k 0.0923 | 23040000 | – |
| 9 | – | – | 0.0538 | 0.1325 | – | 5083136 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
