# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89712 | 0.90578 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.86123 | 0.87111 |
| 5 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89556 | 0.90379 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88575 | 0.89463 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88575 | 0.89463 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89556 | 0.90379 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90000 | 0.90901 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89484 | 0.90385 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89556 | 0.90379 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89556 | 0.90379 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88587 | 0.89474 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89959 | 0.90773 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89484 | 0.90385 |
| 6 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89556 | 0.90379 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90227 | 0.91057 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88810 | 0.89724 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88810 | 0.89724 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89854 | 0.90708 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90284 | 0.91173 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90340 | 0.91206 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90227 | 0.91057 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90227 | 0.91057 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89922 | 0.90781 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90713 | 0.91554 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90340 | 0.91206 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90227 | 0.91057 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90157 | 0.90965 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.84911 | 0.85858 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90326 | 0.91134 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90157 | 0.90965 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90373 | 0.91250 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90115 | 0.90991 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90157 | 0.90965 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90157 | 0.90965 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90497 | 0.91289 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90502 | 0.91312 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90115 | 0.90991 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.90157 | 0.90965 |
| 9 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88083 | 0.89025 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.00631 | +0.00682 |
| 4 | – | 5 | paired | -0.02871 | -0.02705 |
| 6 | backward_elimination | 5 | paired | +0.00562 | +0.00562 |
| 6 | best_party | 5 | paired | -0.00419 | -0.00353 |
| 6 | cost_aware | 5 | paired | -0.00419 | -0.00353 |
| 6 | diversity_selection | 5 | paired | +0.00562 | +0.00562 |
| 6 | dynamic_selection | 5 | paired | +0.01006 | +0.01084 |
| 6 | equal_weights | 5 | paired | +0.00490 | +0.00569 |
| 6 | exhaustive_selection | 5 | paired | +0.00562 | +0.00562 |
| 6 | forward_selection | 5 | paired | +0.00562 | +0.00562 |
| 6 | learned_weights | 5 | paired | -0.00408 | -0.00342 |
| 6 | stacking | 5 | paired | +0.00964 | +0.00957 |
| 6 | threshold | 5 | paired | +0.00490 | +0.00569 |
| 6 | top_k | 5 | paired | +0.00562 | +0.00562 |
| 7 | backward_elimination | 3 | paired | +0.01199 | +0.01208 |
| 7 | best_party | 3 | paired | -0.00218 | -0.00125 |
| 7 | cost_aware | 3 | paired | -0.00218 | -0.00125 |
| 7 | diversity_selection | 3 | paired | +0.00825 | +0.00859 |
| 7 | dynamic_selection | 3 | paired | +0.01255 | +0.01323 |
| 7 | equal_weights | 3 | paired | +0.01312 | +0.01356 |
| 7 | exhaustive_selection | 3 | paired | +0.01199 | +0.01208 |
| 7 | forward_selection | 3 | paired | +0.01199 | +0.01208 |
| 7 | learned_weights | 3 | paired | +0.00893 | +0.00931 |
| 7 | stacking | 3 | paired | +0.01685 | +0.01704 |
| 7 | threshold | 3 | paired | +0.01312 | +0.01356 |
| 7 | top_k | 3 | paired | +0.01199 | +0.01208 |
| 8 | backward_elimination | 2 | paired | +0.01076 | +0.01069 |
| 8 | best_party | 2 | paired | -0.04170 | -0.04038 |
| 8 | cost_aware | 2 | paired | +0.01245 | +0.01238 |
| 8 | diversity_selection | 2 | paired | +0.01076 | +0.01069 |
| 8 | dynamic_selection | 2 | paired | +0.01291 | +0.01354 |
| 8 | equal_weights | 2 | paired | +0.01033 | +0.01094 |
| 8 | exhaustive_selection | 2 | paired | +0.01076 | +0.01069 |
| 8 | forward_selection | 2 | paired | +0.01076 | +0.01069 |
| 8 | learned_weights | 2 | paired | +0.01415 | +0.01393 |
| 8 | stacking | 2 | paired | +0.01420 | +0.01416 |
| 8 | threshold | 2 | paired | +0.01033 | +0.01094 |
| 8 | top_k | 2 | paired | +0.01076 | +0.01069 |
| 9 | – | 3 | paired | -0.00945 | -0.00824 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01062 | -0.00949 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.01006 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.00946 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01603 | -0.01506 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00821 | +0.00830 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01184 | +0.01254 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00202 | +0.00253 |
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.01357 | +0.01359 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.01006 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.00946 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.00946 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00633 | +0.00661 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | +0.00945 | +0.00946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1252 | 2.8070 | – | 3432448 | – |
| 2 | – | – | 4.8677 | 1.5986 | – | – | – |
| 3 | – | – | 5.2526 | 2.4479 | – | – | – |
| 4 | – | – | 0.1323 | 1.9400 | – | 3436544 | – |
| 5 | – | – | 6.0968 | 2.1718 | – | – | – |
| 6 | – | – | 7.0985 | – | backward_elimination 2.3353, best_party 1.0509, cost_aware 0.8911, diversity_selection 2.2053, dynamic_selection 5.0250, equal_weights 4.8735, exhaustive_selection 2.0958, forward_selection 2.4704, learned_weights 5.9077, stacking 4.4881, threshold 4.1968, top_k 1.7319 | 26050560 | – |
| 7 | – | – | 7.8662 | – | backward_elimination 3.5821, best_party 0.8504, cost_aware 0.6369, diversity_selection 3.5364, dynamic_selection 4.5659, equal_weights 5.0169, exhaustive_selection 3.2941, forward_selection 3.1475, learned_weights 4.0357, stacking 4.4581, threshold 5.1760, top_k 4.4948 | 24809472 | – |
| 8 | – | – | 6.4250 | – | backward_elimination 2.8065, best_party 0.7106, cost_aware 2.3823, diversity_selection 3.0228, dynamic_selection 5.0053, equal_weights 5.4729, exhaustive_selection 3.1217, forward_selection 2.6171, learned_weights 4.6111, stacking 4.9972, threshold 5.1761, top_k 3.4983 | 24240128 | – |
| 9 | – | – | 0.1525 | 2.5279 | – | 3690496 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
