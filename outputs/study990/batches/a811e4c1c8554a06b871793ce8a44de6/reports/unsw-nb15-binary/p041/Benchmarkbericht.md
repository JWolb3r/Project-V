# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68726 | 0.68811 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24635 | 0.32181 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55251 | 0.55541 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68747 | 0.68833 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55258 | 0.55548 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.28609 | 0.34658 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68160 | 0.68229 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.25050 | 0.32420 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68190 | 0.68259 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52947 | 0.53439 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.41642 | 0.43925 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.30882 | 0.36164 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68336 | 0.68410 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.24919 | 0.32340 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53910 | 0.54313 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.68425 | 0.68501 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.53917 | 0.54320 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.06914 | -0.06632 |
| 2 | best_party | 8 | paired | -0.06914 | -0.06632 |
| 2 | cost_aware | 8 | paired | -0.06914 | -0.06632 |
| 2 | diversity_selection | 8 | paired | -0.06914 | -0.06632 |
| 2 | dynamic_selection | 8 | paired | +0.06554 | +0.06631 |
| 2 | equal_weights | 8 | paired | -0.37537 | -0.29999 |
| 2 | exhaustive_selection | 8 | paired | -0.06914 | -0.06632 |
| 2 | forward_selection | 8 | paired | -0.06914 | -0.06632 |
| 2 | learned_weights | 8 | paired | -0.06921 | -0.06639 |
| 2 | stacking | 8 | paired | +0.06576 | +0.06653 |
| 2 | threshold | 8 | paired | -0.06914 | -0.06632 |
| 2 | top_k | 8 | paired | -0.06914 | -0.06632 |
| 3 | – | 1 | paired | -0.33597 | -0.27557 |
| 4 | backward_elimination | 9 | paired | -0.09226 | -0.08742 |
| 4 | best_party | 9 | paired | -0.09226 | -0.08742 |
| 4 | cost_aware | 9 | paired | -0.09226 | -0.08742 |
| 4 | diversity_selection | 9 | paired | -0.09226 | -0.08742 |
| 4 | dynamic_selection | 9 | paired | +0.05987 | +0.06047 |
| 4 | equal_weights | 9 | paired | -0.37123 | -0.29762 |
| 4 | exhaustive_selection | 9 | paired | -0.09226 | -0.08742 |
| 4 | forward_selection | 9 | paired | -0.09226 | -0.08742 |
| 4 | learned_weights | 9 | paired | -0.09226 | -0.08742 |
| 4 | stacking | 9 | paired | +0.06016 | +0.06077 |
| 4 | threshold | 9 | paired | -0.09226 | -0.08742 |
| 4 | top_k | 9 | paired | -0.09226 | -0.08742 |
| 5 | – | 9 | paired | -0.20531 | -0.18257 |
| 6 | – | 8 | paired | -0.31289 | -0.26016 |
| 7 | backward_elimination | 1 | paired | -0.08289 | -0.07894 |
| 7 | best_party | 1 | paired | -0.08289 | -0.07894 |
| 7 | cost_aware | 1 | paired | -0.08289 | -0.07894 |
| 7 | diversity_selection | 1 | paired | -0.08289 | -0.07894 |
| 7 | dynamic_selection | 1 | paired | +0.06130 | +0.06196 |
| 7 | equal_weights | 1 | paired | -0.37287 | -0.29874 |
| 7 | exhaustive_selection | 1 | paired | -0.08289 | -0.07894 |
| 7 | forward_selection | 1 | paired | -0.08289 | -0.07894 |
| 7 | learned_weights | 1 | paired | -0.08296 | -0.07901 |
| 7 | stacking | 1 | paired | +0.06219 | +0.06287 |
| 7 | threshold | 1 | paired | -0.08289 | -0.07894 |
| 7 | top_k | 1 | paired | -0.08289 | -0.07894 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06270 | +0.06339 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08148 | -0.07761 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.37316 | -0.29879 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.28473 | -0.23943 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08143 | -0.07756 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06224 | +0.06291 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0634 | 3.1303 | – | – | – |
| 2 | – | – | 0.9225 | – | backward_elimination 1.7781, best_party 1.3369, cost_aware 1.8466, diversity_selection 1.9355, dynamic_selection 5.3900, equal_weights 5.9734, exhaustive_selection 1.8342, forward_selection 1.9679, learned_weights 4.3085, stacking 4.7397, threshold 1.7252, top_k 1.8603 | 24395776 | – |
| 3 | – | – | 0.0346 | 2.1390 | – | 2781184 | – |
| 4 | – | – | 1.0216 | – | backward_elimination 1.7849, best_party 1.5470, cost_aware 1.6300, diversity_selection 1.5203, dynamic_selection 5.5702, equal_weights 5.1387, exhaustive_selection 1.7740, forward_selection 1.6544, learned_weights 5.5469, stacking 5.3312, threshold 1.6679, top_k 1.7062 | 26394624 | – |
| 5 | – | – | 0.0404 | 1.8623 | – | 2793472 | – |
| 6 | – | – | 0.0423 | 1.8814 | – | 3706880 | – |
| 7 | – | – | 0.9480 | – | backward_elimination 1.8789, best_party 1.7073, cost_aware 1.8560, diversity_selection 1.8331, dynamic_selection 4.9098, equal_weights 5.2228, exhaustive_selection 2.0747, forward_selection 1.5534, learned_weights 4.2614, stacking 4.7737, threshold 1.6382, top_k 1.6545 | 24227840 | – |
| 8 | – | – | 0.9581 | 3.5316 | – | – | – |
| 9 | – | – | 1.0576 | 3.5617 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
