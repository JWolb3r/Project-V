# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62975 | 0.84706 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64531 | 0.85536 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64531 | 0.85536 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57761 | 0.88068 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66404 | 0.85868 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.53914 | 0.88289 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66168 | 0.85945 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.57980 | 0.81323 |
| 7 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60395 | 0.81300 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64458 | 0.86398 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64458 | 0.86398 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.60225 | 0.88289 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65844 | 0.86852 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.58202 | 0.88389 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.66732 | 0.86354 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.62975 | 0.84706 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.56816 | 0.87858 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.64816 | 0.86431 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.55075 | 0.88157 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65437 | 0.85525 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.01860 | +0.00918 |
| 4 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 4 | best_party | 1 | paired | -0.01162 | +0.01106 |
| 4 | cost_aware | 1 | paired | -0.01162 | +0.01106 |
| 4 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 4 | dynamic_selection | 1 | paired | -0.07932 | +0.03638 |
| 4 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 4 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 4 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 4 | learned_weights | 1 | paired | +0.00712 | +0.01438 |
| 4 | stacking | 1 | paired | -0.11779 | +0.03859 |
| 4 | threshold | 1 | paired | +0.00475 | +0.01515 |
| 4 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 6 | – | 1 | paired | -0.07713 | -0.03107 |
| 7 | – | 5 | paired | -0.05883 | -0.03528 |
| 8 | backward_elimination | 5 | paired | +0.00454 | +0.01526 |
| 8 | best_party | 5 | paired | -0.01820 | +0.01570 |
| 8 | cost_aware | 5 | paired | -0.01820 | +0.01570 |
| 8 | diversity_selection | 5 | paired | +0.00454 | +0.01526 |
| 8 | dynamic_selection | 5 | paired | -0.06053 | +0.03461 |
| 8 | equal_weights | 5 | paired | +0.00454 | +0.01526 |
| 8 | exhaustive_selection | 5 | paired | +0.00454 | +0.01526 |
| 8 | forward_selection | 5 | paired | +0.00454 | +0.01526 |
| 8 | learned_weights | 5 | paired | -0.00434 | +0.02024 |
| 8 | stacking | 5 | paired | -0.08076 | +0.03561 |
| 8 | threshold | 5 | paired | +0.00454 | +0.01526 |
| 8 | top_k | 5 | paired | +0.00454 | +0.01526 |
| 9 | backward_elimination | 3 | paired | +0.00602 | +0.01736 |
| 9 | best_party | 3 | paired | -0.01860 | +0.00918 |
| 9 | cost_aware | 3 | paired | +0.00602 | +0.01736 |
| 9 | diversity_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | dynamic_selection | 3 | paired | -0.08019 | +0.04069 |
| 9 | equal_weights | 3 | paired | +0.00602 | +0.01736 |
| 9 | exhaustive_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | forward_selection | 3 | paired | +0.00602 | +0.01736 |
| 9 | learned_weights | 3 | paired | -0.00019 | +0.02643 |
| 9 | stacking | 3 | paired | -0.09760 | +0.04368 |
| 9 | threshold | 3 | paired | +0.00602 | +0.01736 |
| 9 | top_k | 3 | paired | +0.00602 | +0.01736 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07335 | +0.03723 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05152 | -0.01906 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00086 | +0.02035 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09872 | +0.03929 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00793 | +0.01471 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01614 | +0.01198 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2812 | 0.0921 | – | – | – |
| 2 | – | – | 0.0199 | 0.0521 | – | 159744 | – |
| 3 | – | – | 0.2441 | 0.1088 | – | – | – |
| 4 | – | – | 0.1522 | – | backward_elimination 0.1257, best_party 0.0619, cost_aware 0.0527, diversity_selection 0.1157, dynamic_selection 0.1263, equal_weights 0.1152, exhaustive_selection 0.1024, forward_selection 0.1293, learned_weights 0.1161, stacking 0.1148, threshold 0.1108, top_k 0.1188 | 6111232 | – |
| 5 | – | – | 0.1957 | 0.0824 | – | – | – |
| 6 | – | – | 0.0210 | 0.0569 | – | 1024000 | – |
| 7 | – | – | 0.0241 | 0.0678 | – | 962560 | – |
| 8 | – | – | 0.1600 | – | backward_elimination 0.0948, best_party 0.0595, cost_aware 0.0481, diversity_selection 0.0882, dynamic_selection 0.0972, equal_weights 0.0971, exhaustive_selection 0.1049, forward_selection 0.1184, learned_weights 0.1211, stacking 0.0861, threshold 0.1084, top_k 0.1104 | 6856704 | – |
| 9 | – | – | 0.1705 | – | backward_elimination 0.1091, best_party 0.0707, cost_aware 0.1176, diversity_selection 0.0945, dynamic_selection 0.1203, equal_weights 0.1165, exhaustive_selection 0.1353, forward_selection 0.0709, learned_weights 0.1164, stacking 0.0787, threshold 0.1107, top_k 0.0896 | 5459968 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
