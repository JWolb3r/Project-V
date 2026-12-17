# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24869 | 0.32340 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63538 | 0.63538 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24404 | 0.32058 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70013 | 0.70142 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54848 | 0.55174 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28077 | 0.34347 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62616 | 0.62620 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24226 | 0.31949 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69496 | 0.69607 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53524 | 0.53962 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.28423 | 0.34570 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64599 | 0.64603 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.24254 | 0.31966 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54516 | 0.54867 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70110 | 0.70243 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.54517 | 0.54869 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 8 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26530 | 0.33367 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.37337 | -0.29874 |
| 2 | best_party | 1 | paired | -0.07358 | -0.07041 |
| 2 | cost_aware | 1 | paired | -0.07358 | -0.07041 |
| 2 | diversity_selection | 1 | paired | -0.07358 | -0.07041 |
| 2 | dynamic_selection | 1 | paired | +0.01332 | +0.01324 |
| 2 | equal_weights | 1 | paired | -0.37802 | -0.30157 |
| 2 | exhaustive_selection | 1 | paired | -0.07358 | -0.07041 |
| 2 | forward_selection | 1 | paired | -0.07358 | -0.07041 |
| 2 | learned_weights | 1 | paired | -0.07358 | -0.07041 |
| 2 | stacking | 1 | paired | +0.07806 | +0.07927 |
| 2 | threshold | 1 | paired | -0.07358 | -0.07041 |
| 2 | top_k | 1 | paired | -0.07358 | -0.07041 |
| 3 | – | 1 | paired | -0.34129 | -0.27867 |
| 4 | backward_elimination | 7 | paired | -0.08648 | -0.08218 |
| 4 | best_party | 7 | paired | -0.08648 | -0.08218 |
| 4 | cost_aware | 7 | paired | -0.08648 | -0.08218 |
| 4 | diversity_selection | 7 | paired | -0.08648 | -0.08218 |
| 4 | dynamic_selection | 7 | paired | +0.00444 | +0.00440 |
| 4 | equal_weights | 7 | paired | -0.37946 | -0.30231 |
| 4 | exhaustive_selection | 7 | paired | -0.08648 | -0.08218 |
| 4 | forward_selection | 7 | paired | -0.08648 | -0.08218 |
| 4 | learned_weights | 7 | paired | -0.08648 | -0.08218 |
| 4 | stacking | 7 | paired | +0.07325 | +0.07427 |
| 4 | threshold | 7 | paired | -0.08648 | -0.08218 |
| 4 | top_k | 7 | paired | -0.08648 | -0.08218 |
| 5 | – | 7 | paired | -0.08648 | -0.08218 |
| 6 | backward_elimination | 8 | paired | -0.33751 | -0.27612 |
| 6 | best_party | 8 | paired | -0.07656 | -0.07313 |
| 6 | cost_aware | 8 | paired | -0.07656 | -0.07313 |
| 6 | diversity_selection | 8 | paired | -0.07656 | -0.07313 |
| 6 | dynamic_selection | 8 | paired | +0.02426 | +0.02421 |
| 6 | equal_weights | 8 | paired | -0.37919 | -0.30215 |
| 6 | exhaustive_selection | 8 | paired | -0.07656 | -0.07313 |
| 6 | forward_selection | 8 | paired | -0.07656 | -0.07313 |
| 6 | learned_weights | 8 | paired | -0.07657 | -0.07314 |
| 6 | stacking | 8 | paired | +0.07937 | +0.08061 |
| 6 | threshold | 8 | paired | -0.07656 | -0.07313 |
| 6 | top_k | 8 | paired | -0.07656 | -0.07313 |
| 9 | – | 8 | paired | -0.35644 | -0.28815 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26579 | -0.21901 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.07689 | +0.07805 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07887 | -0.07524 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37889 | -0.30201 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.26140 | -0.21633 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01401 | +0.01395 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07888 | -0.07524 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0895 | 2.9124 | – | – | – |
| 2 | – | – | 1.3858 | – | backward_elimination 3.9609, best_party 1.7715, cost_aware 1.3282, diversity_selection 1.3379, dynamic_selection 7.3791, equal_weights 6.9293, exhaustive_selection 1.2382, forward_selection 1.5157, learned_weights 7.4186, stacking 7.2594, threshold 1.2725, top_k 1.1852 | 26914816 | – |
| 3 | – | – | 0.0659 | 2.1396 | – | 5615616 | – |
| 4 | – | – | 1.6526 | – | backward_elimination 1.3510, best_party 1.5899, cost_aware 1.3209, diversity_selection 1.3823, dynamic_selection 6.4752, equal_weights 5.9634, exhaustive_selection 1.4162, forward_selection 1.1935, learned_weights 7.0470, stacking 6.6484, threshold 1.5401, top_k 1.3256 | 24010752 | – |
| 5 | – | – | 0.0511 | 1.7362 | – | 4407296 | – |
| 6 | – | – | 1.6473 | – | backward_elimination 1.2803, best_party 1.4627, cost_aware 1.7341, diversity_selection 1.5190, dynamic_selection 7.4184, equal_weights 7.3055, exhaustive_selection 1.4917, forward_selection 1.6541, learned_weights 6.1367, stacking 6.5473, threshold 1.5414, top_k 1.2804 | 25698304 | – |
| 7 | – | – | 1.2366 | 3.3887 | – | – | – |
| 8 | – | – | 0.8768 | 2.9556 | – | – | – |
| 9 | – | – | 0.0423 | 1.7290 | – | 3223552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
