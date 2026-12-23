# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86157 | 0.98794 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87055 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87055 | 0.98881 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85613 | 0.98919 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87530 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85613 | 0.98919 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 2 | scania-aps-failure | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88342 | 0.98931 |
| 3 | scania-aps-failure | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87055 | 0.98881 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86624 | 0.98831 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86624 | 0.98831 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85197 | 0.98875 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86621 | 0.98844 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85256 | 0.98881 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 4 | scania-aps-failure | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87326 | 0.98956 |
| 5 | scania-aps-failure | neural_network | 456 | central | identity / 1 | 0.87503 | 0.98913 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.85928 | 0.98919 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87512 | 0.99000 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.86280 | 0.98938 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87512 | 0.99000 |
| 6 | scania-aps-failure | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.88501 | 0.99006 |
| 7 | scania-aps-failure | neural_network | 42 | central | identity / 1 | 0.88348 | 0.99000 |
| 8 | scania-aps-failure | neural_network | 123 | central | identity / 1 | 0.87966 | 0.98931 |
| 9 | scania-aps-failure | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.87428 | 0.98900 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02191 | -0.00206 |
| 2 | backward_elimination | 8 | paired | +0.00376 | +0.00000 |
| 2 | best_party | 8 | paired | -0.00911 | -0.00050 |
| 2 | cost_aware | 8 | paired | -0.00911 | -0.00050 |
| 2 | diversity_selection | 8 | paired | +0.00376 | +0.00000 |
| 2 | dynamic_selection | 8 | paired | -0.02352 | -0.00013 |
| 2 | equal_weights | 8 | paired | +0.00376 | +0.00000 |
| 2 | exhaustive_selection | 8 | paired | +0.00376 | +0.00000 |
| 2 | forward_selection | 8 | paired | +0.00376 | +0.00000 |
| 2 | learned_weights | 8 | paired | -0.00436 | +0.00000 |
| 2 | stacking | 8 | paired | -0.02352 | -0.00013 |
| 2 | threshold | 8 | paired | +0.00376 | +0.00000 |
| 2 | top_k | 8 | paired | +0.00376 | +0.00000 |
| 3 | – | 8 | paired | -0.00911 | -0.00050 |
| 4 | backward_elimination | 7 | paired | -0.01022 | -0.00044 |
| 4 | best_party | 7 | paired | -0.01724 | -0.00169 |
| 4 | cost_aware | 7 | paired | -0.01724 | -0.00169 |
| 4 | diversity_selection | 7 | paired | -0.01022 | -0.00044 |
| 4 | dynamic_selection | 7 | paired | -0.03151 | -0.00125 |
| 4 | equal_weights | 7 | paired | -0.01022 | -0.00044 |
| 4 | exhaustive_selection | 7 | paired | -0.01022 | -0.00044 |
| 4 | forward_selection | 7 | paired | -0.01022 | -0.00044 |
| 4 | learned_weights | 7 | paired | -0.01727 | -0.00156 |
| 4 | stacking | 7 | paired | -0.03092 | -0.00119 |
| 4 | threshold | 7 | paired | -0.01022 | -0.00044 |
| 4 | top_k | 7 | paired | -0.01022 | -0.00044 |
| 6 | backward_elimination | 5 | paired | +0.00998 | +0.00094 |
| 6 | best_party | 5 | paired | +0.00998 | +0.00094 |
| 6 | cost_aware | 5 | paired | +0.00998 | +0.00094 |
| 6 | diversity_selection | 5 | paired | +0.00998 | +0.00094 |
| 6 | dynamic_selection | 5 | paired | -0.01574 | +0.00006 |
| 6 | equal_weights | 5 | paired | +0.00010 | +0.00087 |
| 6 | exhaustive_selection | 5 | paired | +0.00998 | +0.00094 |
| 6 | forward_selection | 5 | paired | +0.00998 | +0.00094 |
| 6 | learned_weights | 5 | paired | +0.00998 | +0.00094 |
| 6 | stacking | 5 | paired | -0.01223 | +0.00025 |
| 6 | threshold | 5 | paired | +0.00010 | +0.00087 |
| 6 | top_k | 5 | paired | +0.00998 | +0.00094 |
| 9 | – | 5 | paired | -0.00075 | -0.00013 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01059 | -0.00090 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | +0.00017 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | +0.00017 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02223 | -0.00035 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | +0.00017 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | +0.00017 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00388 | -0.00021 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02359 | -0.00044 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | +0.00015 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00117 | +0.00017 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00546 | -0.00042 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00212 | +0.00015 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00546 | -0.00042 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1024 | 0.1443 | – | 4304896 | – |
| 2 | – | – | 170.6440 | – | backward_elimination 0.2971, best_party 0.2809, cost_aware 0.1297, diversity_selection 0.2946, dynamic_selection 0.2440, equal_weights 0.2840, exhaustive_selection 0.2758, forward_selection 0.4210, learned_weights 0.1889, stacking 0.1862, threshold 0.1668, top_k 0.2381 | 22892544 | – |
| 3 | – | – | 0.1667 | 0.3142 | – | 4308992 | – |
| 4 | – | – | 188.6393 | – | backward_elimination 0.2695, best_party 0.1706, cost_aware 0.1720, diversity_selection 0.3100, dynamic_selection 0.3332, equal_weights 0.4068, exhaustive_selection 0.1843, forward_selection 0.1857, learned_weights 0.1736, stacking 0.2957, threshold 0.4303, top_k 0.3025 | 22929408 | – |
| 5 | – | – | 46.4540 | 0.6406 | – | – | – |
| 6 | – | – | 163.4468 | – | backward_elimination 0.1052, best_party 0.1137, cost_aware 0.1167, diversity_selection 0.0899, dynamic_selection 0.1861, equal_weights 0.3254, exhaustive_selection 0.1395, forward_selection 0.1839, learned_weights 0.2053, stacking 0.2871, threshold 0.2230, top_k 0.1983 | 22417408 | – |
| 7 | – | – | 124.7194 | 0.2950 | – | – | – |
| 8 | – | – | 128.7100 | 0.5937 | – | – | – |
| 9 | – | – | 0.0964 | 0.1594 | – | 4952064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
