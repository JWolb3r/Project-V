# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 2 | bank-marketing | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 2 | bank-marketing | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 2 | bank-marketing | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54929 | 0.88289 |
| 2 | bank-marketing | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.55562 | 0.88201 |
| 2 | bank-marketing | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.54929 | 0.88289 |
| 2 | bank-marketing | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.65809 | 0.86951 |
| 3 | bank-marketing | neural_network | 42 | central | identity / 1 | 0.63766 | 0.87814 |
| 4 | bank-marketing | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56590 | 0.89152 |
| 4 | bank-marketing | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56854 | 0.89152 |
| 4 | bank-marketing | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 4 | bank-marketing | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56854 | 0.89152 |
| 4 | bank-marketing | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.61132 | 0.88853 |
| 4 | bank-marketing | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.56854 | 0.89152 |
| 4 | bank-marketing | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.64880 | 0.87604 |
| 5 | bank-marketing | neural_network | 456 | central | identity / 1 | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 6 | bank-marketing | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 7 | bank-marketing | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.58193 | 0.87637 |
| 8 | bank-marketing | neural_network | 123 | central | identity / 1 | 0.63385 | 0.87692 |
| 9 | bank-marketing | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.01114 | -0.00210 |
| 2 | backward_elimination | 8 | paired | +0.02424 | -0.00741 |
| 2 | best_party | 8 | paired | +0.02424 | -0.00741 |
| 2 | cost_aware | 8 | paired | +0.02424 | -0.00741 |
| 2 | diversity_selection | 8 | paired | +0.02424 | -0.00741 |
| 2 | dynamic_selection | 8 | paired | -0.16492 | +0.00608 |
| 2 | equal_weights | 8 | paired | -0.16492 | +0.00608 |
| 2 | exhaustive_selection | 8 | paired | +0.02424 | -0.00741 |
| 2 | forward_selection | 8 | paired | +0.02424 | -0.00741 |
| 2 | learned_weights | 8 | paired | -0.08457 | +0.00597 |
| 2 | stacking | 8 | paired | -0.07823 | +0.00509 |
| 2 | threshold | 8 | paired | -0.08457 | +0.00597 |
| 2 | top_k | 8 | paired | +0.02424 | -0.00741 |
| 4 | backward_elimination | 3 | paired | +0.01114 | -0.00210 |
| 4 | best_party | 3 | paired | +0.01114 | -0.00210 |
| 4 | cost_aware | 3 | paired | +0.01114 | -0.00210 |
| 4 | diversity_selection | 3 | paired | +0.01114 | -0.00210 |
| 4 | dynamic_selection | 3 | paired | -0.07177 | +0.01338 |
| 4 | equal_weights | 3 | paired | -0.06912 | +0.01338 |
| 4 | exhaustive_selection | 3 | paired | +0.01114 | -0.00210 |
| 4 | forward_selection | 3 | paired | +0.01114 | -0.00210 |
| 4 | learned_weights | 3 | paired | -0.06912 | +0.01338 |
| 4 | stacking | 3 | paired | -0.02634 | +0.01039 |
| 4 | threshold | 3 | paired | -0.06912 | +0.01338 |
| 4 | top_k | 3 | paired | +0.01114 | -0.00210 |
| 6 | backward_elimination | 5 | paired | +0.00000 | +0.00000 |
| 6 | best_party | 5 | paired | +0.00000 | +0.00000 |
| 6 | cost_aware | 5 | paired | +0.00000 | +0.00000 |
| 6 | diversity_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | dynamic_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | equal_weights | 5 | paired | +0.00000 | +0.00000 |
| 6 | exhaustive_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | forward_selection | 5 | paired | +0.00000 | +0.00000 |
| 6 | learned_weights | 5 | paired | +0.00000 | +0.00000 |
| 6 | stacking | 5 | paired | +0.00000 | +0.00000 |
| 6 | threshold | 5 | paired | +0.00000 | +0.00000 |
| 6 | top_k | 5 | paired | +0.00000 | +0.00000 |
| 7 | – | 8 | paired | -0.05192 | -0.00055 |
| 9 | – | 5 | paired | +0.00000 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05123 | +0.00645 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03486 | +0.00516 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.01359 | -0.00088 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07890 | +0.00649 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01179 | -0.00317 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.07801 | +0.00649 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.05123 | +0.00645 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0165 | 0.0448 | – | 487424 | – |
| 2 | – | – | 36.9883 | – | backward_elimination 0.0525, best_party 0.0458, cost_aware 0.0497, diversity_selection 0.0497, dynamic_selection 0.1274, equal_weights 0.1393, exhaustive_selection 0.0454, forward_selection 0.0453, learned_weights 0.1252, stacking 0.1277, threshold 0.0804, top_k 0.0450 | 5529600 | – |
| 3 | – | – | 21.8186 | 0.0535 | – | – | – |
| 4 | – | – | 57.4849 | – | backward_elimination 0.0578, best_party 0.0505, cost_aware 0.0451, diversity_selection 0.0435, dynamic_selection 0.1156, equal_weights 0.1556, exhaustive_selection 0.0373, forward_selection 0.0432, learned_weights 0.1177, stacking 0.1330, threshold 0.0946, top_k 0.0282 | 5664768 | – |
| 5 | – | – | 0.2805 | 0.0462 | – | – | – |
| 6 | – | – | 0.8074 | – | backward_elimination 0.0249, best_party 0.0406, cost_aware 0.0260, diversity_selection 0.0288, dynamic_selection 0.0871, equal_weights 0.1026, exhaustive_selection 0.0498, forward_selection 0.0444, learned_weights 0.1746, stacking 0.1431, threshold 0.1476, top_k 0.0382 | 5984256 | – |
| 7 | – | – | 0.0152 | 0.0397 | – | 798720 | – |
| 8 | – | – | 20.4830 | 0.0493 | – | – | – |
| 9 | – | – | 0.0157 | 0.0380 | – | 782336 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
