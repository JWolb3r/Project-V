# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.78511 | 0.80122 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50548 | 0.51285 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.79879 | 0.82000 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80681 | 0.82816 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.32279 | 0.37050 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.80280 | 0.82491 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70017 | 0.70360 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47967 | 0.49066 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64515 | 0.64653 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.69627 | 0.70090 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 5 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.64467 | 0.64610 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70947 | 0.71320 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.44789 | 0.46439 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65506 | 0.65623 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.70820 | 0.71276 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 7 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.65478 | 0.65597 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | +0.18107 | +0.20309 |
| 2 | best_party | 9 | paired | +0.18107 | +0.20309 |
| 2 | cost_aware | 9 | paired | +0.18107 | +0.20309 |
| 2 | diversity_selection | 9 | paired | +0.18107 | +0.20309 |
| 2 | dynamic_selection | 9 | paired | +0.16338 | +0.17940 |
| 2 | equal_weights | 9 | paired | -0.11626 | -0.10897 |
| 2 | exhaustive_selection | 9 | paired | +0.18107 | +0.20309 |
| 2 | forward_selection | 9 | paired | +0.18107 | +0.20309 |
| 2 | learned_weights | 9 | paired | +0.17706 | +0.19818 |
| 2 | stacking | 9 | paired | +0.18507 | +0.20634 |
| 2 | threshold | 9 | paired | +0.18107 | +0.20309 |
| 2 | top_k | 9 | paired | +0.18107 | +0.20309 |
| 3 | – | 1 | paired | -0.29927 | -0.25164 |
| 4 | – | 9 | paired | +0.18107 | +0.20309 |
| 5 | backward_elimination | 8 | paired | +0.02296 | +0.02430 |
| 5 | best_party | 8 | paired | +0.02296 | +0.02430 |
| 5 | cost_aware | 8 | paired | +0.02296 | +0.02430 |
| 5 | diversity_selection | 8 | paired | +0.02296 | +0.02430 |
| 5 | dynamic_selection | 8 | paired | +0.07846 | +0.08180 |
| 5 | equal_weights | 8 | paired | -0.14204 | -0.13114 |
| 5 | exhaustive_selection | 8 | paired | +0.02296 | +0.02430 |
| 5 | forward_selection | 8 | paired | +0.02296 | +0.02430 |
| 5 | learned_weights | 8 | paired | +0.02343 | +0.02473 |
| 5 | stacking | 8 | paired | +0.07455 | +0.07910 |
| 5 | threshold | 8 | paired | +0.02296 | +0.02430 |
| 5 | top_k | 8 | paired | +0.02296 | +0.02430 |
| 6 | – | 8 | paired | +0.02296 | +0.02430 |
| 7 | backward_elimination | 1 | paired | +0.03271 | +0.03383 |
| 7 | best_party | 1 | paired | +0.03271 | +0.03383 |
| 7 | cost_aware | 1 | paired | +0.03271 | +0.03383 |
| 7 | diversity_selection | 1 | paired | +0.03271 | +0.03383 |
| 7 | dynamic_selection | 1 | paired | +0.08741 | +0.09106 |
| 7 | equal_weights | 1 | paired | -0.17417 | -0.15776 |
| 7 | exhaustive_selection | 1 | paired | +0.03271 | +0.03383 |
| 7 | forward_selection | 1 | paired | +0.03271 | +0.03383 |
| 7 | learned_weights | 1 | paired | +0.03300 | +0.03409 |
| 7 | stacking | 1 | paired | +0.08614 | +0.09062 |
| 7 | threshold | 1 | paired | +0.03271 | +0.03383 |
| 7 | top_k | 1 | paired | +0.03271 | +0.03383 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10975 | +0.11742 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / stacking | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11526 | +0.12535 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / threshold | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / best_party | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03175 | -0.00809 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14416 | -0.13262 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07783 | +0.08567 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07891 | +0.08707 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0975 | 3.1101 | – | – | – |
| 2 | – | – | 0.8357 | – | backward_elimination 0.5393, best_party 0.4485, cost_aware 0.4361, diversity_selection 0.6157, dynamic_selection 3.4613, equal_weights 3.6340, exhaustive_selection 0.5288, forward_selection 0.5233, learned_weights 4.5927, stacking 3.0763, threshold 0.4731, top_k 0.5502 | 26374144 | – |
| 3 | – | – | 0.0360 | 0.9202 | – | 5263360 | – |
| 4 | – | – | 0.0275 | 0.7192 | – | 3739648 | – |
| 5 | – | – | 1.1952 | – | backward_elimination 0.4647, best_party 0.4726, cost_aware 0.5481, diversity_selection 0.5691, dynamic_selection 3.6971, equal_weights 3.2949, exhaustive_selection 0.4560, forward_selection 0.5481, learned_weights 3.2761, stacking 3.4805, threshold 0.4926, top_k 0.4504 | 24666112 | – |
| 6 | – | – | 0.0326 | 0.8017 | – | 3571712 | – |
| 7 | – | – | 0.7384 | – | backward_elimination 0.4476, best_party 0.5292, cost_aware 0.5144, diversity_selection 0.6772, dynamic_selection 3.5318, equal_weights 3.5576, exhaustive_selection 0.3755, forward_selection 0.4859, learned_weights 3.5235, stacking 3.8993, threshold 0.4144, top_k 0.5075 | 24887296 | – |
| 8 | – | – | 1.0293 | 3.3076 | – | – | – |
| 9 | – | – | 1.0833 | 3.3836 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
