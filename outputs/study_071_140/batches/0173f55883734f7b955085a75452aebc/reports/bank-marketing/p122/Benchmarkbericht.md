# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.55073 | 0.88997 |
| 1 | bank-marketing | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59349 | 0.89229 |
| 1 | bank-marketing | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 1 | bank-marketing | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60407 | 0.89262 |
| 1 | bank-marketing | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.64395 | 0.89207 |
| 1 | bank-marketing | xgboost | 42 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59349 | 0.89229 |
| 1 | bank-marketing | xgboost | 42 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62497 | 0.88743 |
| 2 | bank-marketing | xgboost | 42 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59629 | 0.89074 |
| 3 | bank-marketing | xgboost | 123 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.50900 | 0.88610 |
| 4 | bank-marketing | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54224 | 0.88754 |
| 4 | bank-marketing | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 4 | bank-marketing | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.56546 | 0.89108 |
| 4 | bank-marketing | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.62352 | 0.89351 |
| 4 | bank-marketing | xgboost | 123 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54224 | 0.88754 |
| 4 | bank-marketing | xgboost | 123 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.60431 | 0.89329 |
| 5 | bank-marketing | xgboost | 456 | central | identity / 1 | 0.64516 | 0.89362 |
| 6 | bank-marketing | xgboost | 42 | central | identity / 1 | 0.62788 | 0.89085 |
| 7 | bank-marketing | xgboost | 123 | central | identity / 1 | 0.64445 | 0.89439 |
| 8 | bank-marketing | xgboost | 456 | label_holder_local | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.59879 | 0.89097 |
| 9 | bank-marketing | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / best_party | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.54854 | 0.88909 |
| 9 | bank-marketing | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58793 | 0.89207 |
| 9 | bank-marketing | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |
| 9 | bank-marketing | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58987 | 0.89063 |
| 9 | bank-marketing | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.63656 | 0.89185 |
| 9 | bank-marketing | xgboost | 456 | party_local / threshold | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.58793 | 0.89207 |
| 9 | bank-marketing | xgboost | 456 | party_local / top_k | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 0.61374 | 0.88599 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.00291 | -0.00343 |
| 1 | best_party | 6 | paired | -0.00291 | -0.00343 |
| 1 | cost_aware | 6 | paired | -0.00291 | -0.00343 |
| 1 | diversity_selection | 6 | paired | -0.00291 | -0.00343 |
| 1 | dynamic_selection | 6 | paired | -0.07715 | -0.00088 |
| 1 | equal_weights | 6 | paired | -0.03440 | +0.00144 |
| 1 | exhaustive_selection | 6 | paired | -0.00291 | -0.00343 |
| 1 | forward_selection | 6 | paired | -0.00291 | -0.00343 |
| 1 | learned_weights | 6 | paired | -0.02381 | +0.00177 |
| 1 | stacking | 6 | paired | +0.01607 | +0.00122 |
| 1 | threshold | 6 | paired | -0.03440 | +0.00144 |
| 1 | top_k | 6 | paired | -0.00291 | -0.00343 |
| 2 | – | 6 | paired | -0.03159 | -0.00011 |
| 3 | – | 7 | paired | -0.04014 | -0.00111 |
| 4 | backward_elimination | 7 | paired | -0.04014 | -0.00111 |
| 4 | best_party | 7 | paired | -0.04014 | -0.00111 |
| 4 | cost_aware | 7 | paired | -0.04014 | -0.00111 |
| 4 | diversity_selection | 7 | paired | -0.04014 | -0.00111 |
| 4 | dynamic_selection | 7 | paired | -0.13544 | -0.00829 |
| 4 | equal_weights | 7 | paired | -0.10221 | -0.00686 |
| 4 | exhaustive_selection | 7 | paired | -0.04014 | -0.00111 |
| 4 | forward_selection | 7 | paired | -0.04014 | -0.00111 |
| 4 | learned_weights | 7 | paired | -0.07899 | -0.00332 |
| 4 | stacking | 7 | paired | -0.02093 | -0.00088 |
| 4 | threshold | 7 | paired | -0.10221 | -0.00686 |
| 4 | top_k | 7 | paired | -0.04014 | -0.00111 |
| 8 | – | 5 | paired | -0.04637 | -0.00265 |
| 9 | backward_elimination | 5 | paired | -0.03142 | -0.00763 |
| 9 | best_party | 5 | paired | -0.03142 | -0.00763 |
| 9 | cost_aware | 5 | paired | -0.03142 | -0.00763 |
| 9 | diversity_selection | 5 | paired | -0.03142 | -0.00763 |
| 9 | dynamic_selection | 5 | paired | -0.09662 | -0.00453 |
| 9 | equal_weights | 5 | paired | -0.05723 | -0.00155 |
| 9 | exhaustive_selection | 5 | paired | -0.03142 | -0.00763 |
| 9 | forward_selection | 5 | paired | -0.03142 | -0.00763 |
| 9 | learned_weights | 5 | paired | -0.05530 | -0.00299 |
| 9 | stacking | 5 | paired | -0.00860 | -0.00177 |
| 9 | threshold | 5 | paired | -0.05723 | -0.00155 |
| 9 | top_k | 5 | paired | -0.03142 | -0.00763 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03937 | -0.00129 |
| xgboost | party_local / top_k | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / stacking | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00449 | -0.00048 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / best_party | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06461 | -0.00232 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05270 | -0.00151 |
| xgboost | party_local / forward_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02482 | -0.00405 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10307 | -0.00457 |
| xgboost | party_local / threshold | central | RANDOM / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06461 | -0.00232 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2651 | – | backward_elimination 0.0190, best_party 0.0179, cost_aware 0.0176, diversity_selection 0.0171, dynamic_selection 0.0338, equal_weights 0.0332, exhaustive_selection 0.0171, forward_selection 0.0169, learned_weights 0.0323, stacking 0.0324, threshold 0.0336, top_k 0.0173 | – | – |
| 2 | – | – | 0.0043 | 0.0219 | – | – | – |
| 3 | – | – | 0.0048 | 0.0214 | – | – | – |
| 4 | – | – | 0.2508 | – | backward_elimination 0.0196, best_party 0.0206, cost_aware 0.0208, diversity_selection 0.0217, dynamic_selection 0.0412, equal_weights 0.0359, exhaustive_selection 0.0165, forward_selection 0.0171, learned_weights 0.0334, stacking 0.0353, threshold 0.0347, top_k 0.0166 | – | – |
| 5 | – | – | 0.2819 | 0.0292 | – | – | – |
| 6 | – | – | 0.3126 | 0.0291 | – | – | – |
| 7 | – | – | 0.2707 | 0.0286 | – | – | – |
| 8 | – | – | 0.0041 | 0.0215 | – | – | – |
| 9 | – | – | 0.2509 | – | backward_elimination 0.0176, best_party 0.0161, cost_aware 0.0171, diversity_selection 0.0172, dynamic_selection 0.0338, equal_weights 0.0326, exhaustive_selection 0.0160, forward_selection 0.0161, learned_weights 0.0332, stacking 0.0324, threshold 0.0323, top_k 0.0163 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
