# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.65119 | 0.66288 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72534 | 0.75869 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69589 | 0.71824 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.70909 | 0.73669 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.74108 | 0.78850 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 3 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72307 | 0.75656 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71875 | 0.75018 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.73425 | 0.78637 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69954 | 0.72037 |
| 6 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 7 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 8 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71684 | 0.74521 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.71986 | 0.75444 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.68857 | 0.71611 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.72728 | 0.77857 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69455 | 0.71966 |
| 9 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.69082 | 0.71895 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.03753 | -0.04471 |
| 3 | backward_elimination | 2 | paired | +0.02787 | +0.03549 |
| 3 | best_party | 2 | paired | +0.02787 | +0.03549 |
| 3 | cost_aware | 2 | paired | +0.02787 | +0.03549 |
| 3 | diversity_selection | 2 | paired | +0.02787 | +0.03549 |
| 3 | dynamic_selection | 2 | paired | +0.03638 | +0.04897 |
| 3 | equal_weights | 2 | paired | +0.00692 | +0.00852 |
| 3 | exhaustive_selection | 2 | paired | +0.02787 | +0.03549 |
| 3 | forward_selection | 2 | paired | +0.02787 | +0.03549 |
| 3 | learned_weights | 2 | paired | +0.02013 | +0.02697 |
| 3 | stacking | 2 | paired | +0.05212 | +0.07878 |
| 3 | threshold | 2 | paired | +0.02787 | +0.03549 |
| 3 | top_k | 2 | paired | +0.02787 | +0.03549 |
| 4 | – | 5 | paired | +0.00094 | +0.00568 |
| 6 | backward_elimination | 7 | paired | +0.03138 | +0.04471 |
| 6 | best_party | 7 | paired | +0.03138 | +0.04471 |
| 6 | cost_aware | 7 | paired | +0.03138 | +0.04471 |
| 6 | diversity_selection | 7 | paired | +0.03138 | +0.04471 |
| 6 | dynamic_selection | 7 | paired | +0.03436 | +0.04897 |
| 6 | equal_weights | 7 | paired | +0.01082 | +0.01278 |
| 6 | exhaustive_selection | 7 | paired | +0.03138 | +0.04471 |
| 6 | forward_selection | 7 | paired | +0.03138 | +0.04471 |
| 6 | learned_weights | 7 | paired | +0.03004 | +0.04258 |
| 6 | stacking | 7 | paired | +0.04554 | +0.07878 |
| 6 | threshold | 7 | paired | +0.01082 | +0.01278 |
| 6 | top_k | 7 | paired | +0.03138 | +0.04471 |
| 8 | – | 2 | paired | +0.02787 | +0.03549 |
| 9 | backward_elimination | 5 | paired | +0.00094 | +0.00568 |
| 9 | best_party | 5 | paired | +0.00094 | +0.00568 |
| 9 | cost_aware | 5 | paired | +0.00094 | +0.00568 |
| 9 | diversity_selection | 5 | paired | +0.00467 | +0.00639 |
| 9 | dynamic_selection | 5 | paired | +0.02998 | +0.04116 |
| 9 | equal_weights | 5 | paired | +0.00467 | +0.00639 |
| 9 | exhaustive_selection | 5 | paired | +0.00094 | +0.00568 |
| 9 | forward_selection | 5 | paired | +0.00094 | +0.00568 |
| 9 | learned_weights | 5 | paired | -0.00131 | +0.00284 |
| 9 | stacking | 5 | paired | +0.03741 | +0.06529 |
| 9 | threshold | 5 | paired | +0.00467 | +0.00639 |
| 9 | top_k | 5 | paired | +0.00094 | +0.00568 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01446 | +0.01822 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02131 | +0.02886 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00290 | -0.00118 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01629 | +0.02413 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03357 | +0.04637 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02006 | +0.02863 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.04502 | +0.07428 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0189 | 0.0227 | – | 28672 | – |
| 2 | – | – | 0.2327 | 0.0766 | – | – | – |
| 3 | – | – | 0.1040 | – | backward_elimination 0.0433, best_party 0.0267, cost_aware 0.0330, diversity_selection 0.0256, dynamic_selection 0.0656, equal_weights 0.0812, exhaustive_selection 0.0336, forward_selection 0.0404, learned_weights 0.0699, stacking 0.0764, threshold 0.0332, top_k 0.0510 | 6037504 | – |
| 4 | – | – | 0.0598 | 0.0257 | – | 241664 | – |
| 5 | – | – | 0.1889 | 0.0679 | – | – | – |
| 6 | – | – | 0.0803 | – | backward_elimination 0.0334, best_party 0.0316, cost_aware 0.0446, diversity_selection 0.0426, dynamic_selection 0.0626, equal_weights 0.0822, exhaustive_selection 0.0222, forward_selection 0.0244, learned_weights 0.1812, stacking 0.0460, threshold 0.1159, top_k 0.0349 | 6340608 | – |
| 7 | – | – | 0.1671 | 0.0282 | – | – | – |
| 8 | – | – | 0.0172 | 0.0240 | – | 20480 | – |
| 9 | – | – | 0.1213 | – | backward_elimination 0.0325, best_party 0.0350, cost_aware 0.0474, diversity_selection 0.0984, dynamic_selection 0.0707, equal_weights 0.0688, exhaustive_selection 0.0420, forward_selection 0.0354, learned_weights 0.0763, stacking 0.0623, threshold 0.0833, top_k 0.0301 | 6639616 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
