# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22640 | 0.63692 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14212 | 0.54180 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14922 | 0.54652 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23639 | 0.67617 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.28113 | 0.69467 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 3 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 4 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22763 | 0.66376 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23398 | 0.67048 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22944 | 0.65593 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22944 | 0.65593 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23398 | 0.67048 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.16785 | 0.55431 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.15551 | 0.54096 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23398 | 0.67048 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23398 | 0.67048 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23247 | 0.66678 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.30125 | 0.71389 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22944 | 0.65593 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23398 | 0.67048 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22763 | 0.66376 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22763 | 0.66376 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.14138 | 0.53884 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.18276 | 0.57625 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22894 | 0.66661 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.32907 | 0.71306 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 6 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.22937 | 0.66636 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 8 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23646 | 0.67611 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10993 | -0.10004 |
| 3 | backward_elimination | 7 | paired | -0.02945 | -0.04015 |
| 3 | best_party | 7 | paired | -0.02945 | -0.04015 |
| 3 | cost_aware | 7 | paired | -0.02945 | -0.04015 |
| 3 | diversity_selection | 7 | paired | -0.02945 | -0.04015 |
| 3 | dynamic_selection | 7 | paired | -0.12379 | -0.17447 |
| 3 | equal_weights | 7 | paired | -0.11668 | -0.16974 |
| 3 | exhaustive_selection | 7 | paired | -0.02945 | -0.04015 |
| 3 | forward_selection | 7 | paired | -0.02945 | -0.04015 |
| 3 | learned_weights | 7 | paired | -0.02952 | -0.04009 |
| 3 | stacking | 7 | paired | +0.01522 | -0.02159 |
| 3 | threshold | 7 | paired | -0.02945 | -0.04015 |
| 3 | top_k | 7 | paired | -0.02945 | -0.04015 |
| 4 | – | 9 | paired | -0.01736 | -0.03721 |
| 5 | backward_elimination | 1 | paired | -0.10235 | -0.06648 |
| 5 | best_party | 1 | paired | -0.10689 | -0.08103 |
| 5 | cost_aware | 1 | paired | -0.10689 | -0.08103 |
| 5 | diversity_selection | 1 | paired | -0.10235 | -0.06648 |
| 5 | dynamic_selection | 1 | paired | -0.16848 | -0.18265 |
| 5 | equal_weights | 1 | paired | -0.18082 | -0.19600 |
| 5 | exhaustive_selection | 1 | paired | -0.10235 | -0.06648 |
| 5 | forward_selection | 1 | paired | -0.10235 | -0.06648 |
| 5 | learned_weights | 1 | paired | -0.10386 | -0.07018 |
| 5 | stacking | 1 | paired | -0.03508 | -0.02306 |
| 5 | threshold | 1 | paired | -0.10689 | -0.08103 |
| 5 | top_k | 1 | paired | -0.10235 | -0.06648 |
| 6 | backward_elimination | 9 | paired | -0.01561 | -0.03462 |
| 6 | best_party | 9 | paired | -0.01736 | -0.03721 |
| 6 | cost_aware | 9 | paired | -0.01736 | -0.03721 |
| 6 | diversity_selection | 9 | paired | -0.01561 | -0.03462 |
| 6 | dynamic_selection | 9 | paired | -0.10360 | -0.16214 |
| 6 | equal_weights | 9 | paired | -0.06223 | -0.12472 |
| 6 | exhaustive_selection | 9 | paired | -0.01561 | -0.03462 |
| 6 | forward_selection | 9 | paired | -0.01561 | -0.03462 |
| 6 | learned_weights | 9 | paired | -0.01605 | -0.03437 |
| 6 | stacking | 9 | paired | +0.08408 | +0.01208 |
| 6 | threshold | 9 | paired | -0.01561 | -0.03462 |
| 6 | top_k | 9 | paired | -0.01561 | -0.03462 |
| 8 | – | 7 | paired | -0.02945 | -0.04015 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04914 | -0.04708 |
| neural_network | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04914 | -0.04708 |
| neural_network | party_local / top_k | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04914 | -0.04708 |
| neural_network | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11991 | -0.16349 |
| neural_network | party_local / threshold | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05065 | -0.05193 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13196 | -0.17308 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04914 | -0.04708 |
| neural_network | party_local / best_party | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05123 | -0.05280 |
| neural_network | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05225 | -0.05913 |
| neural_network | party_local / stacking | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02141 | -0.01086 |
| neural_network | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05123 | -0.05280 |
| neural_network | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04914 | -0.04708 |
| neural_network | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04981 | -0.04821 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 187.8588 | 3.4708 | – | – | – |
| 2 | – | – | 0.0543 | 0.9344 | – | 3588096 | – |
| 3 | – | – | 448.9824 | – | backward_elimination 0.4998, best_party 0.4762, cost_aware 0.5173, diversity_selection 0.4645, dynamic_selection 3.1407, equal_weights 2.7787, exhaustive_selection 0.5115, forward_selection 0.4854, learned_weights 2.9327, stacking 2.9538, threshold 0.4562, top_k 0.4646 | 24858624 | – |
| 4 | – | – | 0.0418 | 0.6067 | – | 2879488 | – |
| 5 | – | – | 323.9470 | – | backward_elimination 0.9644, best_party 0.5036, cost_aware 0.5388, diversity_selection 0.9108, dynamic_selection 3.0618, equal_weights 2.7630, exhaustive_selection 0.8976, forward_selection 0.9309, learned_weights 2.9194, stacking 2.8571, threshold 0.4491, top_k 0.9558 | 25935872 | – |
| 6 | – | – | 435.3405 | – | backward_elimination 2.1818, best_party 0.4932, cost_aware 0.4829, diversity_selection 2.1758, dynamic_selection 3.0867, equal_weights 3.2881, exhaustive_selection 2.0739, forward_selection 2.0971, learned_weights 3.0992, stacking 3.1088, threshold 2.0281, top_k 2.0438 | 24694784 | – |
| 7 | – | – | 119.8359 | 1.5929 | – | – | – |
| 8 | – | – | 0.0512 | 0.5925 | – | 3440640 | – |
| 9 | – | – | 196.3947 | 2.2902 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
