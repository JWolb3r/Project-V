# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | random_forest | 42 | central | identity / 1 | 0.60789 | 0.89218 |
| 2 | bank-marketing | random_forest | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50331 | 0.88334 |
| 3 | bank-marketing | random_forest | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 3 | bank-marketing | random_forest | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46987 | 0.88300 |
| 3 | bank-marketing | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 3 | bank-marketing | random_forest | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55702 | 0.89074 |
| 3 | bank-marketing | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62520 | 0.89251 |
| 3 | bank-marketing | random_forest | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55671 | 0.89041 |
| 3 | bank-marketing | random_forest | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60923 | 0.89285 |
| 4 | bank-marketing | random_forest | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55736 | 0.88322 |
| 5 | bank-marketing | random_forest | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.53790 | 0.88754 |
| 5 | bank-marketing | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60074 | 0.88654 |
| 5 | bank-marketing | random_forest | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 5 | bank-marketing | random_forest | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 6 | bank-marketing | random_forest | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | random_forest | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.50927 | 0.88654 |
| 6 | bank-marketing | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61498 | 0.89196 |
| 6 | bank-marketing | random_forest | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 6 | bank-marketing | random_forest | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60816 | 0.89240 |
| 7 | bank-marketing | random_forest | 456 | central | identity / 1 | 0.60049 | 0.89052 |
| 8 | bank-marketing | random_forest | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60402 | 0.89074 |
| 9 | bank-marketing | random_forest | 123 | central | identity / 1 | 0.61986 | 0.89461 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.09718 | -0.00719 |
| 3 | backward_elimination | 9 | paired | -0.01063 | -0.00177 |
| 3 | best_party | 9 | paired | -0.01063 | -0.00177 |
| 3 | cost_aware | 9 | paired | -0.01063 | -0.00177 |
| 3 | diversity_selection | 9 | paired | -0.01063 | -0.00177 |
| 3 | dynamic_selection | 9 | paired | -0.15093 | -0.01161 |
| 3 | equal_weights | 9 | paired | -0.14999 | -0.01161 |
| 3 | exhaustive_selection | 9 | paired | -0.01063 | -0.00177 |
| 3 | forward_selection | 9 | paired | -0.01063 | -0.00177 |
| 3 | learned_weights | 9 | paired | -0.06284 | -0.00387 |
| 3 | stacking | 9 | paired | +0.00534 | -0.00210 |
| 3 | threshold | 9 | paired | -0.06315 | -0.00420 |
| 3 | top_k | 9 | paired | -0.01063 | -0.00177 |
| 4 | – | 9 | paired | -0.06250 | -0.01139 |
| 5 | backward_elimination | 1 | paired | -0.00387 | -0.00144 |
| 5 | best_party | 1 | paired | -0.00387 | -0.00144 |
| 5 | cost_aware | 1 | paired | -0.00387 | -0.00144 |
| 5 | diversity_selection | 1 | paired | -0.00387 | -0.00144 |
| 5 | dynamic_selection | 1 | paired | -0.13896 | -0.00918 |
| 5 | equal_weights | 1 | paired | -0.13896 | -0.00918 |
| 5 | exhaustive_selection | 1 | paired | -0.00387 | -0.00144 |
| 5 | forward_selection | 1 | paired | -0.00387 | -0.00144 |
| 5 | learned_weights | 1 | paired | -0.06999 | -0.00464 |
| 5 | stacking | 1 | paired | -0.00715 | -0.00564 |
| 5 | threshold | 1 | paired | -0.00387 | -0.00144 |
| 5 | top_k | 1 | paired | -0.00387 | -0.00144 |
| 6 | backward_elimination | 7 | paired | +0.00767 | +0.00188 |
| 6 | best_party | 7 | paired | +0.00767 | +0.00188 |
| 6 | cost_aware | 7 | paired | +0.00767 | +0.00188 |
| 6 | diversity_selection | 7 | paired | +0.00767 | +0.00188 |
| 6 | dynamic_selection | 7 | paired | -0.13156 | -0.00752 |
| 6 | equal_weights | 7 | paired | -0.13156 | -0.00752 |
| 6 | exhaustive_selection | 7 | paired | +0.00767 | +0.00188 |
| 6 | forward_selection | 7 | paired | +0.00767 | +0.00188 |
| 6 | learned_weights | 7 | paired | -0.09122 | -0.00398 |
| 6 | stacking | 7 | paired | +0.01449 | +0.00144 |
| 6 | threshold | 7 | paired | +0.00767 | +0.00188 |
| 6 | top_k | 7 | paired | +0.00767 | +0.00188 |
| 8 | – | 1 | paired | -0.00387 | -0.00144 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14048 | -0.00944 |
| random_forest | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.00423 | -0.00210 |
| random_forest | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07468 | -0.00417 |
| random_forest | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.14017 | -0.00944 |
| random_forest | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.00228 | -0.00044 |
| random_forest | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.05452 | -0.00667 |
| random_forest | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01978 | -0.00125 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.0528 | 0.0678 | – | – | – |
| 2 | – | – | 0.0206 | 0.0607 | – | – | – |
| 3 | – | – | 2.6384 | – | backward_elimination 0.0312, best_party 0.0302, cost_aware 0.0291, diversity_selection 0.0292, dynamic_selection 0.2017, equal_weights 0.1992, exhaustive_selection 0.0295, forward_selection 0.0292, learned_weights 0.1951, stacking 0.1961, threshold 0.0841, top_k 0.0298 | – | – |
| 4 | – | – | 0.0192 | 0.0614 | – | – | – |
| 5 | – | – | 2.4263 | – | backward_elimination 0.0251, best_party 0.0250, cost_aware 0.0239, diversity_selection 0.0242, dynamic_selection 0.1854, equal_weights 0.1844, exhaustive_selection 0.0235, forward_selection 0.0234, learned_weights 0.1919, stacking 0.1831, threshold 0.0237, top_k 0.0240 | – | – |
| 6 | – | – | 2.3059 | – | backward_elimination 0.0259, best_party 0.0255, cost_aware 0.0257, diversity_selection 0.0260, dynamic_selection 0.1861, equal_weights 0.1823, exhaustive_selection 0.0256, forward_selection 0.0254, learned_weights 0.1816, stacking 0.1784, threshold 0.0252, top_k 0.0246 | – | – |
| 7 | – | – | 1.0604 | 0.0636 | – | – | – |
| 8 | – | – | 0.0161 | 0.0303 | – | – | – |
| 9 | – | – | 1.0632 | 0.0657 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
