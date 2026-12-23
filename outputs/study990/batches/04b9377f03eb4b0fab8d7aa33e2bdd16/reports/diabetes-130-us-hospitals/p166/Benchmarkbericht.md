# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 2 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35689 | 0.57904 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28369 | 0.55756 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31499 | 0.56885 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35487 | 0.57683 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37498 | 0.57732 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35689 | 0.57904 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 4 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34501 | 0.55877 |
| 5 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35852 | 0.56451 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27271 | 0.55496 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.30713 | 0.56211 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.34838 | 0.56858 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35763 | 0.57100 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 7 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36425 | 0.55910 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35699 | 0.57492 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28557 | 0.55613 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31951 | 0.56723 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35370 | 0.57364 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37016 | 0.57536 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35699 | 0.57492 |
| 9 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36628 | 0.56449 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 1 | paired | +0.12404 | +0.02197 |
| 3 | best_party | 1 | paired | +0.12404 | +0.02197 |
| 3 | cost_aware | 1 | paired | +0.12404 | +0.02197 |
| 3 | diversity_selection | 1 | paired | +0.12241 | +0.03650 |
| 3 | dynamic_selection | 1 | paired | +0.04921 | +0.01503 |
| 3 | equal_weights | 1 | paired | +0.08051 | +0.02631 |
| 3 | exhaustive_selection | 1 | paired | +0.12404 | +0.02197 |
| 3 | forward_selection | 1 | paired | +0.12404 | +0.02197 |
| 3 | learned_weights | 1 | paired | +0.12039 | +0.03429 |
| 3 | stacking | 1 | paired | +0.14051 | +0.03478 |
| 3 | threshold | 1 | paired | +0.12241 | +0.03650 |
| 3 | top_k | 1 | paired | +0.12404 | +0.02197 |
| 4 | – | 2 | paired | +0.11140 | +0.01933 |
| 5 | – | 8 | paired | -0.15210 | -0.03746 |
| 6 | – | 1 | paired | +0.12404 | +0.02197 |
| 7 | backward_elimination | 8 | paired | -0.02253 | -0.02162 |
| 7 | best_party | 8 | paired | -0.02253 | -0.02162 |
| 7 | cost_aware | 8 | paired | -0.02253 | -0.02162 |
| 7 | diversity_selection | 8 | paired | -0.02253 | -0.02162 |
| 7 | dynamic_selection | 8 | paired | -0.11407 | -0.02576 |
| 7 | equal_weights | 8 | paired | -0.07965 | -0.01861 |
| 7 | exhaustive_selection | 8 | paired | -0.02253 | -0.02162 |
| 7 | forward_selection | 8 | paired | -0.02253 | -0.02162 |
| 7 | learned_weights | 8 | paired | -0.03840 | -0.01214 |
| 7 | stacking | 8 | paired | -0.02914 | -0.00972 |
| 7 | threshold | 8 | paired | -0.02253 | -0.02162 |
| 7 | top_k | 8 | paired | -0.02253 | -0.02162 |
| 9 | backward_elimination | 2 | paired | +0.13267 | +0.02505 |
| 9 | best_party | 2 | paired | +0.13267 | +0.02505 |
| 9 | cost_aware | 2 | paired | +0.13267 | +0.02505 |
| 9 | diversity_selection | 2 | paired | +0.12338 | +0.03548 |
| 9 | dynamic_selection | 2 | paired | +0.05196 | +0.01669 |
| 9 | equal_weights | 2 | paired | +0.08590 | +0.02779 |
| 9 | exhaustive_selection | 2 | paired | +0.13267 | +0.02505 |
| 9 | forward_selection | 2 | paired | +0.13267 | +0.02505 |
| 9 | learned_weights | 2 | paired | +0.12009 | +0.03420 |
| 9 | stacking | 2 | paired | +0.13655 | +0.03592 |
| 9 | threshold | 2 | paired | +0.12338 | +0.03548 |
| 9 | top_k | 2 | paired | +0.13267 | +0.02505 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.06736 | +0.01878 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00430 | +0.00198 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02892 | +0.01183 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07442 | +0.01679 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07442 | +0.01679 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.02778 | +0.00128 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.08264 | +0.02032 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07806 | +0.00847 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0116 | 0.6195 | – | – | – |
| 2 | – | – | 6.5523 | 0.6688 | – | – | – |
| 3 | – | – | 272.4585 | – | backward_elimination 0.2266, best_party 0.2016, cost_aware 0.2206, diversity_selection 0.3937, dynamic_selection 0.5699, equal_weights 0.6909, exhaustive_selection 0.1870, forward_selection 0.1901, learned_weights 0.4867, stacking 0.5625, threshold 0.3963, top_k 0.2084 | 96550912 | – |
| 4 | – | – | 0.0384 | 0.2684 | – | 12947456 | – |
| 5 | – | – | 0.0445 | 0.2312 | – | 12836864 | – |
| 6 | – | – | 0.0341 | 0.2935 | – | 13611008 | – |
| 7 | – | – | 197.3797 | – | backward_elimination 0.1807, best_party 0.1674, cost_aware 0.1816, diversity_selection 0.1932, dynamic_selection 0.5525, equal_weights 0.6177, exhaustive_selection 0.1812, forward_selection 0.1699, learned_weights 0.4650, stacking 0.4752, threshold 0.1758, top_k 0.1657 | 96784384 | – |
| 8 | – | – | 265.0520 | 0.7261 | – | – | – |
| 9 | – | – | 261.3879 | – | backward_elimination 0.2010, best_party 0.2002, cost_aware 0.2038, diversity_selection 0.3515, dynamic_selection 0.5764, equal_weights 0.5560, exhaustive_selection 0.2077, forward_selection 0.1896, learned_weights 0.7353, stacking 0.5277, threshold 0.3511, top_k 0.2198 | 101445632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
