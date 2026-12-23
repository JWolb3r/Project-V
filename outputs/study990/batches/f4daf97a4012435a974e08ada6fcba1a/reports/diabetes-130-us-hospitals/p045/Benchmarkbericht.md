# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.22090 | 0.22847 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.21363 | 0.21746 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.21363 | 0.21746 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.22090 | 0.22847 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28742 | 0.29303 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11808 | 0.14442 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.22090 | 0.22847 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.22090 | 0.22847 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20764 | 0.21277 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.21363 | 0.21746 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.22090 | 0.22847 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26180 | 0.26023 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34215 | 0.36132 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.16051 | 0.16858 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26185 | 0.25910 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.24019 | 0.53988 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27625 | 0.27706 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17329 | 0.17986 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27862 | 0.28198 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11135 | 0.13873 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11288 | 0.14011 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.23484 | 0.54254 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20560 | 0.20799 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.13627 | 0.15409 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.20376 | 0.20390 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.17274 | 0.17883 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.00826 | +0.01036 |
| 2 | best_party | 6 | paired | +0.00098 | -0.00064 |
| 2 | cost_aware | 6 | paired | +0.00098 | -0.00064 |
| 2 | diversity_selection | 6 | paired | +0.00826 | +0.01036 |
| 2 | dynamic_selection | 6 | paired | +0.07478 | +0.07492 |
| 2 | equal_weights | 6 | paired | -0.09457 | -0.07369 |
| 2 | exhaustive_selection | 6 | paired | +0.00826 | +0.01036 |
| 2 | forward_selection | 6 | paired | +0.00826 | +0.01036 |
| 2 | learned_weights | 6 | paired | -0.00501 | -0.00533 |
| 2 | stacking | 6 | paired | +0.02203 | +0.32516 |
| 2 | threshold | 6 | paired | +0.00098 | -0.00064 |
| 2 | top_k | 6 | paired | +0.00826 | +0.01036 |
| 3 | backward_elimination | 1 | paired | +0.03206 | +0.03416 |
| 3 | best_party | 1 | paired | +0.03206 | +0.03416 |
| 3 | cost_aware | 1 | paired | +0.03206 | +0.03416 |
| 3 | diversity_selection | 1 | paired | +0.01761 | +0.01732 |
| 3 | dynamic_selection | 1 | paired | +0.09795 | +0.11842 |
| 3 | equal_weights | 1 | paired | -0.08369 | -0.07433 |
| 3 | exhaustive_selection | 1 | paired | +0.03206 | +0.03416 |
| 3 | forward_selection | 1 | paired | +0.03206 | +0.03416 |
| 3 | learned_weights | 1 | paired | +0.01766 | +0.01620 |
| 3 | stacking | 1 | paired | -0.00401 | +0.29698 |
| 3 | threshold | 1 | paired | +0.03206 | +0.03416 |
| 3 | top_k | 1 | paired | +0.03206 | +0.03416 |
| 4 | backward_elimination | 9 | paired | +0.00144 | +0.00005 |
| 4 | best_party | 9 | paired | -0.03087 | -0.02808 |
| 4 | cost_aware | 9 | paired | +0.00144 | +0.00005 |
| 4 | diversity_selection | 9 | paired | +0.00144 | +0.00005 |
| 4 | dynamic_selection | 9 | paired | +0.07446 | +0.07404 |
| 4 | equal_weights | 9 | paired | -0.09281 | -0.06922 |
| 4 | exhaustive_selection | 9 | paired | +0.00144 | +0.00005 |
| 4 | forward_selection | 9 | paired | +0.00144 | +0.00005 |
| 4 | learned_weights | 9 | paired | -0.09128 | -0.06784 |
| 4 | stacking | 9 | paired | +0.03068 | +0.33460 |
| 4 | threshold | 9 | paired | +0.00144 | +0.00005 |
| 4 | top_k | 9 | paired | +0.00144 | +0.00005 |
| 5 | – | 6 | paired | -0.07637 | -0.06401 |
| 7 | – | 1 | paired | -0.04044 | -0.03900 |
| 8 | – | 9 | paired | -0.03142 | -0.02911 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01392 | +0.01486 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00910 | +0.00925 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01149 | +0.01119 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04941 | -0.04404 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01392 | +0.01486 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01392 | +0.01486 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01149 | +0.01119 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02621 | -0.01899 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01392 | +0.01486 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.08240 | +0.08913 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00072 | +0.00181 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01623 | +0.31891 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09035 | -0.07241 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.6987 | 2.1820 | – | – | – |
| 2 | – | – | 1.8921 | – | backward_elimination 1.1813, best_party 0.6092, cost_aware 0.6413, diversity_selection 1.2379, dynamic_selection 1.6675, equal_weights 1.8784, exhaustive_selection 1.3204, forward_selection 1.2187, learned_weights 1.9569, stacking 2.0361, threshold 0.6013, top_k 1.2859 | 96112640 | – |
| 3 | – | – | 2.0149 | – | backward_elimination 0.6195, best_party 0.6357, cost_aware 0.7417, diversity_selection 1.3435, dynamic_selection 2.1323, equal_weights 2.0381, exhaustive_selection 0.6161, forward_selection 0.7107, learned_weights 2.0470, stacking 2.0654, threshold 0.6175, top_k 0.6115 | 98664448 | – |
| 4 | – | – | 1.9864 | – | backward_elimination 1.2594, best_party 0.6845, cost_aware 1.2372, diversity_selection 1.2379, dynamic_selection 1.6469, equal_weights 1.8717, exhaustive_selection 1.1563, forward_selection 1.1297, learned_weights 1.7343, stacking 1.8033, threshold 1.1823, top_k 1.1830 | 96223232 | – |
| 5 | – | – | 0.0408 | 0.6036 | – | 28651520 | – |
| 6 | – | – | 4.8723 | 1.2284 | – | – | – |
| 7 | – | – | 0.0387 | 0.6522 | – | 29474816 | – |
| 8 | – | – | 0.0400 | 0.5527 | – | 30887936 | – |
| 9 | – | – | 4.3516 | 1.0405 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
