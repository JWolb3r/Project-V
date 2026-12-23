# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74190 | 0.75015 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54229 | 0.54554 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72740 | 0.73586 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.75507 | 0.76605 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 1 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73751 | 0.74692 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.45684 | 0.47195 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65340 | 0.65368 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.73624 | 0.75870 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65340 | 0.65368 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.71106 | 0.75289 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.72150 | 0.75815 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60636 | 0.60672 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61813 | 0.61825 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74644 | 0.75301 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61813 | 0.61825 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74569 | 0.75241 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.76417 | 0.77255 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.74990 | 0.75711 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 8 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 9 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.69181 | 0.75933 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | +0.11578 | +0.12510 |
| 1 | best_party | 8 | paired | +0.11578 | +0.12510 |
| 1 | cost_aware | 8 | paired | +0.11578 | +0.12510 |
| 1 | diversity_selection | 8 | paired | +0.11578 | +0.12510 |
| 1 | dynamic_selection | 8 | paired | +0.12016 | +0.12833 |
| 1 | equal_weights | 8 | paired | -0.07944 | -0.07628 |
| 1 | exhaustive_selection | 8 | paired | +0.11578 | +0.12510 |
| 1 | forward_selection | 8 | paired | +0.11578 | +0.12510 |
| 1 | learned_weights | 8 | paired | +0.10567 | +0.11404 |
| 1 | stacking | 8 | paired | +0.13334 | +0.14423 |
| 1 | threshold | 8 | paired | +0.11578 | +0.12510 |
| 1 | top_k | 8 | paired | +0.11578 | +0.12510 |
| 3 | – | 7 | paired | +0.12819 | +0.13531 |
| 4 | – | 8 | paired | -0.16489 | -0.14986 |
| 5 | backward_elimination | 2 | paired | +0.03134 | +0.03154 |
| 5 | best_party | 2 | paired | +0.06974 | +0.13718 |
| 5 | cost_aware | 2 | paired | +0.06974 | +0.13718 |
| 5 | diversity_selection | 2 | paired | +0.06974 | +0.13718 |
| 5 | dynamic_selection | 2 | paired | +0.11418 | +0.13656 |
| 5 | equal_weights | 2 | paired | +0.03134 | +0.03154 |
| 5 | exhaustive_selection | 2 | paired | +0.06974 | +0.13718 |
| 5 | forward_selection | 2 | paired | +0.06974 | +0.13718 |
| 5 | learned_weights | 2 | paired | +0.08900 | +0.13075 |
| 5 | stacking | 2 | paired | +0.09944 | +0.13600 |
| 5 | threshold | 2 | paired | -0.01570 | -0.01542 |
| 5 | top_k | 2 | paired | +0.06974 | +0.13718 |
| 6 | backward_elimination | 7 | paired | -0.00358 | -0.00355 |
| 6 | best_party | 7 | paired | +0.12819 | +0.13531 |
| 6 | cost_aware | 7 | paired | +0.12819 | +0.13531 |
| 6 | diversity_selection | 7 | paired | +0.12819 | +0.13531 |
| 6 | dynamic_selection | 7 | paired | +0.12472 | +0.13121 |
| 6 | equal_weights | 7 | paired | -0.00358 | -0.00355 |
| 6 | exhaustive_selection | 7 | paired | +0.12819 | +0.13531 |
| 6 | forward_selection | 7 | paired | +0.12819 | +0.13531 |
| 6 | learned_weights | 7 | paired | +0.12398 | +0.13061 |
| 6 | stacking | 7 | paired | +0.14245 | +0.15075 |
| 6 | threshold | 7 | paired | +0.12819 | +0.13531 |
| 6 | top_k | 7 | paired | +0.12819 | +0.13531 |
| 9 | – | 2 | paired | +0.06974 | +0.13718 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07609 | +0.08166 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01723 | -0.01610 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.12507 | +0.14366 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01101 | +0.04088 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10621 | +0.12514 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.10457 | +0.13253 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.04784 | +0.05103 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11969 | +0.13203 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9433 | – | backward_elimination 0.5884, best_party 0.7617, cost_aware 0.5380, diversity_selection 0.6674, dynamic_selection 3.4457, equal_weights 3.8702, exhaustive_selection 0.5919, forward_selection 0.7014, learned_weights 3.5156, stacking 3.6161, threshold 0.6234, top_k 0.5769 | 24743936 | – |
| 2 | – | – | 1.0459 | 2.3085 | – | – | – |
| 3 | – | – | 0.0365 | 0.7694 | – | 3563520 | – |
| 4 | – | – | 0.0452 | 2.8256 | – | 4476928 | – |
| 5 | – | – | 0.9320 | – | backward_elimination 3.4453, best_party 1.2072, cost_aware 0.5125, diversity_selection 0.5305, dynamic_selection 3.4526, equal_weights 3.0480, exhaustive_selection 0.6227, forward_selection 0.4640, learned_weights 3.6416, stacking 3.2241, threshold 2.5149, top_k 0.6038 | 25210880 | – |
| 6 | – | – | 0.9743 | – | backward_elimination 3.2260, best_party 0.6921, cost_aware 0.6213, diversity_selection 0.7383, dynamic_selection 3.4170, equal_weights 2.9552, exhaustive_selection 0.6020, forward_selection 0.5555, learned_weights 3.7734, stacking 3.8537, threshold 0.8702, top_k 0.5595 | 24657920 | – |
| 7 | – | – | 1.0520 | 2.5839 | – | – | – |
| 8 | – | – | 0.9081 | 3.0101 | – | – | – |
| 9 | – | – | 0.0421 | 0.8128 | – | 4710400 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
