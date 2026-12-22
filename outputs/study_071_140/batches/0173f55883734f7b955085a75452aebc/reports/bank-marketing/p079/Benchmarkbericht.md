# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46991 | 0.88311 |
| 1 | bank-marketing | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48035 | 0.88400 |
| 1 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57443 | 0.88975 |
| 1 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62434 | 0.89108 |
| 1 | bank-marketing | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 1 | bank-marketing | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 2 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48770 | 0.88444 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.54574 | 0.88997 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89351 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.62430 | 0.89373 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60637 | 0.89362 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 4 | bank-marketing | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 5 | bank-marketing | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61336 | 0.89318 |
| 6 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 7 | bank-marketing | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46987 | 0.88300 |
| 8 | bank-marketing | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47949 | 0.88411 |
| 8 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58359 | 0.89030 |
| 8 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.61636 | 0.88897 |
| 8 | bank-marketing | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 8 | bank-marketing | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60416 | 0.89041 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 2 | paired | +0.00053 | -0.00088 |
| 1 | best_party | 2 | paired | +0.00053 | -0.00088 |
| 1 | cost_aware | 2 | paired | +0.00053 | -0.00088 |
| 1 | diversity_selection | 2 | paired | +0.00053 | -0.00088 |
| 1 | dynamic_selection | 2 | paired | -0.13798 | -0.00907 |
| 1 | equal_weights | 2 | paired | -0.12754 | -0.00818 |
| 1 | exhaustive_selection | 2 | paired | +0.00053 | -0.00088 |
| 1 | forward_selection | 2 | paired | +0.00053 | -0.00088 |
| 1 | learned_weights | 2 | paired | -0.03346 | -0.00243 |
| 1 | stacking | 2 | paired | +0.01645 | -0.00111 |
| 1 | threshold | 2 | paired | +0.00053 | -0.00088 |
| 1 | top_k | 2 | paired | +0.00053 | -0.00088 |
| 3 | backward_elimination | 9 | paired | -0.00650 | -0.00144 |
| 3 | best_party | 9 | paired | -0.00650 | -0.00144 |
| 3 | cost_aware | 9 | paired | -0.00650 | -0.00144 |
| 3 | diversity_selection | 9 | paired | -0.00650 | -0.00144 |
| 3 | dynamic_selection | 9 | paired | -0.13216 | -0.01017 |
| 3 | equal_weights | 9 | paired | -0.07412 | -0.00464 |
| 3 | exhaustive_selection | 9 | paired | -0.00650 | -0.00144 |
| 3 | forward_selection | 9 | paired | -0.00650 | -0.00144 |
| 3 | learned_weights | 9 | paired | -0.01144 | -0.00111 |
| 3 | stacking | 9 | paired | +0.00444 | -0.00088 |
| 3 | threshold | 9 | paired | -0.01349 | -0.00100 |
| 3 | top_k | 9 | paired | -0.00650 | -0.00144 |
| 4 | – | 2 | paired | +0.00053 | -0.00088 |
| 5 | – | 9 | paired | -0.00650 | -0.00144 |
| 7 | – | 6 | paired | +0.00368 | -0.00011 |
| 8 | backward_elimination | 6 | paired | +0.00368 | -0.00011 |
| 8 | best_party | 6 | paired | +0.00368 | -0.00011 |
| 8 | cost_aware | 6 | paired | +0.00368 | -0.00011 |
| 8 | diversity_selection | 6 | paired | +0.00368 | -0.00011 |
| 8 | dynamic_selection | 6 | paired | -0.13062 | -0.00752 |
| 8 | equal_weights | 6 | paired | -0.12100 | -0.00641 |
| 8 | exhaustive_selection | 6 | paired | +0.00368 | -0.00011 |
| 8 | forward_selection | 6 | paired | +0.00368 | -0.00011 |
| 8 | learned_weights | 6 | paired | -0.01690 | -0.00022 |
| 8 | stacking | 6 | paired | +0.01587 | -0.00155 |
| 8 | threshold | 6 | paired | +0.00368 | -0.00011 |
| 8 | top_k | 6 | paired | +0.00368 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00309 | -0.00066 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.01225 | -0.00118 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10755 | -0.00641 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.13359 | -0.00892 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02060 | -0.00125 |
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00076 | -0.00081 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9010 | – | backward_elimination 0.0571, best_party 0.0568, cost_aware 0.0565, diversity_selection 0.0565, dynamic_selection 0.1606, equal_weights 0.1581, exhaustive_selection 0.0555, forward_selection 0.0555, learned_weights 0.1623, stacking 0.1601, threshold 0.0565, top_k 0.0570 | – | – |
| 2 | – | – | 0.9927 | 0.0607 | – | – | – |
| 3 | – | – | 1.9035 | – | backward_elimination 0.0602, best_party 0.0617, cost_aware 0.0598, diversity_selection 0.0586, dynamic_selection 0.1477, equal_weights 0.1459, exhaustive_selection 0.0619, forward_selection 0.0613, learned_weights 0.1608, stacking 0.1447, threshold 0.1044, top_k 0.0595 | – | – |
| 4 | – | – | 0.0207 | 0.0591 | – | – | – |
| 5 | – | – | 0.0231 | 0.0646 | – | – | – |
| 6 | – | – | 1.0304 | 0.0626 | – | – | – |
| 7 | – | – | 0.0248 | 0.0680 | – | – | – |
| 8 | – | – | 1.9440 | – | backward_elimination 0.0657, best_party 0.0636, cost_aware 0.0636, diversity_selection 0.0635, dynamic_selection 0.1585, equal_weights 0.1532, exhaustive_selection 0.0665, forward_selection 0.0673, learned_weights 0.1558, stacking 0.1541, threshold 0.0638, top_k 0.0651 | – | – |
| 9 | – | – | 1.0574 | 0.0611 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
