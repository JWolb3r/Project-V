# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31927 | 0.57292 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35805 | 0.58442 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35842 | 0.58388 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40111 | 0.59143 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35805 | 0.58442 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37337 | 0.57663 |
| 2 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.34218 | 0.56328 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31232 | 0.56503 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35401 | 0.58089 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35572 | 0.58162 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40708 | 0.59170 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35401 | 0.58089 |
| 3 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37120 | 0.57888 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.31729 | 0.56968 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35706 | 0.58402 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.37828 | 0.59023 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.40784 | 0.59333 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 4 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38729 | 0.58693 |
| 5 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 6 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.36177 | 0.57559 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 9 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.35258 | 0.56665 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.02265 | -0.01357 |
| 1 | best_party | 8 | paired | -0.02265 | -0.01357 |
| 1 | cost_aware | 8 | paired | -0.02265 | -0.01357 |
| 1 | diversity_selection | 8 | paired | -0.02265 | -0.01357 |
| 1 | dynamic_selection | 8 | paired | -0.07674 | -0.01727 |
| 1 | equal_weights | 8 | paired | -0.03796 | -0.00577 |
| 1 | exhaustive_selection | 8 | paired | -0.02265 | -0.01357 |
| 1 | forward_selection | 8 | paired | -0.02265 | -0.01357 |
| 1 | learned_weights | 8 | paired | -0.03759 | -0.00632 |
| 1 | stacking | 8 | paired | +0.00510 | +0.00123 |
| 1 | threshold | 8 | paired | -0.03796 | -0.00577 |
| 1 | top_k | 8 | paired | -0.02265 | -0.01357 |
| 2 | – | 6 | paired | -0.05158 | -0.02902 |
| 3 | backward_elimination | 5 | paired | -0.02433 | -0.00988 |
| 3 | best_party | 5 | paired | -0.02433 | -0.00988 |
| 3 | cost_aware | 5 | paired | -0.02433 | -0.00988 |
| 3 | diversity_selection | 5 | paired | -0.02433 | -0.00988 |
| 3 | dynamic_selection | 5 | paired | -0.08320 | -0.02373 |
| 3 | equal_weights | 5 | paired | -0.04151 | -0.00788 |
| 3 | exhaustive_selection | 5 | paired | -0.02433 | -0.00988 |
| 3 | forward_selection | 5 | paired | -0.02433 | -0.00988 |
| 3 | learned_weights | 5 | paired | -0.03980 | -0.00714 |
| 3 | stacking | 5 | paired | +0.01155 | +0.00294 |
| 3 | threshold | 5 | paired | -0.04151 | -0.00788 |
| 3 | top_k | 5 | paired | -0.02433 | -0.00988 |
| 4 | backward_elimination | 6 | paired | -0.00646 | -0.00537 |
| 4 | best_party | 6 | paired | -0.00646 | -0.00537 |
| 4 | cost_aware | 6 | paired | -0.00646 | -0.00537 |
| 4 | diversity_selection | 6 | paired | -0.00646 | -0.00537 |
| 4 | dynamic_selection | 6 | paired | -0.07647 | -0.02261 |
| 4 | equal_weights | 6 | paired | -0.03669 | -0.00828 |
| 4 | exhaustive_selection | 6 | paired | -0.00646 | -0.00537 |
| 4 | forward_selection | 6 | paired | -0.00646 | -0.00537 |
| 4 | learned_weights | 6 | paired | -0.01548 | -0.00207 |
| 4 | stacking | 6 | paired | +0.01409 | +0.00103 |
| 4 | threshold | 6 | paired | -0.00646 | -0.00537 |
| 4 | top_k | 6 | paired | -0.00646 | -0.00537 |
| 7 | – | 8 | paired | -0.03424 | -0.01461 |
| 9 | – | 5 | paired | -0.04295 | -0.02212 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02865 | -0.00634 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01025 | +0.00173 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04292 | -0.02191 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03096 | -0.00518 |
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07880 | -0.02121 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.03872 | -0.00731 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01781 | -0.00961 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.5542 | – | backward_elimination 0.2096, best_party 0.1884, cost_aware 0.1922, diversity_selection 0.2048, dynamic_selection 0.4015, equal_weights 0.3928, exhaustive_selection 0.2010, forward_selection 0.2145, learned_weights 0.4475, stacking 0.3911, threshold 0.3858, top_k 0.1975 | – | – |
| 2 | – | – | 0.0214 | 0.2130 | – | – | – |
| 3 | – | – | 11.3299 | – | backward_elimination 0.1949, best_party 0.2025, cost_aware 0.1899, diversity_selection 0.2015, dynamic_selection 0.3974, equal_weights 0.4036, exhaustive_selection 0.2015, forward_selection 0.1937, learned_weights 0.3994, stacking 0.4068, threshold 0.3971, top_k 0.2018 | – | – |
| 4 | – | – | 11.6907 | – | backward_elimination 0.2091, best_party 0.2044, cost_aware 0.2041, diversity_selection 0.1969, dynamic_selection 0.3919, equal_weights 0.4110, exhaustive_selection 0.2111, forward_selection 0.2025, learned_weights 0.3989, stacking 0.4037, threshold 0.2086, top_k 0.1996 | – | – |
| 5 | – | – | 10.9204 | 0.3047 | – | – | – |
| 6 | – | – | 11.6310 | 0.2883 | – | – | – |
| 7 | – | – | 0.0202 | 0.2237 | – | – | – |
| 8 | – | – | 15.2206 | 0.7774 | – | – | – |
| 9 | – | – | 0.0142 | 0.2386 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
