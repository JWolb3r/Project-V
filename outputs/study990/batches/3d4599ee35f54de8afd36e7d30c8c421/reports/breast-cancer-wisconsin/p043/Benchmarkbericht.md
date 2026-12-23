# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84334 | 0.85088 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89580 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89683 | 0.90351 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88690 | 0.89474 |
| 1 | breast-cancer-wisconsin | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87807 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86520 | 0.87719 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87807 | 0.88596 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88798 | 0.89474 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 2 | breast-cancer-wisconsin | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.92460 | 0.92982 |
| 3 | breast-cancer-wisconsin | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87996 | 0.89474 |
| 4 | breast-cancer-wisconsin | naive_bayes | 42 | central | identity / 1 | 0.92460 | 0.92982 |
| 5 | breast-cancer-wisconsin | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.85293 | 0.86842 |
| 6 | breast-cancer-wisconsin | naive_bayes | 123 | central | identity / 1 | 0.89580 | 0.90351 |
| 7 | breast-cancer-wisconsin | naive_bayes | 456 | central | identity / 1 | 0.91475 | 0.92105 |
| 8 | breast-cancer-wisconsin | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.84202 | 0.85088 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.87686 | 0.88596 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86359 | 0.87719 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88446 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.86669 | 0.87719 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.88446 | 0.89474 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |
| 9 | breast-cancer-wisconsin | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.89468 | 0.90351 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.00000 | +0.00000 |
| 1 | best_party | 4 | paired | -0.08126 | -0.07895 |
| 1 | cost_aware | 4 | paired | +0.00000 | +0.00000 |
| 1 | diversity_selection | 4 | paired | +0.00000 | +0.00000 |
| 1 | dynamic_selection | 4 | paired | -0.03770 | -0.03509 |
| 1 | equal_weights | 4 | paired | -0.03770 | -0.03509 |
| 1 | exhaustive_selection | 4 | paired | +0.00000 | +0.00000 |
| 1 | forward_selection | 4 | paired | +0.00000 | +0.00000 |
| 1 | learned_weights | 4 | paired | -0.02880 | -0.02632 |
| 1 | stacking | 4 | paired | -0.02777 | -0.02632 |
| 1 | threshold | 4 | paired | -0.03770 | -0.03509 |
| 1 | top_k | 4 | paired | +0.00000 | +0.00000 |
| 2 | backward_elimination | 7 | paired | +0.00985 | +0.00877 |
| 2 | best_party | 7 | paired | -0.03667 | -0.03509 |
| 2 | cost_aware | 7 | paired | +0.00985 | +0.00877 |
| 2 | diversity_selection | 7 | paired | +0.00985 | +0.00877 |
| 2 | dynamic_selection | 7 | paired | -0.03789 | -0.03509 |
| 2 | equal_weights | 7 | paired | -0.04955 | -0.04386 |
| 2 | exhaustive_selection | 7 | paired | +0.00985 | +0.00877 |
| 2 | forward_selection | 7 | paired | +0.00985 | +0.00877 |
| 2 | learned_weights | 7 | paired | -0.03667 | -0.03509 |
| 2 | stacking | 7 | paired | -0.02677 | -0.02632 |
| 2 | threshold | 7 | paired | +0.00985 | +0.00877 |
| 2 | top_k | 7 | paired | +0.00985 | +0.00877 |
| 3 | – | 4 | paired | -0.04465 | -0.03509 |
| 5 | – | 6 | paired | -0.04288 | -0.03509 |
| 8 | – | 7 | paired | -0.07273 | -0.07018 |
| 9 | backward_elimination | 6 | paired | -0.00112 | +0.00000 |
| 9 | best_party | 6 | paired | -0.01894 | -0.01754 |
| 9 | cost_aware | 6 | paired | -0.00112 | +0.00000 |
| 9 | diversity_selection | 6 | paired | -0.00112 | +0.00000 |
| 9 | dynamic_selection | 6 | paired | -0.03221 | -0.02632 |
| 9 | equal_weights | 6 | paired | -0.01134 | -0.00877 |
| 9 | exhaustive_selection | 6 | paired | -0.00112 | +0.00000 |
| 9 | forward_selection | 6 | paired | -0.00112 | +0.00000 |
| 9 | learned_weights | 6 | paired | -0.02911 | -0.02632 |
| 9 | stacking | 6 | paired | -0.01134 | -0.00877 |
| 9 | threshold | 6 | paired | -0.00112 | +0.00000 |
| 9 | top_k | 6 | paired | -0.00112 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03286 | -0.02924 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00965 | -0.00877 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04563 | -0.04386 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02196 | -0.02047 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00291 | +0.00292 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03153 | -0.02924 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03593 | -0.03216 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05342 | -0.04678 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1788 | – | backward_elimination 0.0285, best_party 0.0039, cost_aware 0.0342, diversity_selection 0.0101, dynamic_selection 0.0121, equal_weights 0.0314, exhaustive_selection 0.0056, forward_selection 0.0133, learned_weights 0.0213, stacking 0.0137, threshold 0.0131, top_k 0.0087 | 319488 | – |
| 2 | – | – | 0.1127 | – | backward_elimination 0.0221, best_party 0.0098, cost_aware 0.0614, diversity_selection 0.0414, dynamic_selection 0.0270, equal_weights 0.0183, exhaustive_selection 0.0090, forward_selection 0.0092, learned_weights 0.0137, stacking 0.0154, threshold 0.0135, top_k 0.0090 | 24576 | – |
| 3 | – | – | 0.0185 | 0.0047 | – | 20480 | – |
| 4 | – | – | 0.0057 | 0.0033 | – | – | – |
| 5 | – | – | 0.0152 | 0.0064 | – | 16384 | – |
| 6 | – | – | 0.0044 | 0.0039 | – | – | – |
| 7 | – | – | 0.0047 | 0.0030 | – | – | – |
| 8 | – | – | 0.0228 | 0.0051 | – | 16384 | – |
| 9 | – | – | 0.1041 | – | backward_elimination 0.0199, best_party 0.0058, cost_aware 0.0087, diversity_selection 0.0086, dynamic_selection 0.0139, equal_weights 0.0093, exhaustive_selection 0.0115, forward_selection 0.0121, learned_weights 0.0209, stacking 0.0153, threshold 0.0233, top_k 0.0232 | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
