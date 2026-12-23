# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60788 | 0.60820 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64002 | 0.64004 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60788 | 0.60820 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.36076 | 0.39622 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64150 | 0.64154 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 2 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60918 | 0.60947 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60918 | 0.60947 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.69884 | 0.70096 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.55840 | 0.55985 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.70155 | 0.70388 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60919 | 0.60949 |
| 4 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60918 | 0.60947 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61043 | 0.61070 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.64616 | 0.64631 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61043 | 0.61070 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.44716 | 0.46208 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.65042 | 0.65064 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61321 | 0.61342 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61349 | 0.61370 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 8 | paired | -0.00851 | -0.00838 |
| 2 | best_party | 8 | paired | -0.00851 | -0.00838 |
| 2 | cost_aware | 8 | paired | -0.00851 | -0.00838 |
| 2 | diversity_selection | 8 | paired | -0.01383 | -0.01360 |
| 2 | dynamic_selection | 8 | paired | +0.01830 | +0.01824 |
| 2 | equal_weights | 8 | paired | -0.01383 | -0.01360 |
| 2 | exhaustive_selection | 8 | paired | -0.00851 | -0.00838 |
| 2 | forward_selection | 8 | paired | -0.00851 | -0.00838 |
| 2 | learned_weights | 8 | paired | -0.26095 | -0.22558 |
| 2 | stacking | 8 | paired | +0.01979 | +0.01974 |
| 2 | threshold | 8 | paired | -0.00851 | -0.00838 |
| 2 | top_k | 8 | paired | -0.00851 | -0.00838 |
| 3 | backward_elimination | 1 | paired | -0.01287 | -0.01266 |
| 3 | best_party | 1 | paired | -0.01288 | -0.01267 |
| 3 | cost_aware | 1 | paired | -0.01288 | -0.01267 |
| 3 | diversity_selection | 1 | paired | -0.01287 | -0.01266 |
| 3 | dynamic_selection | 1 | paired | +0.07677 | +0.07882 |
| 3 | equal_weights | 1 | paired | -0.01287 | -0.01266 |
| 3 | exhaustive_selection | 1 | paired | -0.01287 | -0.01266 |
| 3 | forward_selection | 1 | paired | -0.01287 | -0.01266 |
| 3 | learned_weights | 1 | paired | -0.06366 | -0.06230 |
| 3 | stacking | 1 | paired | +0.07949 | +0.08174 |
| 3 | threshold | 1 | paired | -0.01287 | -0.01266 |
| 3 | top_k | 1 | paired | -0.01287 | -0.01266 |
| 4 | – | 1 | paired | -0.01288 | -0.01267 |
| 5 | backward_elimination | 9 | paired | -0.00824 | -0.00812 |
| 5 | best_party | 9 | paired | -0.00824 | -0.00812 |
| 5 | cost_aware | 9 | paired | -0.00824 | -0.00812 |
| 5 | diversity_selection | 9 | paired | -0.01130 | -0.01112 |
| 5 | dynamic_selection | 9 | paired | +0.02443 | +0.02449 |
| 5 | equal_weights | 9 | paired | -0.01130 | -0.01112 |
| 5 | exhaustive_selection | 9 | paired | -0.00824 | -0.00812 |
| 5 | forward_selection | 9 | paired | -0.00824 | -0.00812 |
| 5 | learned_weights | 9 | paired | -0.17457 | -0.15974 |
| 5 | stacking | 9 | paired | +0.02869 | +0.02882 |
| 5 | threshold | 9 | paired | -0.00824 | -0.00812 |
| 5 | top_k | 9 | paired | -0.00824 | -0.00812 |
| 6 | – | 8 | paired | -0.00851 | -0.00838 |
| 7 | – | 9 | paired | -0.00824 | -0.00812 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01267 | -0.01246 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.03984 | +0.04052 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00972 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00988 | -0.00972 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01267 | -0.01246 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00972 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.16639 | -0.14921 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04266 | +0.04344 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00988 | -0.00972 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00988 | -0.00972 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00972 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00972 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00987 | -0.00972 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9921 | 3.0026 | – | – | – |
| 2 | – | – | 0.9146 | – | backward_elimination 2.8734, best_party 2.7687, cost_aware 2.5240, diversity_selection 2.6501, dynamic_selection 2.7842, equal_weights 3.2353, exhaustive_selection 2.0472, forward_selection 2.1156, learned_weights 3.6669, stacking 3.3839, threshold 2.2004, top_k 2.1640 | 23830528 | – |
| 3 | – | – | 0.9290 | – | backward_elimination 3.9249, best_party 2.4347, cost_aware 2.3052, diversity_selection 2.9431, dynamic_selection 3.2450, equal_weights 2.9960, exhaustive_selection 3.9117, forward_selection 3.4494, learned_weights 3.0852, stacking 3.4826, threshold 3.9697, top_k 2.9626 | 26349568 | – |
| 4 | – | – | 0.0703 | 2.2027 | – | 3203072 | – |
| 5 | – | – | 0.7556 | – | backward_elimination 2.3633, best_party 2.4594, cost_aware 2.9804, diversity_selection 2.9870, dynamic_selection 3.0694, equal_weights 3.6295, exhaustive_selection 2.0987, forward_selection 2.4930, learned_weights 2.7518, stacking 2.5672, threshold 2.4368, top_k 2.3164 | 27422720 | – |
| 6 | – | – | 0.0475 | 2.3781 | – | 3457024 | – |
| 7 | – | – | 0.0820 | 2.9819 | – | 4722688 | – |
| 8 | – | – | 1.1602 | 3.4280 | – | – | – |
| 9 | – | – | 1.1468 | 3.3752 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
