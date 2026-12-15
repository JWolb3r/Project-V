# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84202 | 0.85088 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86359 | 0.87719 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88446 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86669 | 0.87719 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88446 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 2 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89468 | 0.90351 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87996 | 0.89474 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.85293 | 0.86842 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84334 | 0.85088 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88690 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88690 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.89683 | 0.90351 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88690 | 0.89474 |
| 6 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 7 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87807 | 0.88596 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87686 | 0.88596 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.86520 | 0.87719 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.87807 | 0.88596 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.88798 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |
| 9 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.07273 | -0.07018 |
| 2 | backward_elimination | 7 | paired | -0.00112 | +0.00000 |
| 2 | best_party | 7 | paired | -0.01894 | -0.01754 |
| 2 | cost_aware | 7 | paired | -0.00112 | +0.00000 |
| 2 | diversity_selection | 7 | paired | -0.00112 | +0.00000 |
| 2 | dynamic_selection | 7 | paired | -0.03221 | -0.02632 |
| 2 | equal_weights | 7 | paired | -0.01134 | -0.00877 |
| 2 | exhaustive_selection | 7 | paired | -0.00112 | +0.00000 |
| 2 | forward_selection | 7 | paired | -0.00112 | +0.00000 |
| 2 | learned_weights | 7 | paired | -0.02911 | -0.02632 |
| 2 | stacking | 7 | paired | -0.01134 | -0.00877 |
| 2 | threshold | 7 | paired | -0.00112 | +0.00000 |
| 2 | top_k | 7 | paired | -0.00112 | +0.00000 |
| 3 | – | 4 | paired | -0.04465 | -0.03509 |
| 5 | – | 7 | paired | -0.04288 | -0.03509 |
| 6 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 4 | paired | -0.08126 | -0.07895 |
| 6 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 4 | paired | -0.03770 | -0.03509 |
| 6 | equal_weights | 4 | paired | -0.03770 | -0.03509 |
| 6 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 4 | paired | -0.02880 | -0.02632 |
| 6 | stacking | 4 | paired | -0.02777 | -0.02632 |
| 6 | threshold | 4 | paired | -0.03770 | -0.03509 |
| 6 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 8 | paired | +0.00985 | +0.00877 |
| 9 | best_party | 8 | paired | -0.03667 | -0.03509 |
| 9 | cost_aware | 8 | paired | +0.00985 | +0.00877 |
| 9 | diversity_selection | 8 | paired | +0.00985 | +0.00877 |
| 9 | dynamic_selection | 8 | paired | -0.03789 | -0.03509 |
| 9 | equal_weights | 8 | paired | -0.04955 | -0.04386 |
| 9 | exhaustive_selection | 8 | paired | +0.00985 | +0.00877 |
| 9 | forward_selection | 8 | paired | +0.00985 | +0.00877 |
| 9 | learned_weights | 8 | paired | -0.03667 | -0.03509 |
| 9 | stacking | 8 | paired | -0.02677 | -0.02632 |
| 9 | threshold | 8 | paired | +0.00985 | +0.00877 |
| 9 | top_k | 8 | paired | +0.00985 | +0.00877 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05342 | -0.04678 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03286 | -0.02924 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04563 | -0.04386 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03153 | -0.02924 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02196 | -0.02047 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03593 | -0.03216 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00965 | -0.00877 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0144 | 0.0042 | – | 16384 | – |
| 2 | – | – | 0.2529 | – | backward_elimination 0.0810, best_party 0.0067, cost_aware 0.0084, diversity_selection 0.0100, dynamic_selection 0.0125, equal_weights 0.0152, exhaustive_selection 0.0093, forward_selection 0.0093, learned_weights 0.0128, stacking 0.0621, threshold 0.0084, top_k 0.0156 | 20480 | – |
| 3 | – | – | 0.0175 | 0.0032 | – | 77824 | – |
| 4 | – | – | 0.0042 | 0.0027 | – | – | – |
| 5 | – | – | 0.1234 | 0.0035 | – | 16384 | – |
| 6 | – | – | 0.1196 | – | backward_elimination 0.0154, best_party 0.0098, cost_aware 0.0398, diversity_selection 0.0080, dynamic_selection 0.0213, equal_weights 0.0155, exhaustive_selection 0.0078, forward_selection 0.0061, learned_weights 0.0126, stacking 0.0195, threshold 0.0141, top_k 0.0119 | 315392 | – |
| 7 | – | – | 0.0034 | 0.0024 | – | – | – |
| 8 | – | – | 0.0032 | 0.0023 | – | – | – |
| 9 | – | – | 0.0951 | – | backward_elimination 0.0104, best_party 0.0047, cost_aware 0.0088, diversity_selection 0.0091, dynamic_selection 0.0128, equal_weights 0.0127, exhaustive_selection 0.0110, forward_selection 0.0085, learned_weights 0.0118, stacking 0.0206, threshold 0.0070, top_k 0.0058 | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
