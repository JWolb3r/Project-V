# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35587 | 0.43081 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.08516 | 0.11971 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29191 | 0.36056 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25378 | 0.53820 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29169 | 0.36696 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.14898 | 0.16667 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20741 | 0.20522 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20741 | 0.20522 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21440 | 0.21682 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21440 | 0.21682 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32255 | 0.33523 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.07878 | 0.11885 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21440 | 0.21682 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21440 | 0.21682 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.08925 | 0.12467 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23484 | 0.54321 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.20741 | 0.20522 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.21440 | 0.21682 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27219 | 0.36123 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35742 | 0.44226 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.17057 | 0.17381 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23309 | 0.25387 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25159 | 0.53734 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.25085 | 0.30383 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30512 | 0.36514 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.15018 | 0.15769 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.14708 | 0.16079 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.08753 | +0.15902 |
| 2 | best_party | 9 | paired | +0.08753 | +0.15902 |
| 2 | cost_aware | 9 | paired | +0.08753 | +0.15902 |
| 2 | diversity_selection | 9 | paired | +0.08753 | +0.15902 |
| 2 | dynamic_selection | 9 | paired | +0.15171 | +0.22287 |
| 2 | equal_weights | 9 | paired | -0.11900 | -0.08823 |
| 2 | exhaustive_selection | 9 | paired | +0.08753 | +0.15902 |
| 2 | forward_selection | 9 | paired | +0.08753 | +0.15902 |
| 2 | learned_weights | 9 | paired | +0.08775 | +0.15262 |
| 2 | stacking | 9 | paired | +0.04962 | +0.33026 |
| 2 | threshold | 9 | paired | +0.08753 | +0.15902 |
| 2 | top_k | 9 | paired | +0.08753 | +0.15902 |
| 4 | – | 3 | paired | -0.06367 | -0.05143 |
| 5 | backward_elimination | 3 | paired | -0.00523 | -0.01288 |
| 5 | best_party | 3 | paired | -0.00523 | -0.01288 |
| 5 | cost_aware | 3 | paired | +0.00176 | -0.00128 |
| 5 | diversity_selection | 3 | paired | +0.00176 | -0.00128 |
| 5 | dynamic_selection | 3 | paired | +0.10990 | +0.11712 |
| 5 | equal_weights | 3 | paired | -0.13386 | -0.09925 |
| 5 | exhaustive_selection | 3 | paired | +0.00176 | -0.00128 |
| 5 | forward_selection | 3 | paired | +0.00176 | -0.00128 |
| 5 | learned_weights | 3 | paired | -0.12340 | -0.09343 |
| 5 | stacking | 3 | paired | +0.02220 | +0.32511 |
| 5 | threshold | 3 | paired | -0.00523 | -0.01288 |
| 5 | top_k | 3 | paired | +0.00176 | -0.00128 |
| 6 | backward_elimination | 1 | paired | +0.06092 | +0.12224 |
| 6 | best_party | 1 | paired | +0.02799 | +0.11832 |
| 6 | cost_aware | 1 | paired | +0.06092 | +0.12224 |
| 6 | diversity_selection | 1 | paired | +0.06092 | +0.12224 |
| 6 | dynamic_selection | 1 | paired | +0.11323 | +0.19935 |
| 6 | equal_weights | 1 | paired | -0.07363 | -0.06909 |
| 6 | exhaustive_selection | 1 | paired | +0.06092 | +0.12224 |
| 6 | forward_selection | 1 | paired | +0.06092 | +0.12224 |
| 6 | learned_weights | 1 | paired | -0.01111 | +0.01096 |
| 6 | stacking | 1 | paired | +0.00740 | +0.29443 |
| 6 | threshold | 1 | paired | +0.00666 | +0.06092 |
| 6 | top_k | 1 | paired | +0.06092 | +0.12224 |
| 7 | – | 9 | paired | -0.05398 | -0.05025 |
| 8 | – | 1 | paired | -0.09711 | -0.08211 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02965 | +0.06902 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01558 | +0.02338 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05007 | +0.09332 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05007 | +0.09332 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05007 | +0.09332 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02641 | +0.31660 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10883 | -0.08553 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07159 | -0.06126 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05007 | +0.09332 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.12495 | +0.17978 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.05007 | +0.09332 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03676 | +0.08815 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04774 | +0.08946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.4432 | 1.1682 | – | – | – |
| 2 | – | – | 2.1032 | – | backward_elimination 0.3946, best_party 0.4941, cost_aware 0.4388, diversity_selection 0.4314, dynamic_selection 2.3636, equal_weights 2.4886, exhaustive_selection 0.4326, forward_selection 0.4748, learned_weights 2.2598, stacking 2.3407, threshold 0.5242, top_k 0.4778 | 98762752 | – |
| 3 | – | – | 4.3940 | 1.1366 | – | – | – |
| 4 | – | – | 0.0673 | 0.4590 | – | 24055808 | – |
| 5 | – | – | 1.9882 | – | backward_elimination 0.5162, best_party 0.4948, cost_aware 0.9860, diversity_selection 0.9397, dynamic_selection 2.2584, equal_weights 2.1254, exhaustive_selection 0.8668, forward_selection 0.9404, learned_weights 2.2968, stacking 2.5409, threshold 0.5023, top_k 0.9787 | 95993856 | – |
| 6 | – | – | 2.1861 | – | backward_elimination 0.9530, best_party 0.4480, cost_aware 1.0832, diversity_selection 0.8901, dynamic_selection 2.9381, equal_weights 2.7278, exhaustive_selection 1.1281, forward_selection 0.9502, learned_weights 2.4409, stacking 2.6321, threshold 1.5106, top_k 1.2568 | 99491840 | – |
| 7 | – | – | 0.0516 | 0.5685 | – | 32550912 | – |
| 8 | – | – | 0.0535 | 0.6044 | – | 29081600 | – |
| 9 | – | – | 4.0666 | 1.0195 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
