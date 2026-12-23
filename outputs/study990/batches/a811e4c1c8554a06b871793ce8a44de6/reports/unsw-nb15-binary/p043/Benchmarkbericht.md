# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71264 | 0.71485 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.25296 | 0.32602 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64928 | 0.64945 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.71343 | 0.71571 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64946 | 0.64964 |
| 3 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.29701 | 0.35400 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24853 | 0.32331 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70849 | 0.71015 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24853 | 0.32331 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64344 | 0.64347 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70959 | 0.71129 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64353 | 0.64356 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24801 | 0.32299 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70969 | 0.71152 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.24801 | 0.32299 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64483 | 0.64489 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.70992 | 0.71178 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 0.64485 | 0.64491 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.02773 | +0.02783 |
| 2 | best_party | 9 | paired | +0.02773 | +0.02783 |
| 2 | cost_aware | 9 | paired | +0.02773 | +0.02783 |
| 2 | diversity_selection | 9 | paired | +0.02773 | +0.02783 |
| 2 | dynamic_selection | 9 | paired | +0.09091 | +0.09304 |
| 2 | equal_weights | 9 | paired | -0.36877 | -0.29580 |
| 2 | exhaustive_selection | 9 | paired | +0.02773 | +0.02783 |
| 2 | forward_selection | 9 | paired | +0.02773 | +0.02783 |
| 2 | learned_weights | 9 | paired | +0.02754 | +0.02764 |
| 2 | stacking | 9 | paired | +0.09169 | +0.09390 |
| 2 | threshold | 9 | paired | +0.02773 | +0.02783 |
| 2 | top_k | 9 | paired | +0.02773 | +0.02783 |
| 3 | – | 9 | paired | -0.32472 | -0.26782 |
| 4 | – | 1 | paired | +0.02279 | +0.02277 |
| 5 | – | 8 | paired | +0.02182 | +0.02176 |
| 6 | backward_elimination | 8 | paired | -0.37318 | -0.29849 |
| 6 | best_party | 8 | paired | +0.02182 | +0.02176 |
| 6 | cost_aware | 8 | paired | +0.02182 | +0.02176 |
| 6 | diversity_selection | 8 | paired | +0.02182 | +0.02176 |
| 6 | dynamic_selection | 8 | paired | +0.08678 | +0.08835 |
| 6 | equal_weights | 8 | paired | -0.37318 | -0.29849 |
| 6 | exhaustive_selection | 8 | paired | +0.02182 | +0.02176 |
| 6 | forward_selection | 8 | paired | +0.02182 | +0.02176 |
| 6 | learned_weights | 8 | paired | +0.02173 | +0.02167 |
| 6 | stacking | 8 | paired | +0.08788 | +0.08949 |
| 6 | threshold | 8 | paired | +0.02182 | +0.02176 |
| 6 | top_k | 8 | paired | +0.02182 | +0.02176 |
| 7 | backward_elimination | 1 | paired | -0.37405 | -0.29915 |
| 7 | best_party | 1 | paired | +0.02279 | +0.02277 |
| 7 | cost_aware | 1 | paired | +0.02279 | +0.02277 |
| 7 | diversity_selection | 1 | paired | +0.02279 | +0.02277 |
| 7 | dynamic_selection | 1 | paired | +0.08763 | +0.08938 |
| 7 | equal_weights | 1 | paired | -0.37405 | -0.29915 |
| 7 | exhaustive_selection | 1 | paired | +0.02279 | +0.02277 |
| 7 | forward_selection | 1 | paired | +0.02279 | +0.02277 |
| 7 | learned_weights | 1 | paired | +0.02277 | +0.02274 |
| 7 | stacking | 1 | paired | +0.08785 | +0.08964 |
| 7 | threshold | 1 | paired | +0.02279 | +0.02277 |
| 7 | top_k | 1 | paired | +0.02279 | +0.02277 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02401 | +0.02402 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.37200 | -0.29781 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.23984 | -0.18994 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08844 | +0.09025 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09337 | -0.07443 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08914 | +0.09101 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.02411 | +0.02412 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1761 | 3.4276 | – | – | – |
| 2 | – | – | 0.9015 | – | backward_elimination 2.1774, best_party 1.7362, cost_aware 1.6147, diversity_selection 1.8411, dynamic_selection 4.9566, equal_weights 4.4913, exhaustive_selection 1.6476, forward_selection 1.6454, learned_weights 5.0031, stacking 4.4680, threshold 1.6690, top_k 2.3384 | 26128384 | – |
| 3 | – | – | 0.0376 | 1.7661 | – | 3252224 | – |
| 4 | – | – | 0.0383 | 1.7920 | – | 5193728 | – |
| 5 | – | – | 0.0545 | 2.1517 | – | 4612096 | – |
| 6 | – | – | 1.1529 | – | backward_elimination 5.2796, best_party 1.5358, cost_aware 1.8724, diversity_selection 1.7159, dynamic_selection 5.1034, equal_weights 4.5955, exhaustive_selection 1.3635, forward_selection 1.7891, learned_weights 5.9319, stacking 4.9265, threshold 1.7150, top_k 1.7845 | 24158208 | – |
| 7 | – | – | 1.0745 | – | backward_elimination 4.4294, best_party 1.8878, cost_aware 1.4681, diversity_selection 1.6302, dynamic_selection 4.5327, equal_weights 4.9204, exhaustive_selection 1.5470, forward_selection 1.5709, learned_weights 5.6112, stacking 5.0863, threshold 2.4888, top_k 1.7429 | 25890816 | – |
| 8 | – | – | 1.0954 | 3.4100 | – | – | – |
| 9 | – | – | 1.0772 | 4.0940 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
