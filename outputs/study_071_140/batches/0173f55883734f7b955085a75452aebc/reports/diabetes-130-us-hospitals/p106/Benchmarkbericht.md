# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29715 | 0.55150 |
| 2 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31396 | 0.55299 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28193 | 0.55894 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29672 | 0.56402 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31367 | 0.56619 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38608 | 0.58126 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31345 | 0.56747 |
| 3 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33079 | 0.56008 |
| 4 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 5 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32410 | 0.56559 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27953 | 0.55534 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28881 | 0.55833 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31614 | 0.56577 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38908 | 0.58245 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31531 | 0.56557 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34283 | 0.57061 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28141 | 0.55886 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29508 | 0.56202 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31060 | 0.56636 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.38216 | 0.58304 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31181 | 0.56300 |
| 8 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32903 | 0.56532 |
| 9 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.06991 | -0.02606 |
| 2 | – | 7 | paired | -0.05256 | -0.02721 |
| 3 | backward_elimination | 9 | paired | -0.03211 | -0.02133 |
| 3 | best_party | 9 | paired | -0.03211 | -0.02133 |
| 3 | cost_aware | 9 | paired | -0.03211 | -0.02133 |
| 3 | diversity_selection | 9 | paired | -0.03211 | -0.02133 |
| 3 | dynamic_selection | 9 | paired | -0.08098 | -0.02246 |
| 3 | equal_weights | 9 | paired | -0.06619 | -0.01739 |
| 3 | exhaustive_selection | 9 | paired | -0.03211 | -0.02133 |
| 3 | forward_selection | 9 | paired | -0.03211 | -0.02133 |
| 3 | learned_weights | 9 | paired | -0.04924 | -0.01522 |
| 3 | stacking | 9 | paired | +0.02317 | -0.00015 |
| 3 | threshold | 9 | paired | -0.04946 | -0.01394 |
| 3 | top_k | 9 | paired | -0.03211 | -0.02133 |
| 5 | – | 9 | paired | -0.03881 | -0.01581 |
| 6 | backward_elimination | 7 | paired | -0.02369 | -0.00959 |
| 6 | best_party | 7 | paired | -0.02369 | -0.00959 |
| 6 | cost_aware | 7 | paired | -0.02369 | -0.00959 |
| 6 | diversity_selection | 7 | paired | -0.02369 | -0.00959 |
| 6 | dynamic_selection | 7 | paired | -0.08699 | -0.02486 |
| 6 | equal_weights | 7 | paired | -0.07771 | -0.02187 |
| 6 | exhaustive_selection | 7 | paired | -0.02369 | -0.00959 |
| 6 | forward_selection | 7 | paired | -0.02369 | -0.00959 |
| 6 | learned_weights | 7 | paired | -0.05038 | -0.01444 |
| 6 | stacking | 7 | paired | +0.02255 | +0.00225 |
| 6 | threshold | 7 | paired | -0.05121 | -0.01463 |
| 6 | top_k | 7 | paired | -0.02369 | -0.00959 |
| 8 | backward_elimination | 4 | paired | -0.03803 | -0.01224 |
| 8 | best_party | 4 | paired | -0.03803 | -0.01224 |
| 8 | cost_aware | 4 | paired | -0.03803 | -0.01224 |
| 8 | diversity_selection | 4 | paired | -0.03803 | -0.01224 |
| 8 | dynamic_selection | 4 | paired | -0.08565 | -0.01871 |
| 8 | equal_weights | 4 | paired | -0.07198 | -0.01555 |
| 8 | exhaustive_selection | 4 | paired | -0.03803 | -0.01224 |
| 8 | forward_selection | 4 | paired | -0.03803 | -0.01224 |
| 8 | learned_weights | 4 | paired | -0.05646 | -0.01120 |
| 8 | stacking | 4 | paired | +0.01510 | +0.00548 |
| 8 | threshold | 4 | paired | -0.05525 | -0.01456 |
| 8 | top_k | 4 | paired | -0.03803 | -0.01224 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02028 | +0.00253 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07196 | -0.01827 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05203 | -0.01362 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08454 | -0.02201 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05198 | -0.01438 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05376 | -0.02303 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03128 | -0.01439 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0118 | 0.1132 | – | – | – |
| 2 | – | – | 0.0123 | 0.1140 | – | – | – |
| 3 | – | – | 7.9843 | – | backward_elimination 0.0835, best_party 0.0736, cost_aware 0.0731, diversity_selection 0.0711, dynamic_selection 0.2206, equal_weights 0.2106, exhaustive_selection 0.0715, forward_selection 0.0719, learned_weights 0.2141, stacking 0.2302, threshold 0.1584, top_k 0.0802 | – | – |
| 4 | – | – | 16.3218 | 0.2258 | – | – | – |
| 5 | – | – | 0.0104 | 0.1080 | – | – | – |
| 6 | – | – | 8.5098 | – | backward_elimination 0.0786, best_party 0.0768, cost_aware 0.0758, diversity_selection 0.0783, dynamic_selection 0.2249, equal_weights 0.2329, exhaustive_selection 0.0858, forward_selection 0.0863, learned_weights 0.2480, stacking 0.2484, threshold 0.1696, top_k 0.0873 | – | – |
| 7 | – | – | 15.8261 | 0.2036 | – | – | – |
| 8 | – | – | 8.9539 | – | backward_elimination 0.0977, best_party 0.0854, cost_aware 0.0871, diversity_selection 0.0865, dynamic_selection 0.2497, equal_weights 0.2464, exhaustive_selection 0.0896, forward_selection 0.0852, learned_weights 0.2473, stacking 0.2423, threshold 0.1684, top_k 0.0893 | – | – |
| 9 | – | – | 16.8509 | 0.2352 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
