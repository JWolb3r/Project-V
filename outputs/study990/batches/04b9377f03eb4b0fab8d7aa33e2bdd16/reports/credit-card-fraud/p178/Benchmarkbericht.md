# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | neural_network | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82461 | 0.99928 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85398 | 0.99926 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85398 | 0.99926 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85398 | 0.99926 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.62763 | 0.99888 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82125 | 0.99930 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82461 | 0.99928 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85398 | 0.99926 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82156 | 0.99928 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83867 | 0.99932 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85398 | 0.99926 |
| 1 | credit-card-fraud | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82461 | 0.99928 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88221 | 0.99944 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88221 | 0.99944 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.63765 | 0.99889 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83019 | 0.99933 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87385 | 0.99946 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88221 | 0.99944 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87083 | 0.99944 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85230 | 0.99937 |
| 2 | credit-card-fraud | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86205 | 0.99939 |
| 3 | credit-card-fraud | neural_network | 42 | central | identity / 1 | 0.88395 | 0.99939 |
| 4 | credit-card-fraud | neural_network | 456 | central | identity / 1 | 0.90466 | 0.99958 |
| 5 | credit-card-fraud | neural_network | 123 | central | identity / 1 | 0.90703 | 0.99954 |
| 6 | credit-card-fraud | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78804 | 0.99879 |
| 7 | credit-card-fraud | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.74037 | 0.99853 |
| 8 | credit-card-fraud | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.64092 | 0.99689 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79888 | 0.99925 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86961 | 0.99946 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / exhaustive_selection (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86275 | 0.99940 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89188 | 0.99953 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85330 | 0.99940 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87487 | 0.99947 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87890 | 0.99947 |
| 9 | credit-card-fraud | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89188 | 0.99953 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | -0.08242 | -0.00026 |
| 1 | best_party | 5 | paired | -0.05305 | -0.00028 |
| 1 | cost_aware | 5 | paired | -0.05305 | -0.00028 |
| 1 | diversity_selection | 5 | paired | -0.05305 | -0.00028 |
| 1 | dynamic_selection | 5 | paired | -0.27940 | -0.00067 |
| 1 | equal_weights | 5 | paired | -0.08578 | -0.00025 |
| 1 | exhaustive_selection | 5 | paired | -0.08242 | -0.00026 |
| 1 | forward_selection | 5 | paired | -0.05305 | -0.00028 |
| 1 | learned_weights | 5 | paired | -0.08547 | -0.00026 |
| 1 | stacking | 5 | paired | -0.06836 | -0.00023 |
| 1 | threshold | 5 | paired | -0.05305 | -0.00028 |
| 1 | top_k | 5 | paired | -0.08242 | -0.00026 |
| 2 | backward_elimination | 3 | paired | -0.01010 | +0.00007 |
| 2 | best_party | 3 | paired | -0.00174 | +0.00005 |
| 2 | cost_aware | 3 | paired | -0.00174 | +0.00005 |
| 2 | diversity_selection | 3 | paired | -0.01010 | +0.00007 |
| 2 | dynamic_selection | 3 | paired | -0.24630 | -0.00049 |
| 2 | equal_weights | 3 | paired | -0.05376 | -0.00005 |
| 2 | exhaustive_selection | 3 | paired | -0.01010 | +0.00007 |
| 2 | forward_selection | 3 | paired | -0.01010 | +0.00007 |
| 2 | learned_weights | 3 | paired | -0.00174 | +0.00005 |
| 2 | stacking | 3 | paired | -0.01313 | +0.00005 |
| 2 | threshold | 3 | paired | -0.03165 | -0.00002 |
| 2 | top_k | 3 | paired | -0.02190 | +0.00000 |
| 6 | – | 3 | paired | -0.09591 | -0.00060 |
| 7 | – | 5 | paired | -0.16666 | -0.00102 |
| 8 | – | 4 | paired | -0.26373 | -0.00269 |
| 9 | backward_elimination | 4 | paired | -0.03504 | -0.00012 |
| 9 | best_party | 4 | paired | -0.05136 | -0.00018 |
| 9 | cost_aware | 4 | paired | -0.05136 | -0.00018 |
| 9 | diversity_selection | 4 | paired | -0.01278 | -0.00005 |
| 9 | dynamic_selection | 4 | paired | -0.10578 | -0.00033 |
| 9 | equal_weights | 4 | paired | -0.03504 | -0.00012 |
| 9 | exhaustive_selection | 4 | paired | -0.04190 | -0.00018 |
| 9 | forward_selection | 4 | paired | -0.01278 | -0.00005 |
| 9 | learned_weights | 4 | paired | -0.05136 | -0.00018 |
| 9 | stacking | 4 | paired | -0.02979 | -0.00011 |
| 9 | threshold | 4 | paired | -0.02576 | -0.00011 |
| 9 | top_k | 4 | paired | -0.01278 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04481 | -0.00012 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02531 | -0.00009 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04619 | -0.00013 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03538 | -0.00013 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.04252 | -0.00011 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03682 | -0.00013 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03538 | -0.00013 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03903 | -0.00011 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.02531 | -0.00009 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.03709 | -0.00009 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.05819 | -0.00014 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.17543 | -0.00143 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.21049 | -0.00050 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1035.1206 | – | backward_elimination 0.3410, best_party 0.1044, cost_aware 0.1077, diversity_selection 0.1078, dynamic_selection 0.4074, equal_weights 0.4124, exhaustive_selection 0.3285, forward_selection 0.1093, learned_weights 0.5321, stacking 0.4867, threshold 0.1008, top_k 0.2899 | 10043392 | – |
| 2 | – | – | 422.8374 | – | backward_elimination 0.3271, best_party 0.0952, cost_aware 0.1001, diversity_selection 0.2692, dynamic_selection 0.4999, equal_weights 0.4671, exhaustive_selection 0.3230, forward_selection 0.3331, learned_weights 0.4845, stacking 0.5699, threshold 0.2030, top_k 0.2690 | 10063872 | – |
| 3 | – | – | 12.7476 | 0.2920 | – | – | – |
| 4 | – | – | 17.3306 | 0.2365 | – | – | – |
| 5 | – | – | 42.1842 | 0.2178 | – | – | – |
| 6 | – | – | 0.0268 | 0.1983 | – | 9502720 | – |
| 7 | – | – | 0.0448 | 0.2597 | – | 7958528 | – |
| 8 | – | – | 0.0412 | 0.2958 | – | 9674752 | – |
| 9 | – | – | 301.2892 | – | backward_elimination 0.4351, best_party 0.0790, cost_aware 0.0804, diversity_selection 0.2403, dynamic_selection 0.4370, equal_weights 0.4724, exhaustive_selection 0.2050, forward_selection 0.3101, learned_weights 0.4228, stacking 0.4570, threshold 0.3591, top_k 0.2958 | 10129408 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
