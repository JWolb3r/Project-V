# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.62255 | 0.73527 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70790 | 0.78566 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42584 | 0.73385 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71697 | 0.80128 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / stacking | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71704 | 0.80199 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 2 | telco-customer-churn | neural_network | 123 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71656 | 0.79773 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71850 | 0.79489 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71850 | 0.79489 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61341 | 0.77573 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.66816 | 0.78779 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79276 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71293 | 0.79844 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.72502 | 0.79702 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.71109 | 0.79986 |
| 3 | telco-customer-churn | neural_network | 456 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.70085 | 0.79276 |
| 4 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65929 | 0.76721 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / best_party | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67548 | 0.76792 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65929 | 0.76721 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.69257 | 0.78921 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.55229 | 0.76579 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61951 | 0.77857 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65929 | 0.76721 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65929 | 0.76721 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68661 | 0.78992 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.68789 | 0.78353 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / threshold | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.67235 | 0.78495 |
| 6 | telco-customer-churn | neural_network | 42 | party_local / top_k | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.65929 | 0.76721 |
| 7 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 8 | telco-customer-churn | neural_network | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.11875 | -0.07452 |
| 2 | backward_elimination | 9 | paired | +0.03897 | +0.03407 |
| 2 | best_party | 9 | paired | +0.03031 | +0.02200 |
| 2 | cost_aware | 9 | paired | +0.03897 | +0.03407 |
| 2 | diversity_selection | 9 | paired | +0.03897 | +0.03407 |
| 2 | dynamic_selection | 9 | paired | -0.25175 | -0.02981 |
| 2 | equal_weights | 9 | paired | -0.25411 | -0.02910 |
| 2 | exhaustive_selection | 9 | paired | +0.03897 | +0.03407 |
| 2 | forward_selection | 9 | paired | +0.03897 | +0.03407 |
| 2 | learned_weights | 9 | paired | +0.03938 | +0.03762 |
| 2 | stacking | 9 | paired | +0.03945 | +0.03833 |
| 2 | threshold | 9 | paired | +0.03897 | +0.03407 |
| 2 | top_k | 9 | paired | +0.03897 | +0.03407 |
| 3 | backward_elimination | 7 | paired | -0.04045 | -0.01703 |
| 3 | best_party | 7 | paired | -0.02280 | -0.01490 |
| 3 | cost_aware | 7 | paired | -0.02280 | -0.01490 |
| 3 | diversity_selection | 7 | paired | -0.04045 | -0.01703 |
| 3 | dynamic_selection | 7 | paired | -0.12789 | -0.03407 |
| 3 | equal_weights | 7 | paired | -0.07314 | -0.02200 |
| 3 | exhaustive_selection | 7 | paired | -0.04045 | -0.01703 |
| 3 | forward_selection | 7 | paired | -0.04045 | -0.01703 |
| 3 | learned_weights | 7 | paired | -0.02837 | -0.01136 |
| 3 | stacking | 7 | paired | -0.01629 | -0.01278 |
| 3 | threshold | 7 | paired | -0.03021 | -0.00994 |
| 3 | top_k | 7 | paired | -0.04045 | -0.01703 |
| 5 | – | 4 | paired | -0.26887 | -0.01065 |
| 6 | backward_elimination | 4 | paired | -0.03307 | +0.02200 |
| 6 | best_party | 4 | paired | -0.01688 | +0.02271 |
| 6 | cost_aware | 4 | paired | -0.03307 | +0.02200 |
| 6 | diversity_selection | 4 | paired | +0.00021 | +0.04400 |
| 6 | dynamic_selection | 4 | paired | -0.14007 | +0.02058 |
| 6 | equal_weights | 4 | paired | -0.07285 | +0.03336 |
| 6 | exhaustive_selection | 4 | paired | -0.03307 | +0.02200 |
| 6 | forward_selection | 4 | paired | -0.03307 | +0.02200 |
| 6 | learned_weights | 4 | paired | -0.00575 | +0.04471 |
| 6 | stacking | 4 | paired | -0.00447 | +0.03833 |
| 6 | threshold | 4 | paired | -0.02001 | +0.03974 |
| 6 | top_k | 4 | paired | -0.03307 | +0.02200 |
| 8 | – | 9 | paired | -0.25411 | -0.02910 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / stacking | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00623 | +0.02129 |
| neural_network | party_local / cost_aware | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00564 | +0.01372 |
| neural_network | party_local / top_k | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.01301 |
| neural_network | party_local / backward_elimination | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.01301 |
| neural_network | party_local / forward_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.01301 |
| neural_network | party_local / threshold | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00375 | +0.02129 |
| neural_network | party_local / exhaustive_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01152 | +0.01301 |
| neural_network | party_local / equal_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13337 | -0.00591 |
| neural_network | party_local / learned_weights | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00175 | +0.02366 |
| neural_network | party_local / best_party | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00312 | +0.00994 |
| neural_network | party_local / dynamic_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17324 | -0.01443 |
| neural_network | party_local / diversity_selection | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00043 | +0.02035 |
| neural_network | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21391 | -0.03809 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0194 | 0.0184 | – | 155648 | – |
| 2 | – | – | 9.1292 | – | backward_elimination 0.0993, best_party 0.0338, cost_aware 0.0716, diversity_selection 0.0518, dynamic_selection 0.1266, equal_weights 0.1394, exhaustive_selection 0.0443, forward_selection 0.0415, learned_weights 0.0904, stacking 0.1176, threshold 0.0899, top_k 0.0918 | 4636672 | – |
| 3 | – | – | 20.4528 | – | backward_elimination 0.0920, best_party 0.0344, cost_aware 0.0383, diversity_selection 0.0778, dynamic_selection 0.1911, equal_weights 0.2287, exhaustive_selection 0.0747, forward_selection 0.0783, learned_weights 0.2397, stacking 0.1942, threshold 0.1275, top_k 0.0868 | 6373376 | – |
| 4 | – | – | 5.4661 | 0.0910 | – | – | – |
| 5 | – | – | 0.0257 | 0.0147 | – | 49152 | – |
| 6 | – | – | 20.0689 | – | backward_elimination 0.0845, best_party 0.0378, cost_aware 0.0796, diversity_selection 0.0811, dynamic_selection 0.2097, equal_weights 0.2382, exhaustive_selection 0.0423, forward_selection 0.0480, learned_weights 0.1872, stacking 0.3190, threshold 0.1198, top_k 0.0298 | 6631424 | – |
| 7 | – | – | 5.0161 | 0.0480 | – | – | – |
| 8 | – | – | 0.0265 | 0.0201 | – | 208896 | – |
| 9 | – | – | 5.1889 | 0.0942 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
