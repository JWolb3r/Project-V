# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87260 | 0.88329 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87329 | 0.88400 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87260 | 0.88329 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84721 | 0.85991 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85702 | 0.86949 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87260 | 0.88329 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84444 | 0.85698 |
| 3 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85711 | 0.86807 |
| 4 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 5 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87917 | 0.88963 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87523 | 0.88555 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86679 | 0.87693 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86910 | 0.87928 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87523 | 0.88555 |
| 6 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86484 | 0.87497 |
| 7 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 8 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86699 | 0.88028 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85711 | 0.86807 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.85711 | 0.86807 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87717 | 0.88796 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.86704 | 0.87787 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87123 | 0.88188 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.87256 | 0.88319 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.02174 | -0.01841 |
| 2 | best_party | 1 | paired | -0.02174 | -0.01841 |
| 2 | cost_aware | 1 | paired | -0.02174 | -0.01841 |
| 2 | diversity_selection | 1 | paired | +0.00642 | +0.00790 |
| 2 | dynamic_selection | 1 | paired | +0.00711 | +0.00861 |
| 2 | equal_weights | 1 | paired | +0.00642 | +0.00790 |
| 2 | exhaustive_selection | 1 | paired | -0.02174 | -0.01841 |
| 2 | forward_selection | 1 | paired | -0.02174 | -0.01841 |
| 2 | learned_weights | 1 | paired | -0.01897 | -0.01548 |
| 2 | stacking | 1 | paired | -0.00916 | -0.00590 |
| 2 | threshold | 1 | paired | +0.00642 | +0.00790 |
| 2 | top_k | 1 | paired | -0.02174 | -0.01841 |
| 3 | – | 4 | paired | -0.00890 | -0.00712 |
| 5 | – | 7 | paired | -0.00100 | -0.00017 |
| 6 | backward_elimination | 7 | paired | -0.00100 | -0.00017 |
| 6 | best_party | 7 | paired | -0.00100 | -0.00017 |
| 6 | cost_aware | 7 | paired | -0.00100 | -0.00017 |
| 6 | diversity_selection | 7 | paired | -0.00100 | -0.00017 |
| 6 | dynamic_selection | 7 | paired | +0.01333 | +0.01449 |
| 6 | equal_weights | 7 | paired | +0.00939 | +0.01041 |
| 6 | exhaustive_selection | 7 | paired | -0.00100 | -0.00017 |
| 6 | forward_selection | 7 | paired | -0.00100 | -0.00017 |
| 6 | learned_weights | 7 | paired | +0.00095 | +0.00179 |
| 6 | stacking | 7 | paired | +0.00326 | +0.00414 |
| 6 | threshold | 7 | paired | +0.00939 | +0.01041 |
| 6 | top_k | 7 | paired | -0.00100 | -0.00017 |
| 8 | – | 1 | paired | +0.00081 | +0.00489 |
| 9 | backward_elimination | 4 | paired | +0.00655 | +0.00800 |
| 9 | best_party | 4 | paired | -0.00890 | -0.00712 |
| 9 | cost_aware | 4 | paired | -0.00890 | -0.00712 |
| 9 | diversity_selection | 4 | paired | +0.00655 | +0.00800 |
| 9 | dynamic_selection | 4 | paired | +0.01116 | +0.01276 |
| 9 | equal_weights | 4 | paired | +0.00655 | +0.00800 |
| 9 | exhaustive_selection | 4 | paired | +0.00655 | +0.00800 |
| 9 | forward_selection | 4 | paired | +0.00655 | +0.00800 |
| 9 | learned_weights | 4 | paired | +0.00103 | +0.00267 |
| 9 | stacking | 4 | paired | +0.00522 | +0.00669 |
| 9 | threshold | 4 | paired | +0.00655 | +0.00800 |
| 9 | top_k | 4 | paired | +0.00655 | +0.00800 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00540 | -0.00353 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00540 | -0.00353 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00399 | +0.00524 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00745 | +0.00877 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00745 | +0.00877 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01053 | +0.01195 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00540 | -0.00353 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00566 | -0.00367 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00857 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00303 | -0.00080 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01055 | -0.00857 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00023 | +0.00164 |
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00540 | -0.00353 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.0342 | 0.3714 | – | – | – |
| 2 | – | – | 3.1628 | – | backward_elimination 0.3441, best_party 0.3030, cost_aware 0.2822, diversity_selection 0.4705, dynamic_selection 0.4735, equal_weights 0.4694, exhaustive_selection 0.2308, forward_selection 0.2720, learned_weights 0.5038, stacking 0.4915, threshold 0.4571, top_k 0.2412 | – | – |
| 3 | – | – | 0.0072 | 0.3154 | – | – | – |
| 4 | – | – | 4.0170 | 0.3233 | – | – | – |
| 5 | – | – | 0.0074 | 0.2781 | – | – | – |
| 6 | – | – | 3.7082 | – | backward_elimination 0.2683, best_party 0.2662, cost_aware 0.2609, diversity_selection 0.2496, dynamic_selection 0.5586, equal_weights 0.5056, exhaustive_selection 0.2900, forward_selection 0.2724, learned_weights 0.5431, stacking 0.5164, threshold 0.5438, top_k 0.3337 | – | – |
| 7 | – | – | 8.0439 | 0.3381 | – | – | – |
| 8 | – | – | 0.0085 | 0.3215 | – | – | – |
| 9 | – | – | 2.6458 | – | backward_elimination 0.5345, best_party 0.2291, cost_aware 0.2421, diversity_selection 0.4995, dynamic_selection 0.5070, equal_weights 0.4992, exhaustive_selection 0.4573, forward_selection 0.4826, learned_weights 0.5190, stacking 0.5419, threshold 0.5660, top_k 0.5321 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
