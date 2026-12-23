# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24665 | 0.70733 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24309 | 0.69549 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24309 | 0.69549 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24665 | 0.70733 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24241 | 0.69602 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24736 | 0.71019 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24665 | 0.70733 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24665 | 0.70733 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24775 | 0.71165 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34514 | 0.73002 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24736 | 0.71019 |
| 1 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24665 | 0.70733 |
| 2 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 3 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24299 | 0.69883 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25188 | 0.70857 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24428 | 0.70068 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24790 | 0.71133 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26340 | 0.71243 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.33839 | 0.73152 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25102 | 0.70551 |
| 5 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26444 | 0.71217 |
| 6 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24384 | 0.69018 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25664 | 0.70527 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25285 | 0.70442 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.32436 | 0.72934 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27379 | 0.70515 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27550 | 0.69689 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24045 | 0.69329 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.00166 | +0.00635 |
| 1 | best_party | 8 | paired | -0.00190 | -0.00549 |
| 1 | cost_aware | 8 | paired | -0.00190 | -0.00549 |
| 1 | diversity_selection | 8 | paired | +0.00166 | +0.00635 |
| 1 | dynamic_selection | 8 | paired | -0.00258 | -0.00496 |
| 1 | equal_weights | 8 | paired | +0.00237 | +0.00922 |
| 1 | exhaustive_selection | 8 | paired | +0.00166 | +0.00635 |
| 1 | forward_selection | 8 | paired | +0.00166 | +0.00635 |
| 1 | learned_weights | 8 | paired | +0.00276 | +0.01068 |
| 1 | stacking | 8 | paired | +0.10015 | +0.02905 |
| 1 | threshold | 8 | paired | +0.00237 | +0.00922 |
| 1 | top_k | 8 | paired | +0.00166 | +0.00635 |
| 3 | – | 2 | paired | -0.09334 | -0.03813 |
| 4 | – | 6 | paired | -0.01403 | -0.00769 |
| 5 | backward_elimination | 2 | paired | -0.07189 | -0.02479 |
| 5 | best_party | 2 | paired | -0.07189 | -0.02479 |
| 5 | cost_aware | 2 | paired | -0.07189 | -0.02479 |
| 5 | diversity_selection | 2 | paired | -0.07189 | -0.02479 |
| 5 | dynamic_selection | 2 | paired | -0.09205 | -0.03628 |
| 5 | equal_weights | 2 | paired | -0.08843 | -0.02563 |
| 5 | exhaustive_selection | 2 | paired | -0.07189 | -0.02479 |
| 5 | forward_selection | 2 | paired | -0.07189 | -0.02479 |
| 5 | learned_weights | 2 | paired | -0.07293 | -0.02453 |
| 5 | stacking | 2 | paired | +0.00206 | -0.00544 |
| 5 | threshold | 2 | paired | -0.08531 | -0.03145 |
| 5 | top_k | 2 | paired | -0.07189 | -0.02479 |
| 7 | backward_elimination | 6 | paired | +0.00959 | -0.01937 |
| 7 | best_party | 6 | paired | +0.00959 | -0.01937 |
| 7 | cost_aware | 6 | paired | +0.00959 | -0.01937 |
| 7 | diversity_selection | 6 | paired | +0.00959 | -0.01937 |
| 7 | dynamic_selection | 6 | paired | -0.02207 | -0.02609 |
| 7 | equal_weights | 6 | paired | -0.00927 | -0.01100 |
| 7 | exhaustive_selection | 6 | paired | +0.00959 | -0.01937 |
| 7 | forward_selection | 6 | paired | +0.00959 | -0.01937 |
| 7 | learned_weights | 6 | paired | -0.01306 | -0.01184 |
| 7 | stacking | 6 | paired | +0.05845 | +0.01308 |
| 7 | threshold | 6 | paired | +0.00789 | -0.01112 |
| 7 | top_k | 6 | paired | +0.00959 | -0.01937 |
| 9 | – | 8 | paired | -0.00454 | -0.00768 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02140 | -0.01655 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02140 | -0.01655 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02774 | -0.00856 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03890 | -0.02244 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03178 | -0.00914 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02021 | -0.01260 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03730 | -0.01784 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02021 | -0.01260 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02021 | -0.01260 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02021 | -0.01260 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02502 | -0.01112 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02021 | -0.01260 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.05355 | +0.01223 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 443.8604 | – | backward_elimination 3.0862, best_party 1.4812, cost_aware 1.2657, diversity_selection 4.0738, dynamic_selection 4.9835, equal_weights 5.9476, exhaustive_selection 4.7747, forward_selection 4.6090, learned_weights 6.1646, stacking 6.0866, threshold 4.2128, top_k 3.5839 | 23625728 | – |
| 2 | – | – | 198.5186 | 2.1839 | – | – | – |
| 3 | – | – | 0.0442 | 1.1964 | – | 3940352 | – |
| 4 | – | – | 0.0597 | 1.9588 | – | 2867200 | – |
| 5 | – | – | 454.7964 | – | backward_elimination 1.3826, best_party 1.8724, cost_aware 1.6506, diversity_selection 1.5281, dynamic_selection 4.9083, equal_weights 4.8875, exhaustive_selection 2.1675, forward_selection 1.3340, learned_weights 5.2622, stacking 4.9615, threshold 2.9886, top_k 1.1432 | 26714112 | – |
| 6 | – | – | 190.8767 | 2.7547 | – | – | – |
| 7 | – | – | 477.5949 | – | backward_elimination 1.8401, best_party 1.2532, cost_aware 1.9307, diversity_selection 1.7488, dynamic_selection 5.2521, equal_weights 5.0436, exhaustive_selection 1.5507, forward_selection 1.4229, learned_weights 4.4549, stacking 5.5475, threshold 3.2235, top_k 1.7304 | 22249472 | – |
| 8 | – | – | 182.7822 | 2.5485 | – | – | – |
| 9 | – | – | 0.0584 | 2.0987 | – | 4071424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
