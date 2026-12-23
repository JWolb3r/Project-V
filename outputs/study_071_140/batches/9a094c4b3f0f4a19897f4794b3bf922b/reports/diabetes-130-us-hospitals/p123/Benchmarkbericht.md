# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.31305 | 0.57031 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35341 | 0.58181 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37164 | 0.58758 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40373 | 0.59114 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.35341 | 0.58181 |
| 1 | diabetes-130-us-hospitals | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29711 | 0.56141 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33711 | 0.57731 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.37875 | 0.58539 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.40491 | 0.59116 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 2 | diabetes-130-us-hospitals | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.29414 | 0.56244 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.33486 | 0.57865 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.41114 | 0.59333 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 3 | diabetes-130-us-hospitals | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |
| 4 | diabetes-130-us-hospitals | xgboost | 42 | central | identity / 1 | 0.39553 | 0.58876 |
| 5 | diabetes-130-us-hospitals | xgboost | 456 | central | identity / 1 | 0.39376 | 0.59230 |
| 6 | diabetes-130-us-hospitals | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38165 | 0.58607 |
| 7 | diabetes-130-us-hospitals | xgboost | 123 | central | identity / 1 | 0.39601 | 0.59020 |
| 8 | diabetes-130-us-hospitals | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.38006 | 0.58353 |
| 9 | diabetes-130-us-hospitals | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 0.39362 | 0.59106 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 7 | paired | -0.01595 | -0.00666 |
| 1 | best_party | 7 | paired | -0.01595 | -0.00666 |
| 1 | cost_aware | 7 | paired | -0.01595 | -0.00666 |
| 1 | diversity_selection | 7 | paired | -0.01595 | -0.00666 |
| 1 | dynamic_selection | 7 | paired | -0.08296 | -0.01989 |
| 1 | equal_weights | 7 | paired | -0.04260 | -0.00839 |
| 1 | exhaustive_selection | 7 | paired | -0.01595 | -0.00666 |
| 1 | forward_selection | 7 | paired | -0.01595 | -0.00666 |
| 1 | learned_weights | 7 | paired | -0.02437 | -0.00262 |
| 1 | stacking | 7 | paired | +0.00772 | +0.00094 |
| 1 | threshold | 7 | paired | -0.04260 | -0.00839 |
| 1 | top_k | 7 | paired | -0.01595 | -0.00666 |
| 2 | backward_elimination | 4 | paired | -0.01387 | -0.00269 |
| 2 | best_party | 4 | paired | -0.01387 | -0.00269 |
| 2 | cost_aware | 4 | paired | -0.01387 | -0.00269 |
| 2 | diversity_selection | 4 | paired | -0.01387 | -0.00269 |
| 2 | dynamic_selection | 4 | paired | -0.09841 | -0.02735 |
| 2 | equal_weights | 4 | paired | -0.05842 | -0.01145 |
| 2 | exhaustive_selection | 4 | paired | -0.01387 | -0.00269 |
| 2 | forward_selection | 4 | paired | -0.01387 | -0.00269 |
| 2 | learned_weights | 4 | paired | -0.01678 | -0.00338 |
| 2 | stacking | 4 | paired | +0.00938 | +0.00240 |
| 2 | threshold | 4 | paired | -0.01387 | -0.00269 |
| 2 | top_k | 4 | paired | -0.01387 | -0.00269 |
| 3 | backward_elimination | 5 | paired | -0.00013 | -0.00123 |
| 3 | best_party | 5 | paired | -0.00013 | -0.00123 |
| 3 | cost_aware | 5 | paired | -0.00013 | -0.00123 |
| 3 | diversity_selection | 5 | paired | -0.00013 | -0.00123 |
| 3 | dynamic_selection | 5 | paired | -0.09962 | -0.02985 |
| 3 | equal_weights | 5 | paired | -0.05889 | -0.01365 |
| 3 | exhaustive_selection | 5 | paired | -0.00013 | -0.00123 |
| 3 | forward_selection | 5 | paired | -0.00013 | -0.00123 |
| 3 | learned_weights | 5 | paired | -0.00013 | -0.00123 |
| 3 | stacking | 5 | paired | +0.01738 | +0.00103 |
| 3 | threshold | 5 | paired | -0.00013 | -0.00123 |
| 3 | top_k | 5 | paired | -0.00013 | -0.00123 |
| 6 | – | 4 | paired | -0.01387 | -0.00269 |
| 8 | – | 7 | paired | -0.01595 | -0.00666 |
| 9 | – | 5 | paired | -0.00013 | -0.00123 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01887 | -0.00410 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01376 | -0.00241 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05330 | -0.01116 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09366 | -0.02570 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01149 | +0.00146 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00999 | -0.00353 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.5735 | – | backward_elimination 0.1970, best_party 0.2130, cost_aware 0.1890, diversity_selection 0.1609, dynamic_selection 0.3568, equal_weights 0.3522, exhaustive_selection 0.2016, forward_selection 0.1647, learned_weights 0.3505, stacking 0.3535, threshold 0.3529, top_k 0.1753 | – | – |
| 2 | – | – | 10.4053 | – | backward_elimination 0.1922, best_party 0.1892, cost_aware 0.1738, diversity_selection 0.1717, dynamic_selection 0.3405, equal_weights 0.3340, exhaustive_selection 0.1729, forward_selection 0.1803, learned_weights 0.3395, stacking 0.3449, threshold 0.1690, top_k 0.1714 | – | – |
| 3 | – | – | 11.2839 | – | backward_elimination 0.1558, best_party 0.1548, cost_aware 0.1598, diversity_selection 0.1579, dynamic_selection 0.3434, equal_weights 0.3367, exhaustive_selection 0.1584, forward_selection 0.1619, learned_weights 0.3363, stacking 0.3500, threshold 0.1501, top_k 0.1547 | – | – |
| 4 | – | – | 11.1141 | 0.2931 | – | – | – |
| 5 | – | – | 11.5828 | 0.3209 | – | – | – |
| 6 | – | – | 0.0181 | 0.2505 | – | – | – |
| 7 | – | – | 13.4130 | 1.7072 | – | – | – |
| 8 | – | – | 0.0337 | 0.2452 | – | – | – |
| 9 | – | – | 0.0223 | 0.2037 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
