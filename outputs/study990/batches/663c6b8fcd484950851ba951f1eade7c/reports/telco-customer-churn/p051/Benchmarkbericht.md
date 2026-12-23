# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49651 | 0.49681 |
| 2 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73793 | 0.76721 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72474 | 0.76295 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72474 | 0.76295 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74024 | 0.77644 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74688 | 0.78992 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70742 | 0.73243 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74024 | 0.77644 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74024 | 0.77644 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73641 | 0.76934 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.73274 | 0.79702 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74510 | 0.77644 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72474 | 0.76295 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71620 | 0.74805 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71565 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71565 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71266 | 0.74450 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.74051 | 0.78282 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71382 | 0.74379 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71620 | 0.74805 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71565 | 0.75160 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72009 | 0.75231 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71884 | 0.79702 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71382 | 0.74379 |
| 4 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71620 | 0.74805 |
| 5 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 6 | telco-customer-churn | naive_bayes | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63860 | 0.66643 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70626 | 0.74237 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67543 | 0.72818 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67543 | 0.72818 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70626 | 0.74237 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70937 | 0.76295 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70687 | 0.73811 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70626 | 0.74237 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70626 | 0.74237 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70932 | 0.74876 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69716 | 0.78070 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70687 | 0.73811 |
| 7 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70062 | 0.74876 |
| 8 | telco-customer-churn | naive_bayes | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.63858 | 0.66075 |
| 9 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.19220 | -0.21079 |
| 3 | backward_elimination | 9 | paired | +0.04921 | +0.05962 |
| 3 | best_party | 9 | paired | +0.03602 | +0.05536 |
| 3 | cost_aware | 9 | paired | +0.03602 | +0.05536 |
| 3 | diversity_selection | 9 | paired | +0.05152 | +0.06884 |
| 3 | dynamic_selection | 9 | paired | +0.05817 | +0.08233 |
| 3 | equal_weights | 9 | paired | +0.01870 | +0.02484 |
| 3 | exhaustive_selection | 9 | paired | +0.05152 | +0.06884 |
| 3 | forward_selection | 9 | paired | +0.05152 | +0.06884 |
| 3 | learned_weights | 9 | paired | +0.04770 | +0.06175 |
| 3 | stacking | 9 | paired | +0.04403 | +0.08943 |
| 3 | threshold | 9 | paired | +0.05639 | +0.06884 |
| 3 | top_k | 9 | paired | +0.03602 | +0.05536 |
| 4 | backward_elimination | 2 | paired | +0.02724 | +0.03833 |
| 4 | best_party | 2 | paired | +0.02668 | +0.04187 |
| 4 | cost_aware | 2 | paired | +0.02668 | +0.04187 |
| 4 | diversity_selection | 2 | paired | +0.02370 | +0.03478 |
| 4 | dynamic_selection | 2 | paired | +0.05154 | +0.07310 |
| 4 | equal_weights | 2 | paired | +0.02485 | +0.03407 |
| 4 | exhaustive_selection | 2 | paired | +0.02724 | +0.03833 |
| 4 | forward_selection | 2 | paired | +0.02668 | +0.04187 |
| 4 | learned_weights | 2 | paired | +0.03113 | +0.04258 |
| 4 | stacking | 2 | paired | +0.02987 | +0.08730 |
| 4 | threshold | 2 | paired | +0.02485 | +0.03407 |
| 4 | top_k | 2 | paired | +0.02724 | +0.03833 |
| 6 | – | 2 | paired | -0.05037 | -0.04329 |
| 7 | backward_elimination | 5 | paired | +0.01639 | +0.02910 |
| 7 | best_party | 5 | paired | -0.01445 | +0.01490 |
| 7 | cost_aware | 5 | paired | -0.01445 | +0.01490 |
| 7 | diversity_selection | 5 | paired | +0.01639 | +0.02910 |
| 7 | dynamic_selection | 5 | paired | +0.01949 | +0.04968 |
| 7 | equal_weights | 5 | paired | +0.01699 | +0.02484 |
| 7 | exhaustive_selection | 5 | paired | +0.01639 | +0.02910 |
| 7 | forward_selection | 5 | paired | +0.01639 | +0.02910 |
| 7 | learned_weights | 5 | paired | +0.01944 | +0.03549 |
| 7 | stacking | 5 | paired | +0.00729 | +0.06742 |
| 7 | threshold | 5 | paired | +0.01699 | +0.02484 |
| 7 | top_k | 5 | paired | +0.01074 | +0.03549 |
| 8 | – | 5 | paired | -0.05130 | -0.05252 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02706 | +0.08138 |
| naive_bayes | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03274 | +0.04258 |
| naive_bayes | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01609 | +0.03738 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03094 | +0.04235 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02018 | +0.02792 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04307 | +0.06837 |
| naive_bayes | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09795 | -0.10220 |
| naive_bayes | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02467 | +0.04306 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03153 | +0.04661 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03171 | +0.04542 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01609 | +0.03738 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03054 | +0.04424 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03276 | +0.04661 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0207 | 0.0158 | – | 16384 | – |
| 2 | – | – | 0.1800 | 0.1087 | – | – | – |
| 3 | – | – | 0.3339 | – | backward_elimination 0.0624, best_party 0.0207, cost_aware 0.0175, diversity_selection 0.0483, dynamic_selection 0.0999, equal_weights 0.1670, exhaustive_selection 0.0439, forward_selection 0.0271, learned_weights 0.1169, stacking 0.1636, threshold 0.2040, top_k 0.0301 | 4698112 | – |
| 4 | – | – | 0.3713 | – | backward_elimination 0.0825, best_party 0.0257, cost_aware 0.0232, diversity_selection 0.0729, dynamic_selection 0.1075, equal_weights 0.1660, exhaustive_selection 0.1482, forward_selection 0.0230, learned_weights 0.1176, stacking 0.1338, threshold 0.1178, top_k 0.1502 | 6209536 | – |
| 5 | – | – | 0.1894 | 0.0628 | – | – | – |
| 6 | – | – | 0.0263 | 0.0286 | – | 360448 | – |
| 7 | – | – | 0.4091 | – | backward_elimination 0.0620, best_party 0.0200, cost_aware 0.0184, diversity_selection 0.0450, dynamic_selection 0.1257, equal_weights 0.0952, exhaustive_selection 0.0998, forward_selection 0.0569, learned_weights 0.1125, stacking 0.1052, threshold 0.1174, top_k 0.0475 | 6516736 | – |
| 8 | – | – | 0.0367 | 0.0238 | – | 159744 | – |
| 9 | – | – | 0.1920 | 0.0852 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
