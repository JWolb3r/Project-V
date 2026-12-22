# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | random_forest | 123 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57456 | 0.76430 |
| 1 | forest-cover-type | random_forest | 123 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.48854 | 0.74397 |
| 1 | forest-cover-type | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56444 | 0.75183 |
| 1 | forest-cover-type | random_forest | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71399 | 0.78323 |
| 1 | forest-cover-type | random_forest | 123 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 1 | forest-cover-type | random_forest | 123 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.56498 | 0.75162 |
| 2 | forest-cover-type | random_forest | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.43473 | 0.64207 |
| 3 | forest-cover-type | random_forest | 123 | central | identity / 1 | 0.65034 | 0.78514 |
| 4 | forest-cover-type | random_forest | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.37944 | 0.62404 |
| 5 | forest-cover-type | random_forest | 456 | central | identity / 1 | 0.65048 | 0.78245 |
| 6 | forest-cover-type | random_forest | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 7 | forest-cover-type | random_forest | 42 | central | identity / 1 | 0.65262 | 0.77847 |
| 8 | forest-cover-type | random_forest | 42 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.57123 | 0.75693 |
| 8 | forest-cover-type | random_forest | 42 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.44430 | 0.72655 |
| 8 | forest-cover-type | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71679 | 0.77885 |
| 8 | forest-cover-type | random_forest | 42 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 8 | forest-cover-type | random_forest | 42 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.55632 | 0.73808 |
| 9 | forest-cover-type | random_forest | 456 | party_local / backward_elimination | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / best_party | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / cost_aware | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / diversity_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.52839 | 0.75546 |
| 9 | forest-cover-type | random_forest | 456 | party_local / dynamic_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.58244 | 0.76854 |
| 9 | forest-cover-type | random_forest | 456 | party_local / equal_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.46135 | 0.74193 |
| 9 | forest-cover-type | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / forward_selection | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / learned_weights | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54990 | 0.73980 |
| 9 | forest-cover-type | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71747 | 0.78546 |
| 9 | forest-cover-type | random_forest | 456 | party_local / threshold | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |
| 9 | forest-cover-type | random_forest | 456 | party_local / top_k | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.54970 | 0.73897 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 3 | paired | -0.08536 | -0.03353 |
| 1 | best_party | 3 | paired | -0.08536 | -0.03353 |
| 1 | cost_aware | 3 | paired | -0.08536 | -0.03353 |
| 1 | diversity_selection | 3 | paired | -0.08536 | -0.03353 |
| 1 | dynamic_selection | 3 | paired | -0.07578 | -0.02084 |
| 1 | equal_weights | 3 | paired | -0.16180 | -0.04117 |
| 1 | exhaustive_selection | 3 | paired | -0.08536 | -0.03353 |
| 1 | forward_selection | 3 | paired | -0.08536 | -0.03353 |
| 1 | learned_weights | 3 | paired | -0.08589 | -0.03331 |
| 1 | stacking | 3 | paired | +0.06365 | -0.00191 |
| 1 | threshold | 3 | paired | -0.08536 | -0.03353 |
| 1 | top_k | 3 | paired | -0.08536 | -0.03353 |
| 2 | – | 3 | paired | -0.21561 | -0.14308 |
| 4 | – | 7 | paired | -0.27318 | -0.15443 |
| 6 | – | 5 | paired | -0.10078 | -0.04348 |
| 8 | backward_elimination | 7 | paired | -0.09630 | -0.04039 |
| 8 | best_party | 7 | paired | -0.09630 | -0.04039 |
| 8 | cost_aware | 7 | paired | -0.09630 | -0.04039 |
| 8 | diversity_selection | 7 | paired | -0.09630 | -0.04039 |
| 8 | dynamic_selection | 7 | paired | -0.08139 | -0.02153 |
| 8 | equal_weights | 7 | paired | -0.20832 | -0.05192 |
| 8 | exhaustive_selection | 7 | paired | -0.09630 | -0.04039 |
| 8 | forward_selection | 7 | paired | -0.09630 | -0.04039 |
| 8 | learned_weights | 7 | paired | -0.09630 | -0.04039 |
| 8 | stacking | 7 | paired | +0.06417 | +0.00039 |
| 8 | threshold | 7 | paired | -0.09630 | -0.04039 |
| 8 | top_k | 7 | paired | -0.09630 | -0.04039 |
| 9 | backward_elimination | 5 | paired | -0.10078 | -0.04348 |
| 9 | best_party | 5 | paired | -0.10078 | -0.04348 |
| 9 | cost_aware | 5 | paired | -0.10078 | -0.04348 |
| 9 | diversity_selection | 5 | paired | -0.12210 | -0.02699 |
| 9 | dynamic_selection | 5 | paired | -0.06804 | -0.01391 |
| 9 | equal_weights | 5 | paired | -0.18913 | -0.04052 |
| 9 | exhaustive_selection | 5 | paired | -0.10078 | -0.04348 |
| 9 | forward_selection | 5 | paired | -0.10078 | -0.04348 |
| 9 | learned_weights | 5 | paired | -0.10058 | -0.04265 |
| 9 | stacking | 5 | paired | +0.06699 | +0.00301 |
| 9 | threshold | 5 | paired | -0.10078 | -0.04348 |
| 9 | top_k | 5 | paired | -0.10078 | -0.04348 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / best_party | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / top_k | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / threshold | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07507 | -0.01876 |
| random_forest | party_local / learned_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09426 | -0.03878 |
| random_forest | party_local / stacking | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.06494 | +0.00050 |
| random_forest | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19652 | -0.11366 |
| random_forest | party_local / diversity_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.10125 | -0.03363 |
| random_forest | party_local / backward_elimination | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / equal_weights | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.18642 | -0.04454 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / cost_aware | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |
| random_forest | party_local / forward_selection | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09415 | -0.03913 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 55.9283 | – | backward_elimination 1.1960, best_party 1.1489, cost_aware 1.1797, diversity_selection 2.3259, dynamic_selection 4.9237, equal_weights 3.8994, exhaustive_selection 1.4955, forward_selection 1.5171, learned_weights 4.1062, stacking 3.9772, threshold 1.4300, top_k 1.4948 | – | – |
| 2 | – | – | 0.1321 | 0.9557 | – | – | – |
| 3 | – | – | 29.9406 | 1.0896 | – | – | – |
| 4 | – | – | 0.1222 | 1.0498 | – | – | – |
| 5 | – | – | 28.5916 | 1.0816 | – | – | – |
| 6 | – | – | 0.1751 | 1.4409 | – | – | – |
| 7 | – | – | 35.3589 | 1.3357 | – | – | – |
| 8 | – | – | 57.7953 | – | backward_elimination 1.2860, best_party 1.3156, cost_aware 1.2766, diversity_selection 1.2139, dynamic_selection 3.1981, equal_weights 2.9594, exhaustive_selection 1.0555, forward_selection 1.1103, learned_weights 3.0123, stacking 3.0227, threshold 1.0934, top_k 1.0705 | – | – |
| 9 | – | – | 63.3285 | – | backward_elimination 1.1512, best_party 1.0689, cost_aware 1.0461, diversity_selection 1.8889, dynamic_selection 2.7165, equal_weights 2.5370, exhaustive_selection 1.0007, forward_selection 1.0188, learned_weights 2.5063, stacking 2.4850, threshold 1.0063, top_k 0.9859 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
