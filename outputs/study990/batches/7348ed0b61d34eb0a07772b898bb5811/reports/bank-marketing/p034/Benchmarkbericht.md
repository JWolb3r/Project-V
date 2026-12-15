# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.58508 | 0.80980 |
| 2 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66084 | 0.85801 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66084 | 0.85801 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57531 | 0.87394 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66482 | 0.86166 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.51377 | 0.87980 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66084 | 0.85801 |
| 3 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66732 | 0.86354 |
| 4 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 5 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62696 | 0.84496 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57603 | 0.88079 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.62699 | 0.85005 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.55893 | 0.88356 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65437 | 0.85525 |
| 7 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64068 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64068 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64068 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.57493 | 0.87969 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.65110 | 0.86575 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.54311 | 0.88190 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.64068 | 0.85525 |
| 8 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66168 | 0.85945 |
| 9 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.66084 | 0.85801 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.06327 | -0.02809 |
| 3 | backward_elimination | 5 | paired | +0.00454 | +0.01526 |
| 3 | best_party | 5 | paired | -0.00194 | +0.00973 |
| 3 | cost_aware | 5 | paired | -0.00194 | +0.00973 |
| 3 | diversity_selection | 5 | paired | +0.00454 | +0.01526 |
| 3 | dynamic_selection | 5 | paired | -0.08747 | +0.02566 |
| 3 | equal_weights | 5 | paired | +0.00454 | +0.01526 |
| 3 | exhaustive_selection | 5 | paired | +0.00454 | +0.01526 |
| 3 | forward_selection | 5 | paired | +0.00454 | +0.01526 |
| 3 | learned_weights | 5 | paired | +0.00204 | +0.01338 |
| 3 | stacking | 5 | paired | -0.14901 | +0.03152 |
| 3 | threshold | 5 | paired | -0.00194 | +0.00973 |
| 3 | top_k | 5 | paired | +0.00454 | +0.01526 |
| 6 | backward_elimination | 4 | paired | +0.00602 | +0.01736 |
| 6 | best_party | 4 | paired | -0.02139 | +0.00708 |
| 6 | cost_aware | 4 | paired | +0.00602 | +0.01736 |
| 6 | diversity_selection | 4 | paired | +0.00602 | +0.01736 |
| 6 | dynamic_selection | 4 | paired | -0.07232 | +0.04291 |
| 6 | equal_weights | 4 | paired | +0.00602 | +0.01736 |
| 6 | exhaustive_selection | 4 | paired | +0.00602 | +0.01736 |
| 6 | forward_selection | 4 | paired | +0.00602 | +0.01736 |
| 6 | learned_weights | 4 | paired | -0.02136 | +0.01216 |
| 6 | stacking | 4 | paired | -0.08942 | +0.04567 |
| 6 | threshold | 4 | paired | +0.00602 | +0.01736 |
| 6 | top_k | 4 | paired | +0.00602 | +0.01736 |
| 7 | – | 2 | paired | -0.01625 | +0.01095 |
| 8 | backward_elimination | 2 | paired | +0.00475 | +0.01515 |
| 8 | best_party | 2 | paired | -0.01625 | +0.01095 |
| 8 | cost_aware | 2 | paired | -0.01625 | +0.01095 |
| 8 | diversity_selection | 2 | paired | +0.00475 | +0.01515 |
| 8 | dynamic_selection | 2 | paired | -0.08200 | +0.03539 |
| 8 | equal_weights | 2 | paired | +0.00475 | +0.01515 |
| 8 | exhaustive_selection | 2 | paired | +0.00475 | +0.01515 |
| 8 | forward_selection | 2 | paired | +0.00475 | +0.01515 |
| 8 | learned_weights | 2 | paired | -0.00583 | +0.02145 |
| 8 | stacking | 2 | paired | -0.11382 | +0.03760 |
| 8 | threshold | 2 | paired | -0.01625 | +0.01095 |
| 8 | top_k | 2 | paired | +0.00475 | +0.01515 |
| 9 | – | 5 | paired | -0.00194 | +0.00973 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08060 | +0.03465 |
| naive_bayes | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02715 | -0.00247 |
| naive_bayes | party_local / best_party | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01319 | +0.00925 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00838 | +0.01567 |
| naive_bayes | party_local / top_k | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / threshold | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00406 | +0.01268 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00406 | +0.01268 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00510 | +0.01592 |
| naive_bayes | party_local / stacking | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11741 | +0.03826 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0267 | 0.0325 | – | 835584 | – |
| 2 | – | – | 0.1999 | 0.0706 | – | – | – |
| 3 | – | – | 0.1469 | – | backward_elimination 0.1237, best_party 0.0420, cost_aware 0.0450, diversity_selection 0.0840, dynamic_selection 0.0949, equal_weights 0.0709, exhaustive_selection 0.0755, forward_selection 0.0896, learned_weights 0.0821, stacking 0.0789, threshold 0.0589, top_k 0.0717 | 6930432 | – |
| 4 | – | – | 0.2136 | 0.0636 | – | – | – |
| 5 | – | – | 0.2307 | 0.0940 | – | – | – |
| 6 | – | – | 0.1864 | – | backward_elimination 0.0761, best_party 0.0653, cost_aware 0.0733, diversity_selection 0.0722, dynamic_selection 0.0817, equal_weights 0.0716, exhaustive_selection 0.0784, forward_selection 0.0788, learned_weights 0.0792, stacking 0.1145, threshold 0.0661, top_k 0.0694 | 5513216 | – |
| 7 | – | – | 0.0215 | 0.0557 | – | 32768 | – |
| 8 | – | – | 0.1815 | – | backward_elimination 0.0799, best_party 0.0430, cost_aware 0.0399, diversity_selection 0.0859, dynamic_selection 0.0854, equal_weights 0.0681, exhaustive_selection 0.0742, forward_selection 0.0678, learned_weights 0.0776, stacking 0.1127, threshold 0.0479, top_k 0.0758 | 5464064 | – |
| 9 | – | – | 0.0185 | 0.0689 | – | 897024 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
