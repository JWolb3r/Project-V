# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 2 | diabetes-130-us-hospitals | linear_svm | 123 | central | identity / 1 | 0.36706 | 0.57756 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28597 | 0.55759 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.27149 | 0.55329 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36505 | 0.57966 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39176 | 0.58524 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 3 | diabetes-130-us-hospitals | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28171 | 0.55865 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.27585 | 0.55702 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.39289 | 0.58658 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 4 | diabetes-130-us-hospitals | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.35716 | 0.57776 |
| 5 | diabetes-130-us-hospitals | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 6 | diabetes-130-us-hospitals | linear_svm | 42 | central | identity / 1 | 0.36652 | 0.58020 |
| 7 | diabetes-130-us-hospitals | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36614 | 0.57952 |
| 8 | diabetes-130-us-hospitals | linear_svm | 456 | central | identity / 1 | 0.36291 | 0.58141 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28225 | 0.55866 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28227 | 0.55876 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38714 | 0.58324 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |
| 9 | diabetes-130-us-hospitals | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.36361 | 0.57820 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.00575 | -0.00365 |
| 3 | backward_elimination | 6 | paired | -0.00038 | -0.00069 |
| 3 | best_party | 6 | paired | -0.00038 | -0.00069 |
| 3 | cost_aware | 6 | paired | -0.00038 | -0.00069 |
| 3 | diversity_selection | 6 | paired | -0.00038 | -0.00069 |
| 3 | dynamic_selection | 6 | paired | -0.08055 | -0.02261 |
| 3 | equal_weights | 6 | paired | -0.09503 | -0.02691 |
| 3 | exhaustive_selection | 6 | paired | -0.00038 | -0.00069 |
| 3 | forward_selection | 6 | paired | -0.00038 | -0.00069 |
| 3 | learned_weights | 6 | paired | -0.00148 | -0.00054 |
| 3 | stacking | 6 | paired | +0.02524 | +0.00504 |
| 3 | threshold | 6 | paired | -0.00038 | -0.00069 |
| 3 | top_k | 6 | paired | -0.00038 | -0.00069 |
| 4 | backward_elimination | 8 | paired | -0.00575 | -0.00365 |
| 4 | best_party | 8 | paired | -0.00575 | -0.00365 |
| 4 | cost_aware | 8 | paired | -0.00575 | -0.00365 |
| 4 | diversity_selection | 8 | paired | -0.00575 | -0.00365 |
| 4 | dynamic_selection | 8 | paired | -0.08120 | -0.02276 |
| 4 | equal_weights | 8 | paired | -0.08706 | -0.02439 |
| 4 | exhaustive_selection | 8 | paired | -0.00575 | -0.00365 |
| 4 | forward_selection | 8 | paired | -0.00575 | -0.00365 |
| 4 | learned_weights | 8 | paired | -0.00575 | -0.00365 |
| 4 | stacking | 8 | paired | +0.02998 | +0.00517 |
| 4 | threshold | 8 | paired | -0.00575 | -0.00365 |
| 4 | top_k | 8 | paired | -0.00575 | -0.00365 |
| 5 | – | 2 | paired | -0.00345 | +0.00064 |
| 7 | – | 6 | paired | -0.00038 | -0.00069 |
| 9 | backward_elimination | 2 | paired | -0.00345 | +0.00064 |
| 9 | best_party | 2 | paired | -0.00345 | +0.00064 |
| 9 | cost_aware | 2 | paired | -0.00345 | +0.00064 |
| 9 | diversity_selection | 2 | paired | -0.00345 | +0.00064 |
| 9 | dynamic_selection | 2 | paired | -0.08481 | -0.01890 |
| 9 | equal_weights | 2 | paired | -0.08479 | -0.01880 |
| 9 | exhaustive_selection | 2 | paired | -0.00345 | +0.00064 |
| 9 | forward_selection | 2 | paired | -0.00345 | +0.00064 |
| 9 | learned_weights | 2 | paired | -0.00345 | +0.00064 |
| 9 | stacking | 2 | paired | +0.02008 | +0.00568 |
| 9 | threshold | 2 | paired | -0.00345 | +0.00064 |
| 9 | top_k | 2 | paired | -0.00345 | +0.00064 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00356 | -0.00118 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08896 | -0.02337 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08219 | -0.02142 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.02510 | +0.00530 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00319 | -0.00123 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0135 | 0.1695 | – | – | – |
| 2 | – | – | 16.0208 | 0.2429 | – | – | – |
| 3 | – | – | 12.4674 | – | backward_elimination 0.1513, best_party 0.1487, cost_aware 0.1340, diversity_selection 0.1421, dynamic_selection 0.4394, equal_weights 0.4324, exhaustive_selection 0.1459, forward_selection 0.1457, learned_weights 0.4612, stacking 0.4331, threshold 0.1430, top_k 0.1333 | – | – |
| 4 | – | – | 11.8511 | – | backward_elimination 0.1469, best_party 0.1386, cost_aware 0.1441, diversity_selection 0.1396, dynamic_selection 0.4319, equal_weights 0.4015, exhaustive_selection 0.1341, forward_selection 0.1244, learned_weights 0.3705, stacking 0.3921, threshold 0.1635, top_k 0.1417 | – | – |
| 5 | – | – | 0.0144 | 0.1624 | – | – | – |
| 6 | – | – | 17.1642 | 0.2526 | – | – | – |
| 7 | – | – | 0.0148 | 0.1823 | – | – | – |
| 8 | – | – | 17.6685 | 0.2252 | – | – | – |
| 9 | – | – | 11.9501 | – | backward_elimination 0.1267, best_party 0.1243, cost_aware 0.1204, diversity_selection 0.1229, dynamic_selection 0.4358, equal_weights 0.4404, exhaustive_selection 0.1378, forward_selection 0.1413, learned_weights 0.4157, stacking 0.4326, threshold 0.1411, top_k 0.1418 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
