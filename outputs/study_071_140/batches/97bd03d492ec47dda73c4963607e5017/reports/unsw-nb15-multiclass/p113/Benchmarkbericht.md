# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06198 | 0.32726 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.14735 | 0.48665 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.21085 | 0.60662 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.18074 | 0.56665 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33906 | 0.70371 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34410 | 0.72575 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 3 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33918 | 0.70380 |
| 4 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 5 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.20447 | 0.60019 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.16805 | 0.55381 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69998 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34984 | 0.71818 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 6 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33332 | 0.69999 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.06290 | 0.32838 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.19783 | 0.58873 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.17490 | 0.56086 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33436 | 0.69726 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34752 | 0.71379 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.33439 | 0.69728 |
| 9 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.27824 | -0.38071 |
| 2 | – | 4 | paired | -0.19194 | -0.22271 |
| 3 | backward_elimination | 5 | paired | -0.00124 | -0.00392 |
| 3 | best_party | 5 | paired | -0.00124 | -0.00392 |
| 3 | cost_aware | 5 | paired | -0.00124 | -0.00392 |
| 3 | diversity_selection | 5 | paired | -0.00124 | -0.00392 |
| 3 | dynamic_selection | 5 | paired | -0.12956 | -0.10110 |
| 3 | equal_weights | 5 | paired | -0.15967 | -0.14107 |
| 3 | exhaustive_selection | 5 | paired | -0.00124 | -0.00392 |
| 3 | forward_selection | 5 | paired | -0.00124 | -0.00392 |
| 3 | learned_weights | 5 | paired | -0.00135 | -0.00400 |
| 3 | stacking | 5 | paired | +0.00369 | +0.01803 |
| 3 | threshold | 5 | paired | -0.00124 | -0.00392 |
| 3 | top_k | 5 | paired | -0.00124 | -0.00392 |
| 6 | backward_elimination | 4 | paired | -0.00597 | -0.00938 |
| 6 | best_party | 4 | paired | -0.00597 | -0.00938 |
| 6 | cost_aware | 4 | paired | -0.00597 | -0.00938 |
| 6 | diversity_selection | 4 | paired | -0.00597 | -0.00938 |
| 6 | dynamic_selection | 4 | paired | -0.13482 | -0.10918 |
| 6 | equal_weights | 4 | paired | -0.17124 | -0.15555 |
| 6 | exhaustive_selection | 4 | paired | -0.00597 | -0.00938 |
| 6 | forward_selection | 4 | paired | -0.00597 | -0.00938 |
| 6 | learned_weights | 4 | paired | -0.00597 | -0.00938 |
| 6 | stacking | 4 | paired | +0.01055 | +0.00882 |
| 6 | threshold | 4 | paired | -0.00597 | -0.00938 |
| 6 | top_k | 4 | paired | -0.00597 | -0.00938 |
| 7 | – | 5 | paired | -0.27751 | -0.37934 |
| 8 | backward_elimination | 9 | paired | -0.00583 | -0.01069 |
| 8 | best_party | 9 | paired | -0.00583 | -0.01069 |
| 8 | cost_aware | 9 | paired | -0.00583 | -0.01069 |
| 8 | diversity_selection | 9 | paired | -0.00583 | -0.01069 |
| 8 | dynamic_selection | 9 | paired | -0.14239 | -0.11924 |
| 8 | equal_weights | 9 | paired | -0.16531 | -0.14711 |
| 8 | exhaustive_selection | 9 | paired | -0.00583 | -0.01069 |
| 8 | forward_selection | 9 | paired | -0.00583 | -0.01069 |
| 8 | learned_weights | 9 | paired | -0.00586 | -0.01071 |
| 8 | stacking | 9 | paired | +0.00730 | +0.00582 |
| 8 | threshold | 9 | paired | -0.00583 | -0.01069 |
| 8 | top_k | 9 | paired | -0.00583 | -0.01069 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00440 | -0.00803 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13559 | -0.10984 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24923 | -0.32759 |
| linear_svm | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.16541 | -0.14791 |
| linear_svm | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00718 | +0.01089 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |
| linear_svm | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00435 | -0.00800 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0115 | 0.5059 | – | – | – |
| 2 | – | – | 0.0133 | 0.3772 | – | – | – |
| 3 | – | – | 29.6547 | – | backward_elimination 0.5249, best_party 0.4485, cost_aware 0.4202, diversity_selection 0.4071, dynamic_selection 1.8596, equal_weights 1.8338, exhaustive_selection 0.4070, forward_selection 0.4550, learned_weights 1.8853, stacking 1.9570, threshold 0.4448, top_k 0.3925 | – | – |
| 4 | – | – | 160.2948 | 0.5523 | – | – | – |
| 5 | – | – | 142.5437 | 0.5966 | – | – | – |
| 6 | – | – | 36.4273 | – | backward_elimination 0.4281, best_party 0.3991, cost_aware 0.4356, diversity_selection 0.4159, dynamic_selection 1.8960, equal_weights 1.8577, exhaustive_selection 0.4160, forward_selection 0.4902, learned_weights 1.9402, stacking 1.8210, threshold 0.4023, top_k 0.4397 | – | – |
| 7 | – | – | 0.0123 | 0.4126 | – | – | – |
| 8 | – | – | 43.3823 | – | backward_elimination 0.4082, best_party 0.4136, cost_aware 0.4118, diversity_selection 0.4572, dynamic_selection 1.9968, equal_weights 2.0208, exhaustive_selection 0.4234, forward_selection 0.4461, learned_weights 1.9514, stacking 1.8840, threshold 0.3882, top_k 0.4289 | – | – |
| 9 | – | – | 123.1042 | 0.5954 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
