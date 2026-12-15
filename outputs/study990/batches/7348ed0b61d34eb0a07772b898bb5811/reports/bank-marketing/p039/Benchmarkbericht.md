# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60717 | 0.81477 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.57248 | 0.87891 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.61795 | 0.86122 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56393 | 0.88289 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65437 | 0.85525 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63226 | 0.85292 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53532 | 0.87803 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66132 | 0.86177 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.52816 | 0.88146 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63226 | 0.85292 |
| 3 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66168 | 0.85945 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.63226 | 0.85292 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65774 | 0.87471 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65774 | 0.87471 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56918 | 0.88146 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66314 | 0.87770 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56218 | 0.88367 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65774 | 0.87471 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.60717 | 0.81477 |
| 9 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65774 | 0.87471 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 2 | best_party | 4 | paired | -0.04118 | -0.02311 |
| 2 | cost_aware | 4 | paired | +0.00602 | +0.01736 |
| 2 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | dynamic_selection | 4 | paired | -0.07587 | +0.04103 |
| 2 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 2 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 2 | learned_weights | 4 | paired | -0.03040 | +0.02333 |
| 2 | stacking | 4 | paired | -0.08442 | +0.04501 |
| 2 | threshold | 4 | paired | +0.00602 | +0.01736 |
| 2 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 3 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 3 | best_party | 1 | paired | -0.02467 | +0.00863 |
| 3 | cost_aware | 1 | paired | +0.00475 | +0.01515 |
| 3 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | dynamic_selection | 1 | paired | -0.12161 | +0.03373 |
| 3 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 3 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 3 | learned_weights | 1 | paired | +0.00439 | +0.01747 |
| 3 | stacking | 1 | paired | -0.12877 | +0.03716 |
| 3 | threshold | 1 | paired | -0.02467 | +0.00863 |
| 3 | top_k | 1 | paired | +0.00475 | +0.01515 |
| 6 | – | 1 | paired | -0.02467 | +0.00863 |
| 7 | backward_elimination | 5 | paired | +0.00454 | +0.01526 |
| 7 | best_party | 5 | paired | -0.00504 | +0.02643 |
| 7 | cost_aware | 5 | paired | -0.00504 | +0.02643 |
| 7 | diversity_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | dynamic_selection | 5 | paired | -0.09360 | +0.03317 |
| 7 | equal_weights | 5 | paired | +0.00454 | +0.01526 |
| 7 | exhaustive_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | forward_selection | 5 | paired | +0.00454 | +0.01526 |
| 7 | learned_weights | 5 | paired | +0.00036 | +0.02942 |
| 7 | stacking | 5 | paired | -0.10060 | +0.03539 |
| 7 | threshold | 5 | paired | -0.00504 | +0.02643 |
| 7 | top_k | 5 | paired | +0.00454 | +0.01526 |
| 8 | – | 4 | paired | -0.04118 | -0.02311 |
| 9 | – | 5 | paired | -0.00504 | +0.02643 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.10459 | +0.03918 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00789 | +0.01747 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.09703 | +0.03598 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02363 | +0.00398 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00191 | +0.01965 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02363 | +0.00398 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00855 | +0.02341 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1964 | 0.0654 | – | – | – |
| 2 | – | – | 0.1473 | – | backward_elimination 0.1397, best_party 0.0789, cost_aware 0.1202, diversity_selection 0.1024, dynamic_selection 0.1247, equal_weights 0.1225, exhaustive_selection 0.0906, forward_selection 0.1034, learned_weights 0.1144, stacking 0.1193, threshold 0.1169, top_k 0.1206 | 7000064 | – |
| 3 | – | – | 0.1544 | – | backward_elimination 0.0857, best_party 0.0498, cost_aware 0.0858, diversity_selection 0.0906, dynamic_selection 0.0857, equal_weights 0.0868, exhaustive_selection 0.0754, forward_selection 0.1133, learned_weights 0.0846, stacking 0.0887, threshold 0.0384, top_k 0.0869 | 7073792 | – |
| 4 | – | – | 0.1934 | 0.0652 | – | – | – |
| 5 | – | – | 0.1942 | 0.0785 | – | – | – |
| 6 | – | – | 0.0189 | 0.0542 | – | 192512 | – |
| 7 | – | – | 0.1598 | – | backward_elimination 0.1268, best_party 0.0459, cost_aware 0.0409, diversity_selection 0.1018, dynamic_selection 0.1126, equal_weights 0.1229, exhaustive_selection 0.1563, forward_selection 0.1449, learned_weights 0.1016, stacking 0.1177, threshold 0.0462, top_k 0.1088 | 6983680 | – |
| 8 | – | – | 0.0189 | 0.0718 | – | 1003520 | – |
| 9 | – | – | 0.0205 | 0.0549 | – | 958464 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
