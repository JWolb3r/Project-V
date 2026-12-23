# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62593 | 0.84308 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66048 | 0.85890 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65025 | 0.86719 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66048 | 0.85890 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66048 | 0.85890 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.60805 | 0.87493 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66426 | 0.86166 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.54939 | 0.88455 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66048 | 0.85890 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66732 | 0.86354 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62593 | 0.84308 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62593 | 0.84308 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.58081 | 0.88002 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.64083 | 0.85901 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.56453 | 0.88223 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.62593 | 0.84308 |
| 8 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65437 | 0.85525 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65025 | 0.86719 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65025 | 0.86719 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.57515 | 0.87991 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65041 | 0.86597 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.55539 | 0.88245 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.65025 | 0.86719 |
| 9 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.66168 | 0.85945 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02242 | +0.00520 |
| 3 | – | 6 | paired | -0.00230 | +0.01062 |
| 5 | – | 1 | paired | -0.00667 | +0.02289 |
| 7 | backward_elimination | 6 | paired | +0.00454 | +0.01526 |
| 7 | best_party | 6 | paired | -0.00230 | +0.01062 |
| 7 | cost_aware | 6 | paired | -0.00230 | +0.01062 |
| 7 | diversity_selection | 6 | paired | +0.00454 | +0.01526 |
| 7 | dynamic_selection | 6 | paired | -0.05473 | +0.02665 |
| 7 | equal_weights | 6 | paired | +0.00454 | +0.01526 |
| 7 | exhaustive_selection | 6 | paired | +0.00454 | +0.01526 |
| 7 | forward_selection | 6 | paired | +0.00454 | +0.01526 |
| 7 | learned_weights | 6 | paired | +0.00148 | +0.01338 |
| 7 | stacking | 6 | paired | -0.11339 | +0.03627 |
| 7 | threshold | 6 | paired | -0.00230 | +0.01062 |
| 7 | top_k | 6 | paired | +0.00454 | +0.01526 |
| 8 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 8 | best_party | 4 | paired | -0.02242 | +0.00520 |
| 8 | cost_aware | 4 | paired | -0.02242 | +0.00520 |
| 8 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | dynamic_selection | 4 | paired | -0.06754 | +0.04213 |
| 8 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 8 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 8 | learned_weights | 4 | paired | -0.00752 | +0.02112 |
| 8 | stacking | 4 | paired | -0.08382 | +0.04434 |
| 8 | threshold | 4 | paired | -0.02242 | +0.00520 |
| 8 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 9 | backward_elimination | 1 | paired | +0.00475 | +0.01515 |
| 9 | best_party | 1 | paired | -0.00667 | +0.02289 |
| 9 | cost_aware | 1 | paired | -0.00667 | +0.02289 |
| 9 | diversity_selection | 1 | paired | +0.00475 | +0.01515 |
| 9 | dynamic_selection | 1 | paired | -0.08178 | +0.03561 |
| 9 | equal_weights | 1 | paired | +0.00475 | +0.01515 |
| 9 | exhaustive_selection | 1 | paired | +0.00475 | +0.01515 |
| 9 | forward_selection | 1 | paired | +0.00475 | +0.01515 |
| 9 | learned_weights | 1 | paired | -0.00651 | +0.02167 |
| 9 | stacking | 1 | paired | -0.10154 | +0.03815 |
| 9 | threshold | 1 | paired | -0.00667 | +0.02289 |
| 9 | top_k | 1 | paired | +0.00475 | +0.01515 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00418 | +0.01873 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01046 | +0.01290 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01046 | +0.01290 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09958 | +0.03959 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01046 | +0.01290 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.06802 | +0.03480 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01046 | +0.01290 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2411 | 0.0987 | – | – | – |
| 2 | – | – | 0.0302 | 0.0575 | – | 1269760 | – |
| 3 | – | – | 0.0255 | 0.0754 | – | 184320 | – |
| 4 | – | – | 0.2667 | 0.0734 | – | – | – |
| 5 | – | – | 0.0220 | 0.0618 | – | 172032 | – |
| 6 | – | – | 0.2199 | 0.1097 | – | – | – |
| 7 | – | – | 0.2188 | – | backward_elimination 0.0935, best_party 0.0729, cost_aware 0.0488, diversity_selection 0.0854, dynamic_selection 0.0904, equal_weights 0.0684, exhaustive_selection 0.0730, forward_selection 0.0856, learned_weights 0.1043, stacking 0.1126, threshold 0.0550, top_k 0.0781 | 5959680 | – |
| 8 | – | – | 0.2202 | – | backward_elimination 0.0893, best_party 0.0328, cost_aware 0.0397, diversity_selection 0.0967, dynamic_selection 0.0707, equal_weights 0.0808, exhaustive_selection 0.0969, forward_selection 0.0882, learned_weights 0.0876, stacking 0.0653, threshold 0.0467, top_k 0.0854 | 5763072 | – |
| 9 | – | – | 0.1901 | – | backward_elimination 0.0794, best_party 0.1083, cost_aware 0.1738, diversity_selection 0.1415, dynamic_selection 0.1056, equal_weights 0.0934, exhaustive_selection 0.1868, forward_selection 0.0688, learned_weights 0.0851, stacking 0.0667, threshold 0.0387, top_k 0.1277 | 5218304 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
