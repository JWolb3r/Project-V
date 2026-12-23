# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | naive_bayes | 123 | central | identity / 1 | 0.53229 | 0.61304 |
| 2 | otto-group | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42921 | 0.49386 |
| 2 | otto-group | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34728 | 0.43229 |
| 2 | otto-group | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43294 | 0.50024 |
| 2 | otto-group | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43294 | 0.50024 |
| 2 | otto-group | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47875 | 0.64084 |
| 2 | otto-group | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42921 | 0.49386 |
| 2 | otto-group | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43294 | 0.50024 |
| 2 | otto-group | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43294 | 0.50024 |
| 2 | otto-group | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42244 | 0.49055 |
| 2 | otto-group | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57441 | 0.68843 |
| 2 | otto-group | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42921 | 0.49386 |
| 2 | otto-group | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43294 | 0.50024 |
| 3 | otto-group | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.40120 | 0.49919 |
| 3 | otto-group | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46967 | 0.64294 |
| 3 | otto-group | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.42670 | 0.50178 |
| 3 | otto-group | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44123 | 0.52165 |
| 3 | otto-group | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56120 | 0.68633 |
| 3 | otto-group | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 3 | otto-group | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.44943 | 0.53499 |
| 4 | otto-group | naive_bayes | 42 | central | identity / 1 | 0.53098 | 0.61353 |
| 5 | otto-group | naive_bayes | 456 | central | identity / 1 | 0.53831 | 0.61716 |
| 6 | otto-group | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31567 | 0.35181 |
| 7 | otto-group | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43401 | 0.49653 |
| 7 | otto-group | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.38406 | 0.46590 |
| 7 | otto-group | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43805 | 0.53741 |
| 7 | otto-group | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43805 | 0.53741 |
| 7 | otto-group | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46098 | 0.63001 |
| 7 | otto-group | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43401 | 0.49653 |
| 7 | otto-group | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43401 | 0.49653 |
| 7 | otto-group | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43805 | 0.53741 |
| 7 | otto-group | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43747 | 0.51850 |
| 7 | otto-group | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57775 | 0.69053 |
| 7 | otto-group | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43805 | 0.53741 |
| 7 | otto-group | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.43401 | 0.49653 |
| 8 | otto-group | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31515 | 0.36611 |
| 9 | otto-group | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34728 | 0.43229 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.10308 | -0.11918 |
| 2 | best_party | 1 | paired | -0.18501 | -0.18075 |
| 2 | cost_aware | 1 | paired | -0.09935 | -0.11280 |
| 2 | diversity_selection | 1 | paired | -0.09935 | -0.11280 |
| 2 | dynamic_selection | 1 | paired | -0.05354 | +0.02780 |
| 2 | equal_weights | 1 | paired | -0.10308 | -0.11918 |
| 2 | exhaustive_selection | 1 | paired | -0.09935 | -0.11280 |
| 2 | forward_selection | 1 | paired | -0.09935 | -0.11280 |
| 2 | learned_weights | 1 | paired | -0.10985 | -0.12250 |
| 2 | stacking | 1 | paired | +0.04212 | +0.07539 |
| 2 | threshold | 1 | paired | -0.10308 | -0.11918 |
| 2 | top_k | 1 | paired | -0.09935 | -0.11280 |
| 3 | backward_elimination | 4 | paired | -0.08155 | -0.07854 |
| 3 | best_party | 4 | paired | -0.12978 | -0.11433 |
| 3 | cost_aware | 4 | paired | -0.08155 | -0.07854 |
| 3 | diversity_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | dynamic_selection | 4 | paired | -0.06131 | +0.02941 |
| 3 | equal_weights | 4 | paired | -0.10428 | -0.11175 |
| 3 | exhaustive_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | forward_selection | 4 | paired | -0.08155 | -0.07854 |
| 3 | learned_weights | 4 | paired | -0.08976 | -0.09187 |
| 3 | stacking | 4 | paired | +0.03022 | +0.07280 |
| 3 | threshold | 4 | paired | -0.08155 | -0.07854 |
| 3 | top_k | 4 | paired | -0.08155 | -0.07854 |
| 6 | – | 5 | paired | -0.22264 | -0.26535 |
| 7 | backward_elimination | 5 | paired | -0.10430 | -0.12064 |
| 7 | best_party | 5 | paired | -0.15425 | -0.15126 |
| 7 | cost_aware | 5 | paired | -0.10027 | -0.07975 |
| 7 | diversity_selection | 5 | paired | -0.10027 | -0.07975 |
| 7 | dynamic_selection | 5 | paired | -0.07734 | +0.01285 |
| 7 | equal_weights | 5 | paired | -0.10430 | -0.12064 |
| 7 | exhaustive_selection | 5 | paired | -0.10430 | -0.12064 |
| 7 | forward_selection | 5 | paired | -0.10027 | -0.07975 |
| 7 | learned_weights | 5 | paired | -0.10084 | -0.09866 |
| 7 | stacking | 5 | paired | +0.03944 | +0.07337 |
| 7 | threshold | 5 | paired | -0.10027 | -0.07975 |
| 7 | top_k | 5 | paired | -0.10430 | -0.12064 |
| 8 | – | 4 | paired | -0.21583 | -0.24741 |
| 9 | – | 1 | paired | -0.18501 | -0.18075 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.20783 | -0.23117 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03726 | +0.07385 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10389 | -0.11719 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09497 | -0.09249 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10015 | -0.10434 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06406 | +0.02335 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09507 | -0.10399 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09507 | -0.10399 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15635 | -0.14878 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09373 | -0.09036 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09631 | -0.10612 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4231 | 0.3294 | – | – | – |
| 2 | – | – | 0.6335 | – | backward_elimination 0.4336, best_party 0.1386, cost_aware 0.2161, diversity_selection 0.2337, dynamic_selection 0.4301, equal_weights 0.4122, exhaustive_selection 0.2573, forward_selection 0.3256, learned_weights 0.4274, stacking 0.3703, threshold 0.4313, top_k 0.2194 | 11649024 | – |
| 3 | – | – | 0.6584 | – | backward_elimination 0.2466, best_party 0.0827, cost_aware 0.2579, diversity_selection 0.2216, dynamic_selection 0.3566, equal_weights 0.3311, exhaustive_selection 0.1999, forward_selection 0.2189, learned_weights 0.3783, stacking 0.3121, threshold 0.2093, top_k 0.2904 | 13283328 | – |
| 4 | – | – | 0.6076 | 0.3687 | – | – | – |
| 5 | – | – | 0.4120 | 0.3287 | – | – | – |
| 6 | – | – | 0.0313 | 0.1176 | – | 1515520 | – |
| 7 | – | – | 0.7450 | – | backward_elimination 0.4090, best_party 0.0632, cost_aware 0.2068, diversity_selection 0.2903, dynamic_selection 0.4390, equal_weights 0.4028, exhaustive_selection 0.3314, forward_selection 0.2351, learned_weights 0.4618, stacking 0.5705, threshold 0.3107, top_k 0.4901 | 11210752 | – |
| 8 | – | – | 0.0435 | 0.1045 | – | 3608576 | – |
| 9 | – | – | 0.0247 | 0.1370 | – | 2240512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
