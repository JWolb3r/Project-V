# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27593 | 0.35433 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.37034 | 0.43521 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.11221 | 0.13393 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.20150 | 0.20151 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.26851 | 0.53934 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27593 | 0.35433 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30838 | 0.33955 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29186 | 0.35691 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36823 | 0.42844 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.09417 | 0.12533 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.27338 | 0.29021 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.23482 | 0.54249 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.29186 | 0.35691 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.30937 | 0.34214 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.12675 | 0.15187 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.36584 | 0.40348 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.10053 | 0.13282 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.38786 | 0.45995 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.25948 | 0.54449 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.39201 | 0.47095 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.14739 | 0.16444 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.13129 | 0.14900 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.06419 | +0.09664 |
| 2 | best_party | 1 | paired | +0.03173 | +0.11142 |
| 2 | cost_aware | 1 | paired | +0.06419 | +0.09664 |
| 2 | diversity_selection | 1 | paired | +0.06419 | +0.09664 |
| 2 | dynamic_selection | 1 | paired | +0.12614 | +0.19231 |
| 2 | equal_weights | 1 | paired | -0.13199 | -0.10897 |
| 2 | exhaustive_selection | 1 | paired | +0.06419 | +0.09664 |
| 2 | forward_selection | 1 | paired | +0.06419 | +0.09664 |
| 2 | learned_weights | 1 | paired | -0.04270 | -0.04140 |
| 2 | stacking | 1 | paired | +0.02432 | +0.29644 |
| 2 | threshold | 1 | paired | +0.03173 | +0.11142 |
| 2 | top_k | 1 | paired | +0.06419 | +0.09664 |
| 3 | backward_elimination | 9 | paired | +0.10521 | +0.13419 |
| 3 | best_party | 9 | paired | +0.08770 | +0.14897 |
| 3 | cost_aware | 9 | paired | +0.10521 | +0.13419 |
| 3 | diversity_selection | 9 | paired | +0.10521 | +0.13419 |
| 3 | dynamic_selection | 9 | paired | +0.16407 | +0.22050 |
| 3 | equal_weights | 9 | paired | -0.10999 | -0.08261 |
| 3 | exhaustive_selection | 9 | paired | +0.10521 | +0.13419 |
| 3 | forward_selection | 9 | paired | +0.10521 | +0.13419 |
| 3 | learned_weights | 9 | paired | +0.06922 | +0.08227 |
| 3 | stacking | 9 | paired | +0.03066 | +0.33455 |
| 3 | threshold | 9 | paired | +0.08770 | +0.14897 |
| 3 | top_k | 9 | paired | +0.10521 | +0.13419 |
| 4 | – | 5 | paired | -0.08590 | -0.06624 |
| 6 | backward_elimination | 5 | paired | +0.17936 | +0.25285 |
| 6 | best_party | 5 | paired | +0.17936 | +0.25285 |
| 6 | cost_aware | 5 | paired | +0.17936 | +0.25285 |
| 6 | diversity_selection | 5 | paired | +0.17936 | +0.25285 |
| 6 | dynamic_selection | 5 | paired | +0.15319 | +0.18538 |
| 6 | equal_weights | 5 | paired | -0.11212 | -0.08529 |
| 6 | exhaustive_selection | 5 | paired | +0.17936 | +0.25285 |
| 6 | forward_selection | 5 | paired | +0.17936 | +0.25285 |
| 6 | learned_weights | 5 | paired | +0.17521 | +0.24184 |
| 6 | stacking | 5 | paired | +0.04683 | +0.32639 |
| 6 | threshold | 5 | paired | +0.17936 | +0.25285 |
| 6 | top_k | 5 | paired | +0.17936 | +0.25285 |
| 7 | – | 9 | paired | -0.05677 | -0.04350 |
| 8 | – | 1 | paired | -0.11290 | -0.09390 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03393 | +0.31913 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11803 | -0.09229 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.06725 | +0.09424 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09960 | +0.17108 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.09960 | +0.17108 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.14780 | +0.19940 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.11625 | +0.16123 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08519 | -0.06788 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.2140 | 1.1095 | – | – | – |
| 2 | – | – | 1.8950 | – | backward_elimination 0.8752, best_party 0.4902, cost_aware 0.9322, diversity_selection 0.8700, dynamic_selection 2.2322, equal_weights 2.3043, exhaustive_selection 1.2046, forward_selection 0.9669, learned_weights 2.2100, stacking 2.1531, threshold 0.3986, top_k 0.8138 | 100306944 | – |
| 3 | – | – | 1.9484 | – | backward_elimination 1.1512, best_party 0.5786, cost_aware 0.9880, diversity_selection 1.0143, dynamic_selection 2.3590, equal_weights 2.7000, exhaustive_selection 0.8511, forward_selection 0.8772, learned_weights 2.2968, stacking 2.3513, threshold 0.5332, top_k 1.0004 | 93995008 | – |
| 4 | – | – | 0.0364 | 0.4311 | – | 13971456 | – |
| 5 | – | – | 4.2836 | 1.0930 | – | – | – |
| 6 | – | – | 1.8922 | – | backward_elimination 0.5087, best_party 0.4874, cost_aware 0.4230, diversity_selection 0.4145, dynamic_selection 2.3235, equal_weights 2.3979, exhaustive_selection 0.4834, forward_selection 0.4493, learned_weights 2.4253, stacking 2.0780, threshold 0.5080, top_k 0.3717 | 92655616 | – |
| 7 | – | – | 0.0539 | 0.4855 | – | 16695296 | – |
| 8 | – | – | 0.0391 | 0.4987 | – | 13238272 | – |
| 9 | – | – | 4.7209 | 1.2597 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
