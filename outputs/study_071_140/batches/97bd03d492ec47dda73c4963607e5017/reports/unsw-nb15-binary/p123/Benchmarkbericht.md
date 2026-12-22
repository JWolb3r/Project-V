# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 2 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89360 | 0.90186 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89360 | 0.90186 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89122 | 0.89950 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 4 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.88950 | 0.89775 |
| 5 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 6 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89078 | 0.89889 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89078 | 0.89889 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89078 | 0.89889 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89078 | 0.89889 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89346 | 0.90161 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89078 | 0.89889 |
| 7 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89350 | 0.90166 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89323 | 0.90145 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89035 | 0.89853 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89323 | 0.90145 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / stacking | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89183 | 0.90003 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 8 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.89030 | 0.89849 |
| 9 | unsw-nb15-binary | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40498 | 0.68062 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.00036 | +0.00033 |
| 3 | – | 5 | paired | -0.00079 | -0.00075 |
| 4 | backward_elimination | 5 | paired | -0.00079 | -0.00075 |
| 4 | best_party | 5 | paired | -0.00079 | -0.00075 |
| 4 | cost_aware | 5 | paired | -0.00079 | -0.00075 |
| 4 | diversity_selection | 5 | paired | +0.00331 | +0.00336 |
| 4 | dynamic_selection | 5 | paired | -0.00079 | -0.00075 |
| 4 | equal_weights | 5 | paired | +0.00331 | +0.00336 |
| 4 | exhaustive_selection | 5 | paired | -0.00079 | -0.00075 |
| 4 | forward_selection | 5 | paired | -0.00079 | -0.00075 |
| 4 | learned_weights | 5 | paired | -0.00079 | -0.00075 |
| 4 | stacking | 5 | paired | +0.00094 | +0.00101 |
| 4 | threshold | 5 | paired | -0.00079 | -0.00075 |
| 4 | top_k | 5 | paired | -0.00079 | -0.00075 |
| 7 | backward_elimination | 2 | paired | +0.00269 | +0.00270 |
| 7 | best_party | 2 | paired | -0.00004 | -0.00007 |
| 7 | cost_aware | 2 | paired | -0.00004 | -0.00007 |
| 7 | diversity_selection | 2 | paired | +0.00269 | +0.00270 |
| 7 | dynamic_selection | 2 | paired | -0.00004 | -0.00007 |
| 7 | equal_weights | 2 | paired | +0.00269 | +0.00270 |
| 7 | exhaustive_selection | 2 | paired | +0.00269 | +0.00270 |
| 7 | forward_selection | 2 | paired | +0.00269 | +0.00270 |
| 7 | learned_weights | 2 | paired | -0.00004 | -0.00007 |
| 7 | stacking | 2 | paired | +0.00264 | +0.00265 |
| 7 | threshold | 2 | paired | -0.00004 | -0.00007 |
| 7 | top_k | 2 | paired | +0.00269 | +0.00270 |
| 8 | backward_elimination | 6 | paired | +0.00036 | +0.00033 |
| 8 | best_party | 6 | paired | +0.00036 | +0.00033 |
| 8 | cost_aware | 6 | paired | +0.00036 | +0.00033 |
| 8 | diversity_selection | 6 | paired | +0.00328 | +0.00329 |
| 8 | dynamic_selection | 6 | paired | +0.00041 | +0.00037 |
| 8 | equal_weights | 6 | paired | +0.00328 | +0.00329 |
| 8 | exhaustive_selection | 6 | paired | +0.00036 | +0.00033 |
| 8 | forward_selection | 6 | paired | +0.00036 | +0.00033 |
| 8 | learned_weights | 6 | paired | +0.00036 | +0.00033 |
| 8 | stacking | 6 | paired | +0.00188 | +0.00187 |
| 8 | threshold | 6 | paired | +0.00036 | +0.00033 |
| 8 | top_k | 6 | paired | +0.00036 | +0.00033 |
| 9 | – | 2 | paired | -0.48583 | -0.21834 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00075 | +0.00076 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.16209 | -0.07292 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00309 | +0.00312 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00016 | -0.00017 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00016 | -0.00017 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00182 | +0.00184 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00075 | +0.00076 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00075 | +0.00076 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00309 | +0.00312 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00016 | -0.00017 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00014 | -0.00015 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00016 | -0.00017 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00075 | +0.00076 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0111 | 0.5026 | – | – | – |
| 2 | – | – | 2.2936 | 0.5552 | – | – | – |
| 3 | – | – | 0.0099 | 0.5282 | – | – | – |
| 4 | – | – | 1.8757 | – | backward_elimination 0.5146, best_party 0.4199, cost_aware 0.4107, diversity_selection 0.8069, dynamic_selection 0.8379, equal_weights 0.7887, exhaustive_selection 0.4406, forward_selection 0.4424, learned_weights 0.7851, stacking 0.8110, threshold 0.4150, top_k 0.4335 | – | – |
| 5 | – | – | 2.3094 | 0.5409 | – | – | – |
| 6 | – | – | 2.3471 | 0.5432 | – | – | – |
| 7 | – | – | 1.8995 | – | backward_elimination 0.8397, best_party 0.4391, cost_aware 0.4181, diversity_selection 0.8176, dynamic_selection 0.8281, equal_weights 0.8274, exhaustive_selection 0.8221, forward_selection 0.8188, learned_weights 0.8490, stacking 0.8211, threshold 0.4248, top_k 0.8265 | – | – |
| 8 | – | – | 1.8818 | – | backward_elimination 0.4393, best_party 0.4513, cost_aware 0.4512, diversity_selection 0.8019, dynamic_selection 0.8229, equal_weights 0.8315, exhaustive_selection 0.4255, forward_selection 0.4241, learned_weights 0.8110, stacking 0.7813, threshold 0.4327, top_k 0.4118 | – | – |
| 9 | – | – | 0.0082 | 0.4335 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
