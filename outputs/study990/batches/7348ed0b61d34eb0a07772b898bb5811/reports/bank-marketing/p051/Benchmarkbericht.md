# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.52407 | 0.87084 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62163 | 0.86022 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60147 | 0.83789 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46984 | 0.88289 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53685 | 0.88533 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56609 | 0.88709 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55944 | 0.88687 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58281 | 0.88090 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.64753 | 0.87471 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55783 | 0.88444 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62163 | 0.86022 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63483 | 0.86542 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63483 | 0.86542 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47074 | 0.88278 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51700 | 0.88245 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63483 | 0.86542 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63483 | 0.86542 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.53916 | 0.88378 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.56344 | 0.88433 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62163 | 0.86022 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63483 | 0.86542 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.58338 | 0.84485 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63322 | 0.87250 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62448 | 0.89119 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63134 | 0.88709 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63134 | 0.88709 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46984 | 0.88289 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51627 | 0.88488 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63134 | 0.88709 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63134 | 0.88709 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.57876 | 0.88975 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.60244 | 0.88986 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62448 | 0.89119 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63118 | 0.86531 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.12428 | +0.03295 |
| 3 | – | 5 | paired | -0.04115 | +0.01194 |
| 6 | backward_elimination | 1 | paired | -0.00940 | +0.03041 |
| 6 | best_party | 1 | paired | -0.05546 | -0.00641 |
| 6 | cost_aware | 1 | paired | -0.00940 | +0.03041 |
| 6 | diversity_selection | 1 | paired | -0.00940 | +0.03041 |
| 6 | dynamic_selection | 1 | paired | -0.18709 | +0.03859 |
| 6 | equal_weights | 1 | paired | -0.12008 | +0.04103 |
| 6 | exhaustive_selection | 1 | paired | -0.00940 | +0.03041 |
| 6 | forward_selection | 1 | paired | -0.00940 | +0.03041 |
| 6 | learned_weights | 1 | paired | -0.09083 | +0.04280 |
| 6 | stacking | 1 | paired | -0.09749 | +0.04257 |
| 6 | threshold | 1 | paired | -0.07412 | +0.03660 |
| 6 | top_k | 1 | paired | -0.00940 | +0.03041 |
| 7 | backward_elimination | 5 | paired | -0.10495 | +0.03616 |
| 7 | best_party | 5 | paired | -0.04115 | +0.01194 |
| 7 | cost_aware | 5 | paired | -0.02795 | +0.01714 |
| 7 | diversity_selection | 5 | paired | -0.02795 | +0.01714 |
| 7 | dynamic_selection | 5 | paired | -0.19204 | +0.03450 |
| 7 | equal_weights | 5 | paired | -0.14578 | +0.03417 |
| 7 | exhaustive_selection | 5 | paired | -0.02795 | +0.01714 |
| 7 | forward_selection | 5 | paired | -0.02795 | +0.01714 |
| 7 | learned_weights | 5 | paired | -0.12362 | +0.03550 |
| 7 | stacking | 5 | paired | -0.09934 | +0.03605 |
| 7 | threshold | 5 | paired | -0.04115 | +0.01194 |
| 7 | top_k | 5 | paired | -0.02795 | +0.01714 |
| 8 | – | 1 | paired | -0.07355 | +0.00055 |
| 9 | backward_elimination | 4 | paired | -0.01513 | +0.03461 |
| 9 | best_party | 4 | paired | -0.02387 | +0.05330 |
| 9 | cost_aware | 4 | paired | -0.01701 | +0.04921 |
| 9 | diversity_selection | 4 | paired | -0.01701 | +0.04921 |
| 9 | dynamic_selection | 4 | paired | -0.17851 | +0.04501 |
| 9 | equal_weights | 4 | paired | -0.13208 | +0.04700 |
| 9 | exhaustive_selection | 4 | paired | -0.01701 | +0.04921 |
| 9 | forward_selection | 4 | paired | -0.01701 | +0.04921 |
| 9 | learned_weights | 4 | paired | -0.06959 | +0.05186 |
| 9 | stacking | 4 | paired | -0.04591 | +0.05197 |
| 9 | threshold | 4 | paired | -0.02387 | +0.05330 |
| 9 | top_k | 4 | paired | -0.01717 | +0.02742 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08092 | +0.04353 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04316 | +0.03373 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04638 | +0.03395 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | +0.03225 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18588 | +0.03937 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | +0.03225 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01817 | +0.02499 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | +0.03225 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09468 | +0.04339 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07966 | +0.01515 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04016 | +0.01961 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01812 | +0.03225 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13265 | +0.04073 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2682 | 0.1436 | – | – | – |
| 2 | – | – | 0.0200 | 0.0384 | – | 1556480 | – |
| 3 | – | – | 0.0218 | 0.0457 | – | 16384 | – |
| 4 | – | – | 0.2524 | 0.0777 | – | – | – |
| 5 | – | – | 0.3118 | 0.1392 | – | – | – |
| 6 | – | – | 0.4146 | – | backward_elimination 0.1846, best_party 0.0705, cost_aware 0.0847, diversity_selection 0.1376, dynamic_selection 0.1860, equal_weights 0.5898, exhaustive_selection 0.1265, forward_selection 0.1112, learned_weights 0.3778, stacking 0.2971, threshold 0.2442, top_k 0.1998 | 5492736 | – |
| 7 | – | – | 0.8172 | – | backward_elimination 0.2270, best_party 0.0472, cost_aware 0.1065, diversity_selection 0.1180, dynamic_selection 0.3008, equal_weights 0.3076, exhaustive_selection 0.1133, forward_selection 0.1230, learned_weights 0.3453, stacking 0.2102, threshold 0.0376, top_k 0.0776 | 6639616 | – |
| 8 | – | – | 0.0250 | 0.0378 | – | 163840 | – |
| 9 | – | – | 0.5046 | – | backward_elimination 0.1337, best_party 0.0551, cost_aware 0.0840, diversity_selection 0.0848, dynamic_selection 0.2119, equal_weights 0.1675, exhaustive_selection 0.0978, forward_selection 0.0902, learned_weights 0.2272, stacking 0.1931, threshold 0.0373, top_k 0.0966 | 5607424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
