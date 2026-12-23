# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | neural_network | 42 | central | identity / 1 | 0.33633 | 0.73696 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24053 | 0.69681 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24520 | 0.70720 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26160 | 0.72251 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.32198 | 0.74634 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 2 | unsw-nb15-multiclass | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 3 | unsw-nb15-multiclass | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 4 | unsw-nb15-multiclass | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26301 | 0.72321 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24969 | 0.71350 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24918 | 0.71166 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.24969 | 0.71350 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26765 | 0.72515 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.33015 | 0.75317 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 5 | unsw-nb15-multiclass | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.26777 | 0.72522 |
| 6 | unsw-nb15-multiclass | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 7 | unsw-nb15-multiclass | neural_network | 456 | central | identity / 1 | 0.26591 | 0.71626 |
| 8 | unsw-nb15-multiclass | neural_network | 123 | central | identity / 1 | 0.24499 | 0.70098 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |
| 9 | unsw-nb15-multiclass | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.04841 | 0.31938 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.00290 | +0.00695 |
| 2 | best_party | 7 | paired | -0.00290 | +0.00695 |
| 2 | cost_aware | 7 | paired | -0.00290 | +0.00695 |
| 2 | diversity_selection | 7 | paired | -0.00290 | +0.00695 |
| 2 | dynamic_selection | 7 | paired | -0.02538 | -0.01945 |
| 2 | equal_weights | 7 | paired | -0.02070 | -0.00906 |
| 2 | exhaustive_selection | 7 | paired | -0.00290 | +0.00695 |
| 2 | forward_selection | 7 | paired | -0.00290 | +0.00695 |
| 2 | learned_weights | 7 | paired | -0.00431 | +0.00624 |
| 2 | stacking | 7 | paired | +0.05607 | +0.03008 |
| 2 | threshold | 7 | paired | -0.00290 | +0.00695 |
| 2 | top_k | 7 | paired | -0.00290 | +0.00695 |
| 3 | – | 8 | paired | +0.02278 | +0.02424 |
| 4 | – | 7 | paired | -0.00290 | +0.00695 |
| 5 | backward_elimination | 8 | paired | +0.02278 | +0.02424 |
| 5 | best_party | 8 | paired | +0.02278 | +0.02424 |
| 5 | cost_aware | 8 | paired | +0.02278 | +0.02424 |
| 5 | diversity_selection | 8 | paired | +0.00470 | +0.01252 |
| 5 | dynamic_selection | 8 | paired | +0.00419 | +0.01069 |
| 5 | equal_weights | 8 | paired | +0.00470 | +0.01252 |
| 5 | exhaustive_selection | 8 | paired | +0.02278 | +0.02424 |
| 5 | forward_selection | 8 | paired | +0.02278 | +0.02424 |
| 5 | learned_weights | 8 | paired | +0.02266 | +0.02417 |
| 5 | stacking | 8 | paired | +0.08516 | +0.05220 |
| 5 | threshold | 8 | paired | +0.02278 | +0.02424 |
| 5 | top_k | 8 | paired | +0.02278 | +0.02424 |
| 6 | – | 1 | paired | -0.28792 | -0.41758 |
| 9 | backward_elimination | 1 | paired | -0.28792 | -0.41758 |
| 9 | best_party | 1 | paired | -0.28792 | -0.41758 |
| 9 | cost_aware | 1 | paired | -0.28792 | -0.41758 |
| 9 | diversity_selection | 1 | paired | -0.28792 | -0.41758 |
| 9 | dynamic_selection | 1 | paired | -0.28792 | -0.41758 |
| 9 | equal_weights | 1 | paired | -0.28792 | -0.41758 |
| 9 | exhaustive_selection | 1 | paired | -0.28792 | -0.41758 |
| 9 | forward_selection | 1 | paired | -0.28792 | -0.41758 |
| 9 | learned_weights | 1 | paired | -0.28792 | -0.41758 |
| 9 | stacking | 1 | paired | -0.28792 | -0.41758 |
| 9 | threshold | 1 | paired | -0.28792 | -0.41758 |
| 9 | top_k | 1 | paired | -0.28792 | -0.41758 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.04889 | -0.11177 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.09537 | -0.13270 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.10304 | -0.14211 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.10131 | -0.13804 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08935 | -0.12879 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.08986 | -0.12906 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 156.8571 | 2.1823 | – | – | – |
| 2 | – | – | 123.0922 | – | backward_elimination 0.7320, best_party 0.7625, cost_aware 0.7734, diversity_selection 0.7443, dynamic_selection 1.0030, equal_weights 1.0810, exhaustive_selection 0.6869, forward_selection 0.7244, learned_weights 0.9608, stacking 1.1404, threshold 0.7055, top_k 0.6921 | 25444352 | – |
| 3 | – | – | 0.0470 | 1.2104 | – | 4214784 | – |
| 4 | – | – | 0.0188 | 0.7505 | – | 3436544 | – |
| 5 | – | – | 125.5108 | – | backward_elimination 0.7101, best_party 0.6318, cost_aware 0.6783, diversity_selection 0.8953, dynamic_selection 0.9357, equal_weights 0.8959, exhaustive_selection 0.6701, forward_selection 0.6789, learned_weights 0.9483, stacking 0.9627, threshold 0.6356, top_k 0.6901 | 23756800 | – |
| 6 | – | – | 0.1182 | 1.6425 | – | 3366912 | – |
| 7 | – | – | 106.7331 | 1.2145 | – | – | – |
| 8 | – | – | 137.4041 | 1.6090 | – | – | – |
| 9 | – | – | 11.6568 | – | backward_elimination 0.6908, best_party 0.6809, cost_aware 0.6770, diversity_selection 0.6819, dynamic_selection 0.9112, equal_weights 0.8954, exhaustive_selection 0.6155, forward_selection 0.6326, learned_weights 0.8841, stacking 0.8863, threshold 0.8740, top_k 0.6342 | 26169344 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
