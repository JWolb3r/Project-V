# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71058 | 0.80412 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72048 | 0.80483 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71125 | 0.80341 |
| 2 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69741 | 0.79205 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.71223 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50293 | 0.75231 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.51830 | 0.75515 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69403 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70613 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69744 | 0.78921 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 6 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42349 | 0.73456 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.69805 | 0.79418 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.72011 | 0.79773 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 7 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.68711 | 0.79205 |
| 8 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70176 | 0.78424 |
| 9 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.70604 | 0.79134 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.02907 | -0.02200 |
| 2 | backward_elimination | 4 | paired | +0.00505 | +0.04684 |
| 2 | best_party | 4 | paired | +0.00505 | +0.04684 |
| 2 | cost_aware | 4 | paired | +0.00505 | +0.04684 |
| 2 | diversity_selection | 4 | paired | +0.00505 | +0.04684 |
| 2 | dynamic_selection | 4 | paired | -0.26887 | -0.01065 |
| 2 | equal_weights | 4 | paired | -0.26887 | -0.01065 |
| 2 | exhaustive_selection | 4 | paired | +0.00505 | +0.04684 |
| 2 | forward_selection | 4 | paired | +0.00505 | +0.04684 |
| 2 | learned_weights | 4 | paired | +0.01822 | +0.05891 |
| 2 | stacking | 4 | paired | +0.02812 | +0.05962 |
| 2 | threshold | 4 | paired | +0.01889 | +0.05820 |
| 2 | top_k | 4 | paired | +0.00505 | +0.04684 |
| 3 | backward_elimination | 5 | paired | -0.04386 | -0.02058 |
| 3 | best_party | 5 | paired | -0.02907 | -0.02200 |
| 3 | cost_aware | 5 | paired | -0.02907 | -0.02200 |
| 3 | diversity_selection | 5 | paired | -0.04386 | -0.02058 |
| 3 | dynamic_selection | 5 | paired | -0.23837 | -0.05749 |
| 3 | equal_weights | 5 | paired | -0.22300 | -0.05465 |
| 3 | exhaustive_selection | 5 | paired | -0.04386 | -0.02058 |
| 3 | forward_selection | 5 | paired | -0.04386 | -0.02058 |
| 3 | learned_weights | 5 | paired | -0.04728 | -0.02200 |
| 3 | stacking | 5 | paired | -0.03517 | -0.01703 |
| 3 | threshold | 5 | paired | -0.04386 | -0.02058 |
| 3 | top_k | 5 | paired | -0.04386 | -0.02058 |
| 7 | backward_elimination | 6 | paired | +0.00951 | +0.02839 |
| 7 | best_party | 6 | paired | +0.02845 | +0.02768 |
| 7 | cost_aware | 6 | paired | +0.00951 | +0.02839 |
| 7 | diversity_selection | 6 | paired | +0.00951 | +0.02839 |
| 7 | dynamic_selection | 6 | paired | -0.25411 | -0.02910 |
| 7 | equal_weights | 6 | paired | -0.25411 | -0.02910 |
| 7 | exhaustive_selection | 6 | paired | +0.00951 | +0.02839 |
| 7 | forward_selection | 6 | paired | +0.00951 | +0.02839 |
| 7 | learned_weights | 6 | paired | +0.02046 | +0.03052 |
| 7 | stacking | 6 | paired | +0.04251 | +0.03407 |
| 7 | threshold | 6 | paired | +0.00951 | +0.02839 |
| 7 | top_k | 6 | paired | +0.00951 | +0.02839 |
| 8 | – | 4 | paired | +0.00940 | +0.03903 |
| 9 | – | 6 | paired | +0.02845 | +0.02768 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01182 | +0.02555 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.24866 | -0.03146 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00293 | +0.01490 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | +0.01822 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00515 | +0.02200 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | +0.01822 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00483 | +0.01774 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00148 | +0.01751 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25378 | -0.03241 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | +0.01822 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | +0.01822 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00977 | +0.01822 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00286 | +0.02247 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0191 | 0.0143 | – | 20480 | – |
| 2 | – | – | 5.5496 | – | backward_elimination 0.0120, best_party 0.0110, cost_aware 0.0113, diversity_selection 0.0158, dynamic_selection 0.0555, equal_weights 0.0433, exhaustive_selection 0.0086, forward_selection 0.0084, learned_weights 0.0436, stacking 0.0574, threshold 0.0186, top_k 0.0089 | 6799360 | – |
| 3 | – | – | 7.3422 | – | backward_elimination 0.0186, best_party 0.0107, cost_aware 0.0116, diversity_selection 0.0206, dynamic_selection 0.0467, equal_weights 0.0403, exhaustive_selection 0.0228, forward_selection 0.0315, learned_weights 0.0585, stacking 0.0541, threshold 0.0226, top_k 0.0297 | 4710400 | – |
| 4 | – | – | 5.6220 | 0.0479 | – | – | – |
| 5 | – | – | 7.4253 | 0.0553 | – | – | – |
| 6 | – | – | 5.7361 | 0.0438 | – | – | – |
| 7 | – | – | 4.6904 | – | backward_elimination 0.0174, best_party 0.0100, cost_aware 0.0193, diversity_selection 0.0200, dynamic_selection 0.0399, equal_weights 0.0418, exhaustive_selection 0.0224, forward_selection 0.0196, learned_weights 0.0526, stacking 0.0453, threshold 0.0184, top_k 0.0194 | 5599232 | – |
| 8 | – | – | 0.0267 | 0.0137 | – | 24576 | – |
| 9 | – | – | 0.0149 | 0.0234 | – | 32768 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
