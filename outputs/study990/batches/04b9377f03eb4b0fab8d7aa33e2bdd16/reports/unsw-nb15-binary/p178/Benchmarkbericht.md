# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87644 | 0.88673 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87035 | 0.88048 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87035 | 0.88048 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87430 | 0.88485 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88120 | 0.89173 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.89511 | 0.90690 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87644 | 0.88673 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87644 | 0.88673 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87081 | 0.88091 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87344 | 0.88359 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87644 | 0.88673 |
| 1 | unsw-nb15-binary | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87644 | 0.88673 |
| 2 | unsw-nb15-binary | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.40498 | 0.68062 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88170 | 0.89092 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86880 | 0.87880 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88170 | 0.89092 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88656 | 0.89620 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88286 | 0.89323 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87341 | 0.88347 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88170 | 0.89092 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88170 | 0.89092 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87643 | 0.88578 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88674 | 0.89632 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88179 | 0.89198 |
| 3 | unsw-nb15-binary | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.88170 | 0.89092 |
| 4 | unsw-nb15-binary | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84549 | 0.85600 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87898 | 0.88907 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.84549 | 0.85600 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87898 | 0.88907 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87898 | 0.88907 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87775 | 0.88834 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86984 | 0.88031 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87898 | 0.88907 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87898 | 0.88907 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.85703 | 0.86734 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87852 | 0.88851 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.87873 | 0.88977 |
| 5 | unsw-nb15-binary | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.86507 | 0.87498 |
| 6 | unsw-nb15-binary | neural_network | 456 | central | identity / 1 | 0.87942 | 0.88800 |
| 7 | unsw-nb15-binary | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.42069 | 0.67457 |
| 8 | unsw-nb15-binary | neural_network | 123 | central | identity / 1 | 0.87694 | 0.88549 |
| 9 | unsw-nb15-binary | neural_network | 42 | central | identity / 1 | 0.87303 | 0.88145 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 9 | paired | +0.00340 | +0.00529 |
| 1 | best_party | 9 | paired | -0.00269 | -0.00096 |
| 1 | cost_aware | 9 | paired | -0.00269 | -0.00096 |
| 1 | diversity_selection | 9 | paired | +0.00127 | +0.00340 |
| 1 | dynamic_selection | 9 | paired | +0.00817 | +0.01028 |
| 1 | equal_weights | 9 | paired | +0.02207 | +0.02545 |
| 1 | exhaustive_selection | 9 | paired | +0.00340 | +0.00529 |
| 1 | forward_selection | 9 | paired | +0.00340 | +0.00529 |
| 1 | learned_weights | 9 | paired | -0.00222 | -0.00054 |
| 1 | stacking | 9 | paired | +0.00041 | +0.00214 |
| 1 | threshold | 9 | paired | +0.00340 | +0.00529 |
| 1 | top_k | 9 | paired | +0.00340 | +0.00529 |
| 2 | – | 9 | paired | -0.46805 | -0.20083 |
| 3 | backward_elimination | 8 | paired | +0.00476 | +0.00542 |
| 3 | best_party | 8 | paired | -0.00814 | -0.00670 |
| 3 | cost_aware | 8 | paired | +0.00476 | +0.00542 |
| 3 | diversity_selection | 8 | paired | +0.00962 | +0.01071 |
| 3 | dynamic_selection | 8 | paired | +0.00593 | +0.00773 |
| 3 | equal_weights | 8 | paired | -0.00352 | -0.00202 |
| 3 | exhaustive_selection | 8 | paired | +0.00476 | +0.00542 |
| 3 | forward_selection | 8 | paired | +0.00476 | +0.00542 |
| 3 | learned_weights | 8 | paired | -0.00051 | +0.00029 |
| 3 | stacking | 8 | paired | +0.00980 | +0.01082 |
| 3 | threshold | 8 | paired | +0.00485 | +0.00649 |
| 3 | top_k | 8 | paired | +0.00476 | +0.00542 |
| 4 | – | 6 | paired | -0.03393 | -0.03200 |
| 5 | backward_elimination | 6 | paired | -0.00044 | +0.00107 |
| 5 | best_party | 6 | paired | -0.03393 | -0.03200 |
| 5 | cost_aware | 6 | paired | -0.00044 | +0.00107 |
| 5 | diversity_selection | 6 | paired | -0.00044 | +0.00107 |
| 5 | dynamic_selection | 6 | paired | -0.00167 | +0.00034 |
| 5 | equal_weights | 6 | paired | -0.00958 | -0.00769 |
| 5 | exhaustive_selection | 6 | paired | -0.00044 | +0.00107 |
| 5 | forward_selection | 6 | paired | -0.00044 | +0.00107 |
| 5 | learned_weights | 6 | paired | -0.02239 | -0.02066 |
| 5 | stacking | 6 | paired | -0.00090 | +0.00051 |
| 5 | threshold | 6 | paired | -0.00069 | +0.00177 |
| 5 | top_k | 6 | paired | -0.01435 | -0.01303 |
| 7 | – | 8 | paired | -0.45625 | -0.21093 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00258 | +0.00393 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00299 | +0.00525 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00258 | +0.00393 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00252 | +0.00452 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00258 | +0.00393 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00414 | +0.00612 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.31941 | -0.14792 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00055 | +0.00184 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00348 | +0.00506 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00206 | -0.00077 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | +0.00311 | +0.00449 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01492 | -0.01322 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.00837 | -0.00697 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 269.3584 | – | backward_elimination 2.3190, best_party 0.6414, cost_aware 0.4323, diversity_selection 1.1586, dynamic_selection 4.7848, equal_weights 3.5399, exhaustive_selection 1.8291, forward_selection 1.4317, learned_weights 4.1983, stacking 3.5971, threshold 1.7917, top_k 1.8812 | 27136000 | – |
| 2 | – | – | 0.0358 | 0.5228 | – | 3956736 | – |
| 3 | – | – | 474.5028 | – | backward_elimination 1.2049, best_party 0.5937, cost_aware 0.9764, diversity_selection 2.2993, dynamic_selection 3.0034, equal_weights 3.9243, exhaustive_selection 1.1351, forward_selection 1.1044, learned_weights 4.1254, stacking 3.5717, threshold 2.5437, top_k 1.1446 | 23130112 | – |
| 4 | – | – | 0.0839 | 0.5019 | – | 2674688 | – |
| 5 | – | – | 537.9922 | – | backward_elimination 1.3142, best_party 0.4895, cost_aware 1.2076, diversity_selection 0.7965, dynamic_selection 4.3269, equal_weights 5.3644, exhaustive_selection 0.7895, forward_selection 0.6180, learned_weights 4.0512, stacking 3.1260, threshold 1.8350, top_k 1.4739 | 26357760 | – |
| 6 | – | – | 169.6167 | 2.2804 | – | – | – |
| 7 | – | – | 0.0367 | 0.9756 | – | 2904064 | – |
| 8 | – | – | 160.6103 | 1.9882 | – | – | – |
| 9 | – | – | 159.1349 | 1.6944 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
