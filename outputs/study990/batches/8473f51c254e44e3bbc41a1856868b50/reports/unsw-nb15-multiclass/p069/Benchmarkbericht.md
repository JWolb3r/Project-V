# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36967 | 0.71025 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36328 | 0.72787 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42702 | 0.75713 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 1 | unsw-nb15-multiclass | random_forest | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35930 | 0.72311 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36034 | 0.73403 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.43188 | 0.75483 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 2 | unsw-nb15-multiclass | random_forest | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 3 | unsw-nb15-multiclass | random_forest | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41249 | 0.74629 |
| 4 | unsw-nb15-multiclass | random_forest | 456 | central | identity / 1 | 0.38584 | 0.74403 |
| 5 | unsw-nb15-multiclass | random_forest | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41507 | 0.74531 |
| 6 | unsw-nb15-multiclass | random_forest | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 7 | unsw-nb15-multiclass | random_forest | 42 | central | identity / 1 | 0.37582 | 0.74523 |
| 8 | unsw-nb15-multiclass | random_forest | 123 | central | identity / 1 | 0.38038 | 0.74496 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.35870 | 0.72496 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36255 | 0.73407 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.43477 | 0.75601 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.36255 | 0.73407 |
| 9 | unsw-nb15-multiclass | random_forest | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.41625 | 0.74870 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 4 | paired | +0.02665 | +0.00226 |
| 1 | best_party | 4 | paired | +0.02665 | +0.00226 |
| 1 | cost_aware | 4 | paired | +0.02665 | +0.00226 |
| 1 | diversity_selection | 4 | paired | +0.02665 | +0.00226 |
| 1 | dynamic_selection | 4 | paired | -0.01617 | -0.03378 |
| 1 | equal_weights | 4 | paired | -0.02257 | -0.01616 |
| 1 | exhaustive_selection | 4 | paired | +0.02665 | +0.00226 |
| 1 | forward_selection | 4 | paired | +0.02665 | +0.00226 |
| 1 | learned_weights | 4 | paired | +0.02665 | +0.00226 |
| 1 | stacking | 4 | paired | +0.04118 | +0.01310 |
| 1 | threshold | 4 | paired | +0.02665 | +0.00226 |
| 1 | top_k | 4 | paired | +0.02665 | +0.00226 |
| 2 | backward_elimination | 7 | paired | +0.03925 | +0.00007 |
| 2 | best_party | 7 | paired | +0.03925 | +0.00007 |
| 2 | cost_aware | 7 | paired | +0.03925 | +0.00007 |
| 2 | diversity_selection | 7 | paired | +0.03925 | +0.00007 |
| 2 | dynamic_selection | 7 | paired | -0.01652 | -0.02212 |
| 2 | equal_weights | 7 | paired | -0.01548 | -0.01121 |
| 2 | exhaustive_selection | 7 | paired | +0.03925 | +0.00007 |
| 2 | forward_selection | 7 | paired | +0.03925 | +0.00007 |
| 2 | learned_weights | 7 | paired | +0.03925 | +0.00007 |
| 2 | stacking | 7 | paired | +0.05606 | +0.00959 |
| 2 | threshold | 7 | paired | +0.03925 | +0.00007 |
| 2 | top_k | 7 | paired | +0.03925 | +0.00007 |
| 3 | – | 4 | paired | +0.02665 | +0.00226 |
| 5 | – | 7 | paired | +0.03925 | +0.00007 |
| 6 | – | 8 | paired | +0.03586 | +0.00374 |
| 9 | backward_elimination | 8 | paired | +0.03586 | +0.00374 |
| 9 | best_party | 8 | paired | +0.03586 | +0.00374 |
| 9 | cost_aware | 8 | paired | +0.03586 | +0.00374 |
| 9 | diversity_selection | 8 | paired | +0.03586 | +0.00374 |
| 9 | dynamic_selection | 8 | paired | -0.02168 | -0.02000 |
| 9 | equal_weights | 8 | paired | -0.01783 | -0.01089 |
| 9 | exhaustive_selection | 8 | paired | +0.03586 | +0.00374 |
| 9 | forward_selection | 8 | paired | +0.03586 | +0.00374 |
| 9 | learned_weights | 8 | paired | +0.03586 | +0.00374 |
| 9 | stacking | 8 | paired | +0.05439 | +0.01105 |
| 9 | threshold | 8 | paired | -0.01783 | -0.01089 |
| 9 | top_k | 8 | paired | +0.03586 | +0.00374 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01863 | -0.01275 |
| random_forest | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.01813 | -0.02530 |
| random_forest | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.01602 | -0.00285 |
| random_forest | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.05054 | +0.01125 |
| random_forest | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |
| random_forest | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.03392 | +0.00203 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 18.0268 | – | backward_elimination 3.5153, best_party 3.2336, cost_aware 3.4120, diversity_selection 3.2173, dynamic_selection 7.3063, equal_weights 7.1535, exhaustive_selection 4.5030, forward_selection 3.6349, learned_weights 6.6358, stacking 6.9464, threshold 3.1702, top_k 3.3173 | 25387008 | – |
| 2 | – | – | 20.0292 | – | backward_elimination 4.3349, best_party 3.4588, cost_aware 3.1420, diversity_selection 3.1746, dynamic_selection 5.8242, equal_weights 5.2519, exhaustive_selection 2.8717, forward_selection 3.0228, learned_weights 5.3166, stacking 5.2069, threshold 2.7224, top_k 2.7098 | 25800704 | – |
| 3 | – | – | 0.3000 | 4.5729 | – | 3555328 | – |
| 4 | – | – | 11.8643 | 4.9307 | – | – | – |
| 5 | – | – | 0.2840 | 4.3368 | – | 3657728 | – |
| 6 | – | – | 0.2932 | 4.4665 | – | 3825664 | – |
| 7 | – | – | 12.9516 | 5.3856 | – | – | – |
| 8 | – | – | 12.1296 | 4.9424 | – | – | – |
| 9 | – | – | 18.8529 | – | backward_elimination 2.9432, best_party 2.5234, cost_aware 2.5482, diversity_selection 2.4746, dynamic_selection 4.8479, equal_weights 4.6076, exhaustive_selection 2.3702, forward_selection 2.4432, learned_weights 4.7176, stacking 4.6336, threshold 4.4960, top_k 2.0745 | 23752704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
