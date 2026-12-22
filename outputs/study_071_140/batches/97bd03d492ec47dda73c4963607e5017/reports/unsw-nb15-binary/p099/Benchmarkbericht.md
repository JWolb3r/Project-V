# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | linear_svm | 456 | central | identity / 1 | 0.86618 | 0.87539 |
| 2 | unsw-nb15-binary | linear_svm | 123 | central | identity / 1 | 0.86601 | 0.87519 |
| 3 | unsw-nb15-binary | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86799 | 0.87882 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86799 | 0.87882 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86757 | 0.87805 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86843 | 0.87924 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86885 | 0.87939 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 4 | unsw-nb15-binary | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86717 | 0.87751 |
| 5 | unsw-nb15-binary | linear_svm | 42 | central | identity / 1 | 0.86584 | 0.87514 |
| 6 | unsw-nb15-binary | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86799 | 0.87882 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87470 | 0.88451 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85982 | 0.86940 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86959 | 0.87888 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87130 | 0.88066 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 7 | unsw-nb15-binary | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86953 | 0.87883 |
| 8 | unsw-nb15-binary | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87502 | 0.88627 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87502 | 0.88627 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87502 | 0.88627 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.86858 | 0.87920 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87488 | 0.88608 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.87004 | 0.88047 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |
| 9 | unsw-nb15-binary | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.85844 | 0.86840 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | +0.00369 | +0.00369 |
| 4 | backward_elimination | 1 | paired | +0.00100 | +0.00212 |
| 4 | best_party | 1 | paired | +0.00181 | +0.00343 |
| 4 | cost_aware | 1 | paired | +0.00181 | +0.00343 |
| 4 | diversity_selection | 1 | paired | +0.00100 | +0.00212 |
| 4 | dynamic_selection | 1 | paired | +0.00139 | +0.00266 |
| 4 | equal_weights | 1 | paired | +0.00100 | +0.00212 |
| 4 | exhaustive_selection | 1 | paired | +0.00100 | +0.00212 |
| 4 | forward_selection | 1 | paired | +0.00100 | +0.00212 |
| 4 | learned_weights | 1 | paired | +0.00225 | +0.00384 |
| 4 | stacking | 1 | paired | +0.00267 | +0.00400 |
| 4 | threshold | 1 | paired | +0.00100 | +0.00212 |
| 4 | top_k | 1 | paired | +0.00100 | +0.00212 |
| 6 | – | 1 | paired | +0.00181 | +0.00343 |
| 7 | backward_elimination | 5 | paired | +0.00369 | +0.00369 |
| 7 | best_party | 5 | paired | +0.00369 | +0.00369 |
| 7 | cost_aware | 5 | paired | +0.00369 | +0.00369 |
| 7 | diversity_selection | 5 | paired | +0.00369 | +0.00369 |
| 7 | dynamic_selection | 5 | paired | +0.00886 | +0.00936 |
| 7 | equal_weights | 5 | paired | -0.00602 | -0.00574 |
| 7 | exhaustive_selection | 5 | paired | +0.00369 | +0.00369 |
| 7 | forward_selection | 5 | paired | +0.00369 | +0.00369 |
| 7 | learned_weights | 5 | paired | +0.00375 | +0.00374 |
| 7 | stacking | 5 | paired | +0.00546 | +0.00552 |
| 7 | threshold | 5 | paired | +0.00369 | +0.00369 |
| 7 | top_k | 5 | paired | +0.00369 | +0.00369 |
| 8 | – | 2 | paired | +0.00901 | +0.01108 |
| 9 | backward_elimination | 2 | paired | -0.00756 | -0.00679 |
| 9 | best_party | 2 | paired | +0.00901 | +0.01108 |
| 9 | cost_aware | 2 | paired | +0.00901 | +0.01108 |
| 9 | diversity_selection | 2 | paired | -0.00756 | -0.00679 |
| 9 | dynamic_selection | 2 | paired | +0.00257 | +0.00400 |
| 9 | equal_weights | 2 | paired | -0.00756 | -0.00679 |
| 9 | exhaustive_selection | 2 | paired | -0.00756 | -0.00679 |
| 9 | forward_selection | 2 | paired | -0.00756 | -0.00679 |
| 9 | learned_weights | 2 | paired | +0.00887 | +0.01089 |
| 9 | stacking | 2 | paired | +0.00403 | +0.00528 |
| 9 | threshold | 2 | paired | -0.00756 | -0.00679 |
| 9 | top_k | 2 | paired | -0.00756 | -0.00679 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00420 | -0.00347 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00484 | +0.00607 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00496 | +0.00616 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00484 | +0.00607 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00427 | +0.00534 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00405 | +0.00493 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.00096 | -0.00033 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00484 | +0.00607 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.8633 | 0.4157 | – | – | – |
| 2 | – | – | 4.7815 | 0.4080 | – | – | – |
| 3 | – | – | 0.0144 | 0.4601 | – | – | – |
| 4 | – | – | 2.7297 | – | backward_elimination 0.6188, best_party 0.2922, cost_aware 0.2998, diversity_selection 0.5700, dynamic_selection 0.6544, equal_weights 0.5794, exhaustive_selection 0.5340, forward_selection 0.5333, learned_weights 0.5755, stacking 0.6371, threshold 0.6280, top_k 0.6642 | – | – |
| 5 | – | – | 10.1170 | 0.5150 | – | – | – |
| 6 | – | – | 0.0090 | 0.3705 | – | – | – |
| 7 | – | – | 4.0966 | – | backward_elimination 0.2933, best_party 0.3062, cost_aware 0.2730, diversity_selection 0.2544, dynamic_selection 0.5405, equal_weights 0.5260, exhaustive_selection 0.2851, forward_selection 0.2774, learned_weights 0.5433, stacking 0.5667, threshold 0.2988, top_k 0.2959 | – | – |
| 8 | – | – | 0.0092 | 0.3557 | – | – | – |
| 9 | – | – | 3.1659 | – | backward_elimination 0.5741, best_party 0.3076, cost_aware 0.3306, diversity_selection 0.5392, dynamic_selection 0.5641, equal_weights 0.5404, exhaustive_selection 0.5164, forward_selection 0.5601, learned_weights 0.5767, stacking 0.6376, threshold 0.5572, top_k 0.4958 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
