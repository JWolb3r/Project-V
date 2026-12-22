# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47078 | 0.88289 |
| 2 | bank-marketing | random_forest | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50059 | 0.88599 |
| 2 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 2 | bank-marketing | random_forest | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56459 | 0.89019 |
| 2 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61693 | 0.89229 |
| 2 | bank-marketing | random_forest | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.59561 | 0.89163 |
| 2 | bank-marketing | random_forest | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60881 | 0.89030 |
| 3 | bank-marketing | random_forest | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52284 | 0.88112 |
| 4 | bank-marketing | random_forest | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | random_forest | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 4 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 4 | bank-marketing | random_forest | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56445 | 0.89141 |
| 4 | bank-marketing | random_forest | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60387 | 0.89108 |
| 4 | bank-marketing | random_forest | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58540 | 0.89362 |
| 4 | bank-marketing | random_forest | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61252 | 0.89207 |
| 5 | bank-marketing | random_forest | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46991 | 0.88311 |
| 5 | bank-marketing | random_forest | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47184 | 0.88334 |
| 5 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56402 | 0.89097 |
| 5 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61114 | 0.89008 |
| 5 | bank-marketing | random_forest | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 5 | bank-marketing | random_forest | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 6 | bank-marketing | random_forest | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50534 | 0.88123 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60922 | 0.89152 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.00092 | -0.00188 |
| 2 | best_party | 1 | paired | +0.00092 | -0.00188 |
| 2 | cost_aware | 1 | paired | +0.00092 | -0.00188 |
| 2 | diversity_selection | 1 | paired | +0.00092 | -0.00188 |
| 2 | dynamic_selection | 1 | paired | -0.13711 | -0.00929 |
| 2 | equal_weights | 1 | paired | -0.10730 | -0.00619 |
| 2 | exhaustive_selection | 1 | paired | +0.00092 | -0.00188 |
| 2 | forward_selection | 1 | paired | +0.00092 | -0.00188 |
| 2 | learned_weights | 1 | paired | -0.04330 | -0.00199 |
| 2 | stacking | 1 | paired | +0.00904 | +0.00011 |
| 2 | threshold | 1 | paired | -0.01228 | -0.00055 |
| 2 | top_k | 1 | paired | +0.00092 | -0.00188 |
| 3 | – | 9 | paired | -0.09702 | -0.01349 |
| 4 | backward_elimination | 9 | paired | -0.00734 | -0.00254 |
| 4 | best_party | 9 | paired | -0.00734 | -0.00254 |
| 4 | cost_aware | 9 | paired | -0.00734 | -0.00254 |
| 4 | diversity_selection | 9 | paired | -0.00734 | -0.00254 |
| 4 | dynamic_selection | 9 | paired | -0.15093 | -0.01161 |
| 4 | equal_weights | 9 | paired | -0.14995 | -0.01150 |
| 4 | exhaustive_selection | 9 | paired | -0.00734 | -0.00254 |
| 4 | forward_selection | 9 | paired | -0.00734 | -0.00254 |
| 4 | learned_weights | 9 | paired | -0.05541 | -0.00321 |
| 4 | stacking | 9 | paired | -0.01599 | -0.00354 |
| 4 | threshold | 9 | paired | -0.03446 | -0.00100 |
| 4 | top_k | 9 | paired | -0.00734 | -0.00254 |
| 5 | backward_elimination | 7 | paired | +0.00873 | +0.00100 |
| 5 | best_party | 7 | paired | +0.00873 | +0.00100 |
| 5 | cost_aware | 7 | paired | +0.00873 | +0.00100 |
| 5 | diversity_selection | 7 | paired | +0.00873 | +0.00100 |
| 5 | dynamic_selection | 7 | paired | -0.13058 | -0.00741 |
| 5 | equal_weights | 7 | paired | -0.12865 | -0.00719 |
| 5 | exhaustive_selection | 7 | paired | +0.00873 | +0.00100 |
| 5 | forward_selection | 7 | paired | +0.00873 | +0.00100 |
| 5 | learned_weights | 7 | paired | -0.03647 | +0.00044 |
| 5 | stacking | 7 | paired | +0.01065 | -0.00044 |
| 5 | threshold | 7 | paired | +0.00873 | +0.00100 |
| 5 | top_k | 7 | paired | +0.00873 | +0.00100 |
| 6 | – | 1 | paired | -0.10255 | -0.01095 |
| 8 | – | 7 | paired | +0.00873 | +0.00100 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06361 | -0.00781 |
| random_forest | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01267 | -0.00018 |
| random_forest | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13954 | -0.00944 |
| random_forest | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00123 | -0.00129 |
| random_forest | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12863 | -0.00829 |
| random_forest | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04506 | -0.00159 |
| random_forest | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |
| random_forest | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00077 | -0.00114 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9880 | 0.0611 | – | – | – |
| 2 | – | – | 2.5670 | – | backward_elimination 0.0520, best_party 0.0574, cost_aware 0.0535, diversity_selection 0.0526, dynamic_selection 0.2372, equal_weights 0.2366, exhaustive_selection 0.0510, forward_selection 0.0520, learned_weights 0.2314, stacking 0.2393, threshold 0.0855, top_k 0.0531 | – | – |
| 3 | – | – | 0.0116 | 0.0420 | – | – | – |
| 4 | – | – | 2.5278 | – | backward_elimination 0.0362, best_party 0.0349, cost_aware 0.0352, diversity_selection 0.0352, dynamic_selection 0.2289, equal_weights 0.2256, exhaustive_selection 0.0359, forward_selection 0.0496, learned_weights 0.2247, stacking 0.2319, threshold 0.0899, top_k 0.0363 | – | – |
| 5 | – | – | 2.6722 | – | backward_elimination 0.0459, best_party 0.0454, cost_aware 0.0457, diversity_selection 0.0449, dynamic_selection 0.2372, equal_weights 0.2363, exhaustive_selection 0.0464, forward_selection 0.0450, learned_weights 0.2403, stacking 0.2395, threshold 0.0433, top_k 0.0440 | – | – |
| 6 | – | – | 0.0193 | 0.0552 | – | – | – |
| 7 | – | – | 1.0379 | 0.0642 | – | – | – |
| 8 | – | – | 0.0156 | 0.0506 | – | – | – |
| 9 | – | – | 1.0357 | 0.0622 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
