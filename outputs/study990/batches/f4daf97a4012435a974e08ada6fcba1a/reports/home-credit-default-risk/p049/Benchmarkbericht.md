# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.50033 | 0.68784 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.32528 | 0.36039 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48274 | 0.65101 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 2 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49337 | 0.68081 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36349 | 0.41868 |
| 5 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.40370 | 0.48629 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.15045 | 0.15046 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38129 | 0.44731 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 6 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38455 | 0.45273 |
| 7 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.27371 | 0.29041 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.12971 | 0.13030 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.20260 | 0.20500 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 8 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.21984 | 0.22433 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | +0.35844 | +0.54550 |
| 2 | best_party | 3 | paired | +0.35844 | +0.54550 |
| 2 | cost_aware | 3 | paired | +0.35844 | +0.54550 |
| 2 | diversity_selection | 3 | paired | +0.35844 | +0.54550 |
| 2 | dynamic_selection | 3 | paired | +0.36540 | +0.55253 |
| 2 | equal_weights | 3 | paired | +0.19036 | +0.22508 |
| 2 | exhaustive_selection | 3 | paired | +0.35844 | +0.54550 |
| 2 | forward_selection | 3 | paired | +0.35844 | +0.54550 |
| 2 | learned_weights | 3 | paired | +0.34781 | +0.51570 |
| 2 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 2 | threshold | 3 | paired | +0.35844 | +0.54550 |
| 2 | top_k | 3 | paired | +0.35844 | +0.54550 |
| 4 | – | 3 | paired | +0.22857 | +0.28337 |
| 5 | – | 1 | paired | +0.24726 | +0.31517 |
| 6 | backward_elimination | 1 | paired | +0.24726 | +0.31517 |
| 6 | best_party | 1 | paired | +0.24726 | +0.31517 |
| 6 | cost_aware | 1 | paired | +0.24726 | +0.31517 |
| 6 | diversity_selection | 1 | paired | +0.24726 | +0.31517 |
| 6 | dynamic_selection | 1 | paired | +0.26641 | +0.34873 |
| 6 | equal_weights | 1 | paired | +0.01316 | +0.01291 |
| 6 | exhaustive_selection | 1 | paired | +0.24726 | +0.31517 |
| 6 | forward_selection | 1 | paired | +0.24726 | +0.31517 |
| 6 | learned_weights | 1 | paired | +0.24400 | +0.30976 |
| 6 | stacking | 1 | paired | +0.34168 | +0.78172 |
| 6 | threshold | 1 | paired | +0.24726 | +0.31517 |
| 6 | top_k | 1 | paired | +0.24726 | +0.31517 |
| 7 | – | 9 | paired | +0.07678 | +0.08115 |
| 8 | backward_elimination | 9 | paired | +0.07678 | +0.08115 |
| 8 | best_party | 9 | paired | +0.07678 | +0.08115 |
| 8 | cost_aware | 9 | paired | +0.07678 | +0.08115 |
| 8 | diversity_selection | 9 | paired | +0.07678 | +0.08115 |
| 8 | dynamic_selection | 9 | paired | +0.13065 | +0.14723 |
| 8 | equal_weights | 9 | paired | -0.01336 | -0.01288 |
| 8 | exhaustive_selection | 9 | paired | +0.07678 | +0.08115 |
| 8 | forward_selection | 9 | paired | +0.07678 | +0.08115 |
| 8 | learned_weights | 9 | paired | +0.05953 | +0.06182 |
| 8 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 8 | threshold | 9 | paired | +0.07678 | +0.08115 |
| 8 | top_k | 9 | paired | +0.07678 | +0.08115 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.06339 | +0.07504 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.25415 | +0.34950 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.21711 | +0.29576 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.18420 | +0.22656 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.22749 | +0.31394 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.5850 | 3.5842 | – | – | – |
| 2 | – | – | 5.5457 | – | backward_elimination 1.1732, best_party 1.2287, cost_aware 0.8956, diversity_selection 1.1165, dynamic_selection 2.9245, equal_weights 3.4323, exhaustive_selection 0.9493, forward_selection 1.1043, learned_weights 3.3318, stacking 3.0815, threshold 1.0477, top_k 1.1745 | 26222592 | – |
| 3 | – | – | 16.5176 | 4.0557 | – | – | – |
| 4 | – | – | 0.2856 | 2.3837 | – | 9523200 | – |
| 5 | – | – | 0.1319 | 1.3596 | – | 6606848 | – |
| 6 | – | – | 3.6750 | – | backward_elimination 1.3581, best_party 1.4085, cost_aware 1.1684, diversity_selection 1.1910, dynamic_selection 4.0779, equal_weights 2.8883, exhaustive_selection 1.1397, forward_selection 1.3029, learned_weights 3.6484, stacking 3.3602, threshold 1.1620, top_k 1.3887 | 33685504 | – |
| 7 | – | – | 0.1525 | 1.4824 | – | 6139904 | – |
| 8 | – | – | 3.5008 | – | backward_elimination 0.7825, best_party 0.7290, cost_aware 0.6834, diversity_selection 0.6804, dynamic_selection 2.4072, equal_weights 3.1114, exhaustive_selection 1.1191, forward_selection 1.1276, learned_weights 5.7606, stacking 2.8362, threshold 0.9991, top_k 0.6231 | 29392896 | – |
| 9 | – | – | 10.3904 | 2.1863 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
