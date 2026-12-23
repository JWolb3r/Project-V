# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86698 | 0.87752 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86698 | 0.87752 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.88161 | 0.89272 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86698 | 0.87752 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87492 | 0.88594 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87767 | 0.88826 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 2 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.87929 | 0.89001 |
| 3 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 4 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86928 | 0.88141 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85191 | 0.86314 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86225 | 0.87527 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86225 | 0.87527 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85191 | 0.86314 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85539 | 0.86647 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84328 | 0.85424 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85191 | 0.86314 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85191 | 0.86314 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85654 | 0.86928 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84922 | 0.86077 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84328 | 0.85424 |
| 6 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84558 | 0.85668 |
| 7 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.78101 | 0.79872 |
| 8 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81075 | 0.82260 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85987 | 0.87377 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86203 | 0.87271 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85948 | 0.86990 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85633 | 0.86708 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.86149 | 0.87219 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85948 | 0.86990 |
| 9 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85471 | 0.86533 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.01311 | +0.01462 |
| 2 | best_party | 1 | paired | +0.00080 | +0.00213 |
| 2 | cost_aware | 1 | paired | +0.00080 | +0.00213 |
| 2 | diversity_selection | 1 | paired | +0.01311 | +0.01462 |
| 2 | dynamic_selection | 1 | paired | +0.01543 | +0.01733 |
| 2 | equal_weights | 1 | paired | +0.01311 | +0.01462 |
| 2 | exhaustive_selection | 1 | paired | +0.01311 | +0.01462 |
| 2 | forward_selection | 1 | paired | +0.00080 | +0.00213 |
| 2 | learned_weights | 1 | paired | +0.00875 | +0.01055 |
| 2 | stacking | 1 | paired | +0.01149 | +0.01287 |
| 2 | threshold | 1 | paired | +0.01311 | +0.01462 |
| 2 | top_k | 1 | paired | +0.01311 | +0.01462 |
| 4 | – | 1 | paired | +0.00310 | +0.00602 |
| 6 | backward_elimination | 3 | paired | -0.01410 | -0.01205 |
| 6 | best_party | 3 | paired | -0.00376 | +0.00007 |
| 6 | cost_aware | 3 | paired | -0.00376 | +0.00007 |
| 6 | diversity_selection | 3 | paired | -0.01410 | -0.01205 |
| 6 | dynamic_selection | 3 | paired | -0.01062 | -0.00873 |
| 6 | equal_weights | 3 | paired | -0.02273 | -0.02095 |
| 6 | exhaustive_selection | 3 | paired | -0.01410 | -0.01205 |
| 6 | forward_selection | 3 | paired | -0.01410 | -0.01205 |
| 6 | learned_weights | 3 | paired | -0.00947 | -0.00591 |
| 6 | stacking | 3 | paired | -0.01679 | -0.01442 |
| 6 | threshold | 3 | paired | -0.02273 | -0.02095 |
| 6 | top_k | 3 | paired | -0.02043 | -0.01851 |
| 7 | – | 3 | paired | -0.08500 | -0.07647 |
| 8 | – | 5 | paired | -0.05509 | -0.05254 |
| 9 | backward_elimination | 5 | paired | -0.01113 | -0.00981 |
| 9 | best_party | 5 | paired | -0.00597 | -0.00137 |
| 9 | cost_aware | 5 | paired | -0.01113 | -0.00981 |
| 9 | diversity_selection | 5 | paired | -0.01113 | -0.00981 |
| 9 | dynamic_selection | 5 | paired | -0.00381 | -0.00243 |
| 9 | equal_weights | 5 | paired | -0.00636 | -0.00524 |
| 9 | exhaustive_selection | 5 | paired | -0.01113 | -0.00981 |
| 9 | forward_selection | 5 | paired | -0.01113 | -0.00981 |
| 9 | learned_weights | 5 | paired | -0.00951 | -0.00806 |
| 9 | stacking | 5 | paired | -0.00435 | -0.00295 |
| 9 | threshold | 5 | paired | -0.00636 | -0.00524 |
| 9 | top_k | 5 | paired | -0.01113 | -0.00981 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00533 | -0.00386 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00814 | -0.00658 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00341 | -0.00114 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00321 | -0.00150 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00470 | -0.00253 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04567 | -0.04100 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00033 | +0.00206 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00404 | -0.00241 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00404 | -0.00241 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00615 | -0.00457 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00533 | -0.00386 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00298 | +0.00028 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00404 | -0.00241 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.2285 | 0.5834 | – | – | – |
| 2 | – | – | 2.7638 | – | backward_elimination 1.2235, best_party 0.4172, cost_aware 0.3123, diversity_selection 1.0728, dynamic_selection 0.9355, equal_weights 1.0940, exhaustive_selection 0.9357, forward_selection 0.3011, learned_weights 0.8648, stacking 0.9002, threshold 0.8090, top_k 0.8895 | – | – |
| 3 | – | – | 6.1045 | 0.4668 | – | – | – |
| 4 | – | – | 0.0099 | 0.4155 | – | – | – |
| 5 | – | – | 10.6174 | 0.4612 | – | – | – |
| 6 | – | – | 3.0644 | – | backward_elimination 0.7344, best_party 0.3484, cost_aware 0.3176, diversity_selection 0.5870, dynamic_selection 0.8526, equal_weights 1.0029, exhaustive_selection 0.5783, forward_selection 0.5387, learned_weights 0.8880, stacking 0.8495, threshold 0.8435, top_k 0.5570 | – | – |
| 7 | – | – | 0.0116 | 0.3673 | – | – | – |
| 8 | – | – | 0.0095 | 0.3871 | – | – | – |
| 9 | – | – | 3.2003 | – | backward_elimination 0.5718, best_party 0.2566, cost_aware 0.5421, diversity_selection 0.5688, dynamic_selection 1.3978, equal_weights 1.0299, exhaustive_selection 0.6432, forward_selection 0.6454, learned_weights 0.9972, stacking 0.9943, threshold 0.9433, top_k 0.5296 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
