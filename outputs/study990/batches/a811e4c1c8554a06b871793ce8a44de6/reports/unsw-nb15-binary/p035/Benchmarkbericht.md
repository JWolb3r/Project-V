# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66942 | 0.66978 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24486 | 0.32107 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61098 | 0.61123 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66959 | 0.66996 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 1 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61104 | 0.61129 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40646 | 0.43186 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66959 | 0.66996 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24474 | 0.32100 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66991 | 0.67028 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62562 | 0.62567 |
| 6 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31397 | 0.36527 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66121 | 0.66142 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.24474 | 0.32100 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54649 | 0.54991 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66679 | 0.66710 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54719 | 0.55054 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | -0.01102 | -0.01085 |
| 1 | best_party | 2 | paired | -0.01102 | -0.01085 |
| 1 | cost_aware | 2 | paired | -0.01102 | -0.01085 |
| 1 | diversity_selection | 2 | paired | -0.01102 | -0.01085 |
| 1 | dynamic_selection | 2 | paired | +0.04736 | +0.04764 |
| 1 | equal_weights | 2 | paired | -0.37720 | -0.30107 |
| 1 | exhaustive_selection | 2 | paired | -0.01102 | -0.01085 |
| 1 | forward_selection | 2 | paired | -0.01102 | -0.01085 |
| 1 | learned_weights | 2 | paired | -0.01108 | -0.01091 |
| 1 | stacking | 2 | paired | +0.04753 | +0.04782 |
| 1 | threshold | 2 | paired | -0.01102 | -0.01085 |
| 1 | top_k | 2 | paired | -0.01102 | -0.01085 |
| 3 | – | 2 | paired | -0.01102 | -0.01085 |
| 4 | – | 8 | paired | -0.21526 | -0.18994 |
| 5 | backward_elimination | 9 | paired | +0.00389 | +0.00385 |
| 5 | best_party | 9 | paired | +0.00389 | +0.00385 |
| 5 | cost_aware | 9 | paired | +0.00389 | +0.00385 |
| 5 | diversity_selection | 9 | paired | +0.00389 | +0.00385 |
| 5 | dynamic_selection | 9 | paired | +0.04786 | +0.04814 |
| 5 | equal_weights | 9 | paired | -0.37699 | -0.30082 |
| 5 | exhaustive_selection | 9 | paired | +0.00389 | +0.00385 |
| 5 | forward_selection | 9 | paired | +0.00389 | +0.00385 |
| 5 | learned_weights | 9 | paired | +0.00389 | +0.00385 |
| 5 | stacking | 9 | paired | +0.04818 | +0.04847 |
| 5 | threshold | 9 | paired | +0.00389 | +0.00385 |
| 5 | top_k | 9 | paired | +0.00389 | +0.00385 |
| 6 | – | 9 | paired | -0.30776 | -0.25655 |
| 7 | backward_elimination | 8 | paired | -0.07453 | -0.07126 |
| 7 | best_party | 8 | paired | -0.07453 | -0.07126 |
| 7 | cost_aware | 8 | paired | -0.07453 | -0.07126 |
| 7 | diversity_selection | 8 | paired | -0.07453 | -0.07126 |
| 7 | dynamic_selection | 8 | paired | +0.03950 | +0.03962 |
| 7 | equal_weights | 8 | paired | -0.37698 | -0.30080 |
| 7 | exhaustive_selection | 8 | paired | -0.07453 | -0.07126 |
| 7 | forward_selection | 8 | paired | -0.07453 | -0.07126 |
| 7 | learned_weights | 8 | paired | -0.07522 | -0.07189 |
| 7 | stacking | 8 | paired | +0.04508 | +0.04530 |
| 7 | threshold | 8 | paired | -0.07453 | -0.07126 |
| 7 | top_k | 8 | paired | -0.07453 | -0.07126 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04693 | +0.04719 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04490 | +0.04513 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02747 | -0.02632 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.17801 | -0.15245 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02722 | -0.02609 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.37706 | -0.30090 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9119 | – | backward_elimination 2.0497, best_party 2.5260, cost_aware 1.8934, diversity_selection 2.1676, dynamic_selection 3.4945, equal_weights 3.5617, exhaustive_selection 2.3227, forward_selection 2.0807, learned_weights 3.5340, stacking 4.5956, threshold 1.7983, top_k 2.3044 | 22904832 | – |
| 2 | – | – | 0.9863 | 2.9961 | – | – | – |
| 3 | – | – | 0.0467 | 2.2686 | – | 4255744 | – |
| 4 | – | – | 0.0475 | 2.2516 | – | 4030464 | – |
| 5 | – | – | 0.6947 | – | backward_elimination 1.9207, best_party 1.5147, cost_aware 2.0241, diversity_selection 1.4480, dynamic_selection 3.5896, equal_weights 4.2369, exhaustive_selection 1.9743, forward_selection 1.9223, learned_weights 3.9291, stacking 4.3738, threshold 2.6379, top_k 1.9740 | 25108480 | – |
| 6 | – | – | 0.0514 | 2.5130 | – | 3256320 | – |
| 7 | – | – | 0.9189 | – | backward_elimination 2.4877, best_party 2.0881, cost_aware 1.9357, diversity_selection 2.3134, dynamic_selection 3.8119, equal_weights 3.6910, exhaustive_selection 1.9456, forward_selection 2.1015, learned_weights 4.1114, stacking 3.8706, threshold 2.0781, top_k 2.1026 | 24334336 | – |
| 8 | – | – | 0.9671 | 3.1346 | – | – | – |
| 9 | – | – | 0.9294 | 2.7559 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
