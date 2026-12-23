# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89219 | 0.90152 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90847 | 0.91712 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90782 | 0.91638 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90198 | 0.91025 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90786 | 0.91592 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90782 | 0.91638 |
| 1 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90157 | 0.90982 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88082 | 0.89029 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90557 | 0.91361 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89945 | 0.90813 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90660 | 0.91497 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90557 | 0.91361 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90778 | 0.91642 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90458 | 0.91307 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90557 | 0.91361 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90557 | 0.91361 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90606 | 0.91413 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90874 | 0.91675 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90458 | 0.91307 |
| 4 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90557 | 0.91361 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89768 | 0.90648 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88082 | 0.89029 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89840 | 0.90753 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89768 | 0.90648 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90387 | 0.91343 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90288 | 0.91257 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89768 | 0.90648 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89768 | 0.90648 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89031 | 0.89920 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90007 | 0.90876 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.90288 | 0.91257 |
| 6 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.89768 | 0.90648 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88000 | 0.89199 |
| 9 | unsw-nb15-binary | xgboost | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.88466 | 0.89412 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.01128 | +0.01133 |
| 1 | best_party | 5 | paired | +0.00190 | +0.00302 |
| 1 | cost_aware | 5 | paired | +0.01128 | +0.01133 |
| 1 | diversity_selection | 5 | paired | +0.01128 | +0.01133 |
| 1 | dynamic_selection | 5 | paired | +0.01818 | +0.01863 |
| 1 | equal_weights | 5 | paired | +0.01754 | +0.01789 |
| 1 | exhaustive_selection | 5 | paired | +0.01128 | +0.01133 |
| 1 | forward_selection | 5 | paired | +0.01128 | +0.01133 |
| 1 | learned_weights | 5 | paired | +0.01169 | +0.01175 |
| 1 | stacking | 5 | paired | +0.01758 | +0.01742 |
| 1 | threshold | 5 | paired | +0.01754 | +0.01789 |
| 1 | top_k | 5 | paired | +0.01128 | +0.01133 |
| 3 | – | 2 | paired | -0.01000 | -0.00867 |
| 4 | backward_elimination | 7 | paired | +0.01563 | +0.01544 |
| 4 | best_party | 7 | paired | +0.00950 | +0.00997 |
| 4 | cost_aware | 7 | paired | +0.01666 | +0.01680 |
| 4 | diversity_selection | 7 | paired | +0.01563 | +0.01544 |
| 4 | dynamic_selection | 7 | paired | +0.01784 | +0.01826 |
| 4 | equal_weights | 7 | paired | +0.01463 | +0.01491 |
| 4 | exhaustive_selection | 7 | paired | +0.01563 | +0.01544 |
| 4 | forward_selection | 7 | paired | +0.01563 | +0.01544 |
| 4 | learned_weights | 7 | paired | +0.01611 | +0.01597 |
| 4 | stacking | 7 | paired | +0.01880 | +0.01858 |
| 4 | threshold | 7 | paired | +0.01463 | +0.01491 |
| 4 | top_k | 7 | paired | +0.01563 | +0.01544 |
| 6 | backward_elimination | 2 | paired | +0.00686 | +0.00752 |
| 6 | best_party | 2 | paired | -0.01000 | -0.00867 |
| 6 | cost_aware | 2 | paired | +0.00759 | +0.00857 |
| 6 | diversity_selection | 2 | paired | +0.00686 | +0.00752 |
| 6 | dynamic_selection | 2 | paired | +0.01305 | +0.01447 |
| 6 | equal_weights | 2 | paired | +0.01207 | +0.01361 |
| 6 | exhaustive_selection | 2 | paired | +0.00686 | +0.00752 |
| 6 | forward_selection | 2 | paired | +0.00686 | +0.00752 |
| 6 | learned_weights | 2 | paired | -0.00051 | +0.00024 |
| 6 | stacking | 2 | paired | +0.00925 | +0.00980 |
| 6 | threshold | 2 | paired | +0.01207 | +0.01361 |
| 6 | top_k | 2 | paired | +0.00686 | +0.00752 |
| 8 | – | 5 | paired | -0.01028 | -0.00650 |
| 9 | – | 7 | paired | -0.00529 | -0.00404 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01521 | +0.01527 |
| xgboost | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01126 | +0.01143 |
| xgboost | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00910 | +0.00932 |
| xgboost | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01126 | +0.01143 |
| xgboost | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.00047 | +0.00144 |
| xgboost | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01184 | +0.01223 |
| xgboost | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01474 | +0.01547 |
| xgboost | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01126 | +0.01143 |
| xgboost | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.00852 | -0.00641 |
| xgboost | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01474 | +0.01547 |
| xgboost | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01636 | +0.01712 |
| xgboost | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01126 | +0.01143 |
| xgboost | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | +0.01126 | +0.01143 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0432 | – | backward_elimination 3.2300, best_party 1.1940, cost_aware 2.2833, diversity_selection 2.1636, dynamic_selection 5.0414, equal_weights 5.3313, exhaustive_selection 2.9783, forward_selection 2.6810, learned_weights 8.2263, stacking 7.0478, threshold 8.4842, top_k 2.3976 | 25358336 | – |
| 2 | – | – | 6.5422 | 2.8069 | – | – | – |
| 3 | – | – | 0.1417 | 2.4715 | – | 4124672 | – |
| 4 | – | – | 6.9723 | – | backward_elimination 4.2923, best_party 2.0558, cost_aware 3.6014, diversity_selection 4.0009, dynamic_selection 7.4433, equal_weights 7.9624, exhaustive_selection 5.7252, forward_selection 4.5371, learned_weights 5.0895, stacking 6.7144, threshold 6.8527, top_k 4.9864 | 25317376 | – |
| 5 | – | – | 4.9189 | 2.1298 | – | – | – |
| 6 | – | – | 6.4932 | – | backward_elimination 5.1435, best_party 1.3537, cost_aware 2.6278, diversity_selection 5.3362, dynamic_selection 7.4484, equal_weights 7.7182, exhaustive_selection 4.3925, forward_selection 4.2119, learned_weights 7.0068, stacking 7.4519, threshold 8.8714, top_k 4.7596 | 24768512 | – |
| 7 | – | – | 6.3086 | 2.5421 | – | – | – |
| 8 | – | – | 0.0828 | 1.7076 | – | 4358144 | – |
| 9 | – | – | 0.0950 | 2.3049 | – | 3842048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
