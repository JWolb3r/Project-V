# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68237 | 0.78708 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69106 | 0.77218 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71638 | 0.79631 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.71844 | 0.80341 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69106 | 0.77218 |
| 2 | telco-customer-churn | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.72504 | 0.79986 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 4 | telco-customer-churn | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 5 | telco-customer-churn | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.42349 | 0.73456 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68868 | 0.77502 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65959 | 0.77573 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68868 | 0.77502 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68573 | 0.76508 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.65207 | 0.76934 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.68868 | 0.77502 |
| 6 | telco-customer-churn | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 7 | telco-customer-churn | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.69514 | 0.76366 |
| 8 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 9 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.01626 | -0.00994 |
| 2 | backward_elimination | 8 | paired | -0.01626 | -0.00994 |
| 2 | best_party | 8 | paired | -0.01626 | -0.00994 |
| 2 | cost_aware | 8 | paired | -0.01626 | -0.00994 |
| 2 | diversity_selection | 8 | paired | -0.01626 | -0.00994 |
| 2 | dynamic_selection | 8 | paired | -0.05893 | -0.02271 |
| 2 | equal_weights | 8 | paired | -0.05024 | -0.03762 |
| 2 | exhaustive_selection | 8 | paired | -0.01626 | -0.00994 |
| 2 | forward_selection | 8 | paired | -0.01626 | -0.00994 |
| 2 | learned_weights | 8 | paired | -0.02492 | -0.01348 |
| 2 | stacking | 8 | paired | -0.02286 | -0.00639 |
| 2 | threshold | 8 | paired | -0.05024 | -0.03762 |
| 2 | top_k | 8 | paired | -0.01626 | -0.00994 |
| 4 | backward_elimination | 3 | paired | -0.26887 | -0.01065 |
| 4 | best_party | 3 | paired | -0.26887 | -0.01065 |
| 4 | cost_aware | 3 | paired | -0.26887 | -0.01065 |
| 4 | diversity_selection | 3 | paired | -0.26887 | -0.01065 |
| 4 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 4 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 4 | exhaustive_selection | 3 | paired | -0.26887 | -0.01065 |
| 4 | forward_selection | 3 | paired | -0.26887 | -0.01065 |
| 4 | learned_weights | 3 | paired | -0.26887 | -0.01065 |
| 4 | stacking | 3 | paired | -0.26887 | -0.01065 |
| 4 | threshold | 3 | paired | -0.26887 | -0.01065 |
| 4 | top_k | 3 | paired | -0.26887 | -0.01065 |
| 5 | – | 3 | paired | -0.26887 | -0.01065 |
| 6 | backward_elimination | 9 | paired | +0.01755 | +0.00000 |
| 6 | best_party | 9 | paired | +0.01755 | +0.00000 |
| 6 | cost_aware | 9 | paired | +0.01755 | +0.00000 |
| 6 | diversity_selection | 9 | paired | +0.01109 | +0.01136 |
| 6 | dynamic_selection | 9 | paired | -0.01801 | +0.01207 |
| 6 | equal_weights | 9 | paired | +0.01109 | +0.01136 |
| 6 | exhaustive_selection | 9 | paired | +0.01755 | +0.00000 |
| 6 | forward_selection | 9 | paired | +0.01755 | +0.00000 |
| 6 | learned_weights | 9 | paired | +0.00814 | +0.00142 |
| 6 | stacking | 9 | paired | -0.02552 | +0.00568 |
| 6 | threshold | 9 | paired | +0.01109 | +0.01136 |
| 6 | top_k | 9 | paired | +0.01755 | +0.00000 |
| 7 | – | 9 | paired | +0.01755 | +0.00000 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.10575 | -0.00379 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.10268 | -0.01230 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.09135 | -0.00308 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.09522 | -0.00757 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.11527 | -0.00710 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.08920 | -0.00686 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.10268 | -0.01230 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1311 | 0.0473 | – | 20480 | – |
| 2 | – | – | 10.8653 | – | backward_elimination 0.0629, best_party 0.0899, cost_aware 0.0701, diversity_selection 0.0361, dynamic_selection 0.0847, equal_weights 0.1068, exhaustive_selection 0.0262, forward_selection 0.0209, learned_weights 0.0375, stacking 0.0372, threshold 0.0363, top_k 0.0209 | 5079040 | – |
| 3 | – | – | 5.1060 | 0.0319 | – | – | – |
| 4 | – | – | 0.6522 | – | backward_elimination 0.0239, best_party 0.0208, cost_aware 0.0220, diversity_selection 0.0225, dynamic_selection 0.0434, equal_weights 0.0441, exhaustive_selection 0.0277, forward_selection 0.0373, learned_weights 0.0791, stacking 0.1266, threshold 0.1236, top_k 0.0689 | 6623232 | – |
| 5 | – | – | 0.0849 | 0.0846 | – | 28672 | – |
| 6 | – | – | 11.6127 | – | backward_elimination 0.0555, best_party 0.0578, cost_aware 0.0763, diversity_selection 0.0932, dynamic_selection 0.0447, equal_weights 0.0499, exhaustive_selection 0.0206, forward_selection 0.0246, learned_weights 0.0794, stacking 0.1469, threshold 0.1240, top_k 0.0466 | 6426624 | – |
| 7 | – | – | 0.1062 | 0.0682 | – | 20480 | – |
| 8 | – | – | 6.3016 | 0.0777 | – | – | – |
| 9 | – | – | 6.0534 | 0.0822 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
