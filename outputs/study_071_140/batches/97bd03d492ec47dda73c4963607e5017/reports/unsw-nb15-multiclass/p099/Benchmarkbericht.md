# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.29691 | 0.67454 |
| 2 | unsw-nb15-multiclass | linear_svm | 42 | central | identity / 1 | 0.33929 | 0.70937 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27506 | 0.65875 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30307 | 0.68536 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32396 | 0.69098 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35167 | 0.71241 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 3 | unsw-nb15-multiclass | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 4 | unsw-nb15-multiclass | linear_svm | 456 | central | identity / 1 | 0.34041 | 0.70772 |
| 5 | unsw-nb15-multiclass | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.32468 | 0.69096 |
| 6 | unsw-nb15-multiclass | linear_svm | 123 | central | identity / 1 | 0.34022 | 0.70797 |
| 7 | unsw-nb15-multiclass | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.29691 | 0.67454 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.29691 | 0.67454 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.25170 | 0.63865 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30615 | 0.68793 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33539 | 0.72040 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.29691 | 0.67454 |
| 8 | unsw-nb15-multiclass | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.31413 | 0.69829 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27854 | 0.66829 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.30619 | 0.69165 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33337 | 0.68827 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33362 | 0.72496 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |
| 9 | unsw-nb15-multiclass | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.33344 | 0.68767 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.04331 | -0.03343 |
| 3 | backward_elimination | 2 | paired | -0.01461 | -0.01841 |
| 3 | best_party | 2 | paired | -0.01461 | -0.01841 |
| 3 | cost_aware | 2 | paired | -0.01461 | -0.01841 |
| 3 | diversity_selection | 2 | paired | -0.01461 | -0.01841 |
| 3 | dynamic_selection | 2 | paired | -0.06423 | -0.05062 |
| 3 | equal_weights | 2 | paired | -0.03622 | -0.02400 |
| 3 | exhaustive_selection | 2 | paired | -0.01461 | -0.01841 |
| 3 | forward_selection | 2 | paired | -0.01461 | -0.01841 |
| 3 | learned_weights | 2 | paired | -0.01533 | -0.01838 |
| 3 | stacking | 2 | paired | +0.01238 | +0.00305 |
| 3 | threshold | 2 | paired | -0.01461 | -0.01841 |
| 3 | top_k | 2 | paired | -0.01461 | -0.01841 |
| 5 | – | 2 | paired | -0.01461 | -0.01841 |
| 7 | – | 4 | paired | -0.00697 | -0.02005 |
| 8 | backward_elimination | 6 | paired | -0.02609 | -0.00968 |
| 8 | best_party | 6 | paired | -0.04331 | -0.03343 |
| 8 | cost_aware | 6 | paired | -0.04331 | -0.03343 |
| 8 | diversity_selection | 6 | paired | -0.02609 | -0.00968 |
| 8 | dynamic_selection | 6 | paired | -0.08852 | -0.06932 |
| 8 | equal_weights | 6 | paired | -0.02609 | -0.00968 |
| 8 | exhaustive_selection | 6 | paired | -0.02609 | -0.00968 |
| 8 | forward_selection | 6 | paired | -0.02609 | -0.00968 |
| 8 | learned_weights | 6 | paired | -0.03407 | -0.02004 |
| 8 | stacking | 6 | paired | -0.00483 | +0.01243 |
| 8 | threshold | 6 | paired | -0.04331 | -0.03343 |
| 8 | top_k | 6 | paired | -0.02609 | -0.00968 |
| 9 | backward_elimination | 4 | paired | -0.00697 | -0.02005 |
| 9 | best_party | 4 | paired | -0.00697 | -0.02005 |
| 9 | cost_aware | 4 | paired | -0.00697 | -0.02005 |
| 9 | diversity_selection | 4 | paired | -0.00697 | -0.02005 |
| 9 | dynamic_selection | 4 | paired | -0.06187 | -0.03943 |
| 9 | equal_weights | 4 | paired | -0.03423 | -0.01607 |
| 9 | exhaustive_selection | 4 | paired | -0.00697 | -0.02005 |
| 9 | forward_selection | 4 | paired | -0.00697 | -0.02005 |
| 9 | learned_weights | 4 | paired | -0.00704 | -0.01945 |
| 9 | stacking | 4 | paired | -0.00679 | +0.01725 |
| 9 | threshold | 4 | paired | -0.00697 | -0.02005 |
| 9 | top_k | 4 | paired | -0.00697 | -0.02005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.07154 | -0.05312 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02163 | -0.02396 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03218 | -0.01658 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02163 | -0.02396 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02163 | -0.02396 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02163 | -0.02396 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01589 | -0.01605 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01589 | -0.01605 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00025 | +0.01091 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01881 | -0.01929 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01589 | -0.01605 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01589 | -0.01605 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01589 | -0.01605 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0143 | 0.5344 | – | – | – |
| 2 | – | – | 182.3751 | 0.5507 | – | – | – |
| 3 | – | – | 101.0333 | – | backward_elimination 0.5278, best_party 0.4892, cost_aware 0.4231, diversity_selection 0.4282, dynamic_selection 0.8493, equal_weights 0.7943, exhaustive_selection 0.3984, forward_selection 0.4435, learned_weights 0.8547, stacking 0.8944, threshold 0.4178, top_k 0.4193 | – | – |
| 4 | – | – | 152.9716 | 0.5790 | – | – | – |
| 5 | – | – | 0.0163 | 0.5340 | – | – | – |
| 6 | – | – | 115.0021 | 0.5362 | – | – | – |
| 7 | – | – | 0.0142 | 0.5847 | – | – | – |
| 8 | – | – | 145.3153 | – | backward_elimination 0.8032, best_party 0.4301, cost_aware 0.4521, diversity_selection 0.8950, dynamic_selection 0.8724, equal_weights 0.8732, exhaustive_selection 0.8897, forward_selection 0.8431, learned_weights 0.8849, stacking 0.9004, threshold 0.4368, top_k 0.8622 | – | – |
| 9 | – | – | 78.5249 | – | backward_elimination 0.4346, best_party 0.4343, cost_aware 0.4382, diversity_selection 0.4279, dynamic_selection 0.8993, equal_weights 0.8807, exhaustive_selection 0.4326, forward_selection 0.4329, learned_weights 0.8442, stacking 0.8633, threshold 0.4337, top_k 0.4207 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
