# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61935 | 0.88090 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62514 | 0.86575 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61129 | 0.88024 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64272 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64272 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47651 | 0.88345 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55434 | 0.88709 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64272 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64272 | 0.86896 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57244 | 0.88842 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57853 | 0.88665 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.59006 | 0.87725 |
| 3 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64272 | 0.86896 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63399 | 0.87770 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62185 | 0.86244 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64308 | 0.88533 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64308 | 0.88533 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47084 | 0.88311 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53145 | 0.88588 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64308 | 0.88533 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64308 | 0.88533 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53046 | 0.88555 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57920 | 0.88787 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62185 | 0.86244 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63849 | 0.86531 |
| 7 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.55428 | 0.78237 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.56250 | 0.88334 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61935 | 0.88090 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62800 | 0.87095 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62800 | 0.87095 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.47281 | 0.88345 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.53328 | 0.88444 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62800 | 0.87095 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62800 | 0.87095 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57093 | 0.88754 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58617 | 0.88621 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63533 | 0.87847 |
| 8 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63533 | 0.87847 |
| 9 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62185 | 0.86244 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 5 | paired | -0.04343 | +0.03262 |
| 3 | backward_elimination | 4 | paired | -0.02321 | +0.02787 |
| 3 | best_party | 4 | paired | -0.03706 | +0.04235 |
| 3 | cost_aware | 4 | paired | -0.00563 | +0.03107 |
| 3 | diversity_selection | 4 | paired | -0.00563 | +0.03107 |
| 3 | dynamic_selection | 4 | paired | -0.17184 | +0.04556 |
| 3 | equal_weights | 4 | paired | -0.09401 | +0.04921 |
| 3 | exhaustive_selection | 4 | paired | -0.00563 | +0.03107 |
| 3 | forward_selection | 4 | paired | -0.00563 | +0.03107 |
| 3 | learned_weights | 4 | paired | -0.07591 | +0.05054 |
| 3 | stacking | 4 | paired | -0.06982 | +0.04877 |
| 3 | threshold | 4 | paired | -0.05829 | +0.03937 |
| 3 | top_k | 4 | paired | -0.00563 | +0.03107 |
| 6 | backward_elimination | 1 | paired | -0.02293 | +0.03340 |
| 6 | best_party | 1 | paired | -0.03508 | +0.01814 |
| 6 | cost_aware | 1 | paired | -0.01385 | +0.04103 |
| 6 | diversity_selection | 1 | paired | -0.01385 | +0.04103 |
| 6 | dynamic_selection | 1 | paired | -0.18609 | +0.03881 |
| 6 | equal_weights | 1 | paired | -0.12548 | +0.04158 |
| 6 | exhaustive_selection | 1 | paired | -0.01385 | +0.04103 |
| 6 | forward_selection | 1 | paired | -0.01385 | +0.04103 |
| 6 | learned_weights | 1 | paired | -0.12647 | +0.04125 |
| 6 | stacking | 1 | paired | -0.07773 | +0.04357 |
| 6 | threshold | 1 | paired | -0.03508 | +0.01814 |
| 6 | top_k | 1 | paired | -0.01844 | +0.02101 |
| 7 | – | 4 | paired | -0.09407 | -0.05551 |
| 8 | backward_elimination | 5 | paired | -0.10028 | +0.03505 |
| 8 | best_party | 5 | paired | -0.04343 | +0.03262 |
| 8 | cost_aware | 5 | paired | -0.03478 | +0.02267 |
| 8 | diversity_selection | 5 | paired | -0.03478 | +0.02267 |
| 8 | dynamic_selection | 5 | paired | -0.18997 | +0.03517 |
| 8 | equal_weights | 5 | paired | -0.12950 | +0.03616 |
| 8 | exhaustive_selection | 5 | paired | -0.03478 | +0.02267 |
| 8 | forward_selection | 5 | paired | -0.03478 | +0.02267 |
| 8 | learned_weights | 5 | paired | -0.09185 | +0.03926 |
| 8 | stacking | 5 | paired | -0.07661 | +0.03793 |
| 8 | threshold | 5 | paired | -0.02745 | +0.03019 |
| 8 | top_k | 5 | paired | -0.02745 | +0.03019 |
| 9 | – | 1 | paired | -0.03508 | +0.01814 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01809 | +0.03159 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.03852 | +0.03104 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04027 | +0.02923 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09808 | +0.04368 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01809 | +0.03159 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01809 | +0.03159 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07472 | +0.04342 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11633 | +0.04232 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05753 | -0.00159 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.04881 | +0.03211 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.18263 | +0.03985 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01717 | +0.02742 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.01809 | +0.03159 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6481 | 0.1176 | – | – | – |
| 2 | – | – | 0.0252 | 0.0943 | – | 1523712 | – |
| 3 | – | – | 0.4865 | – | backward_elimination 0.0668, best_party 0.0285, cost_aware 0.0857, diversity_selection 0.1168, dynamic_selection 0.1841, equal_weights 0.2162, exhaustive_selection 0.0804, forward_selection 0.0716, learned_weights 0.2091, stacking 0.2296, threshold 0.1187, top_k 0.1075 | 5660672 | – |
| 4 | – | – | 0.3194 | 0.1014 | – | – | – |
| 5 | – | – | 0.2863 | 0.0897 | – | – | – |
| 6 | – | – | 0.5239 | – | backward_elimination 0.0692, best_party 0.0329, cost_aware 0.0629, diversity_selection 0.0641, dynamic_selection 0.1628, equal_weights 0.1862, exhaustive_selection 0.0596, forward_selection 0.0868, learned_weights 0.1699, stacking 0.1857, threshold 0.0364, top_k 0.0721 | 5795840 | – |
| 7 | – | – | 0.0273 | 0.0596 | – | 98304 | – |
| 8 | – | – | 0.6856 | – | backward_elimination 0.1303, best_party 0.0410, cost_aware 0.1010, diversity_selection 0.0919, dynamic_selection 0.1752, equal_weights 0.1271, exhaustive_selection 0.1124, forward_selection 0.0763, learned_weights 0.1536, stacking 0.2234, threshold 0.0568, top_k 0.0678 | 6701056 | – |
| 9 | – | – | 0.0191 | 0.0640 | – | 430080 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
