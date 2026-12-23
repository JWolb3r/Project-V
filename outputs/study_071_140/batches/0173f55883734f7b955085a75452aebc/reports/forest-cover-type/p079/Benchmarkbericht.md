# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55966 | 0.75410 |
| 1 | forest-cover-type | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38794 | 0.71103 |
| 1 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.70356 | 0.77007 |
| 1 | forest-cover-type | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 1 | forest-cover-type | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 2 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59317 | 0.78890 |
| 2 | forest-cover-type | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.44582 | 0.75695 |
| 2 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.76519 | 0.81233 |
| 2 | forest-cover-type | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 2 | forest-cover-type | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 3 | forest-cover-type | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67562 | 0.79873 |
| 4 | forest-cover-type | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 5 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 6 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 7 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 8 | forest-cover-type | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.59182 | 0.73765 |
| 9 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61221 | 0.79130 |
| 9 | forest-cover-type | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46242 | 0.75018 |
| 9 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74644 | 0.80605 |
| 9 | forest-cover-type | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |
| 9 | forest-cover-type | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.65031 | 0.78592 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.06080 | -0.04082 |
| 1 | best_party | 7 | paired | -0.06080 | -0.04082 |
| 1 | cost_aware | 7 | paired | -0.06080 | -0.04082 |
| 1 | diversity_selection | 7 | paired | -0.06080 | -0.04082 |
| 1 | dynamic_selection | 7 | paired | -0.09296 | -0.02436 |
| 1 | equal_weights | 7 | paired | -0.26468 | -0.06743 |
| 1 | exhaustive_selection | 7 | paired | -0.06080 | -0.04082 |
| 1 | forward_selection | 7 | paired | -0.06080 | -0.04082 |
| 1 | learned_weights | 7 | paired | -0.06080 | -0.04082 |
| 1 | stacking | 7 | paired | +0.05094 | -0.00839 |
| 1 | threshold | 7 | paired | -0.06080 | -0.04082 |
| 1 | top_k | 7 | paired | -0.06080 | -0.04082 |
| 2 | backward_elimination | 6 | paired | +0.02513 | +0.01628 |
| 2 | best_party | 6 | paired | +0.02513 | +0.01628 |
| 2 | cost_aware | 6 | paired | +0.02513 | +0.01628 |
| 2 | diversity_selection | 6 | paired | +0.02513 | +0.01628 |
| 2 | dynamic_selection | 6 | paired | -0.05732 | +0.00645 |
| 2 | equal_weights | 6 | paired | -0.20466 | -0.02550 |
| 2 | exhaustive_selection | 6 | paired | +0.02513 | +0.01628 |
| 2 | forward_selection | 6 | paired | +0.02513 | +0.01628 |
| 2 | learned_weights | 6 | paired | +0.02513 | +0.01628 |
| 2 | stacking | 6 | paired | +0.11471 | +0.02988 |
| 2 | threshold | 6 | paired | +0.02513 | +0.01628 |
| 2 | top_k | 6 | paired | +0.02513 | +0.01628 |
| 3 | – | 6 | paired | +0.02513 | +0.01628 |
| 4 | – | 5 | paired | -0.00003 | +0.00077 |
| 8 | – | 7 | paired | -0.06080 | -0.04082 |
| 9 | backward_elimination | 5 | paired | -0.00003 | +0.00077 |
| 9 | best_party | 5 | paired | -0.00003 | +0.00077 |
| 9 | cost_aware | 5 | paired | -0.00003 | +0.00077 |
| 9 | diversity_selection | 5 | paired | -0.00003 | +0.00077 |
| 9 | dynamic_selection | 5 | paired | -0.03813 | +0.00616 |
| 9 | equal_weights | 5 | paired | -0.18791 | -0.03496 |
| 9 | exhaustive_selection | 5 | paired | -0.00003 | +0.00077 |
| 9 | forward_selection | 5 | paired | -0.00003 | +0.00077 |
| 9 | learned_weights | 5 | paired | -0.00003 | +0.00077 |
| 9 | stacking | 5 | paired | +0.09610 | +0.02091 |
| 9 | threshold | 5 | paired | -0.00003 | +0.00077 |
| 9 | top_k | 5 | paired | -0.00003 | +0.00077 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.08725 | +0.01413 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.21909 | -0.04263 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01190 | -0.00792 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06280 | -0.00392 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 58.1641 | – | backward_elimination 1.0904, best_party 1.0643, cost_aware 0.9838, diversity_selection 0.9496, dynamic_selection 2.5701, equal_weights 2.5556, exhaustive_selection 0.9777, forward_selection 0.9898, learned_weights 2.4455, stacking 2.5021, threshold 1.0257, top_k 0.9744 | – | – |
| 2 | – | – | 52.4291 | – | backward_elimination 1.1734, best_party 1.2133, cost_aware 1.1294, diversity_selection 1.1043, dynamic_selection 2.0267, equal_weights 1.9914, exhaustive_selection 1.1811, forward_selection 1.1855, learned_weights 1.9842, stacking 2.0570, threshold 1.1686, top_k 1.1317 | – | – |
| 3 | – | – | 0.1834 | 1.3304 | – | – | – |
| 4 | – | – | 0.1843 | 1.2542 | – | – | – |
| 5 | – | – | 30.4631 | 1.1369 | – | – | – |
| 6 | – | – | 30.5059 | 1.1367 | – | – | – |
| 7 | – | – | 30.6906 | 1.0715 | – | – | – |
| 8 | – | – | 0.1350 | 1.0937 | – | – | – |
| 9 | – | – | 55.6869 | – | backward_elimination 1.1492, best_party 1.1385, cost_aware 0.9767, diversity_selection 0.9788, dynamic_selection 2.1860, equal_weights 2.2799, exhaustive_selection 0.9857, forward_selection 0.9691, learned_weights 2.1753, stacking 2.2383, threshold 0.9950, top_k 0.9840 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
