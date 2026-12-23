# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.63061 | 0.73527 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.62489 | 0.74521 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.61331 | 0.74237 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 1 | telco-customer-churn | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66102 | 0.73031 |
| 2 | telco-customer-churn | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 3 | telco-customer-churn | neural_network | 42 | central | identity / 1 | 0.69236 | 0.74521 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68524 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68524 | 0.75515 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.67403 | 0.77573 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / learned_weights (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69591 | 0.76508 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66037 | 0.77289 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 4 | telco-customer-churn | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.69407 | 0.76366 |
| 5 | telco-customer-churn | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.68524 | 0.75515 |
| 6 | telco-customer-churn | neural_network | 456 | central | identity / 1 | 0.74130 | 0.80979 |
| 7 | telco-customer-churn | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 8 | telco-customer-churn | neural_network | 123 | central | identity / 1 | 0.67759 | 0.76366 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / stacking | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |
| 9 | telco-customer-churn | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.42349 | 0.73456 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.08028 | -0.07949 |
| 1 | best_party | 6 | paired | -0.08028 | -0.07949 |
| 1 | cost_aware | 6 | paired | -0.08028 | -0.07949 |
| 1 | diversity_selection | 6 | paired | -0.08028 | -0.07949 |
| 1 | dynamic_selection | 6 | paired | -0.31781 | -0.07523 |
| 1 | equal_weights | 6 | paired | -0.11069 | -0.07452 |
| 1 | exhaustive_selection | 6 | paired | -0.08028 | -0.07949 |
| 1 | forward_selection | 6 | paired | -0.08028 | -0.07949 |
| 1 | learned_weights | 6 | paired | -0.11641 | -0.06458 |
| 1 | stacking | 6 | paired | -0.12799 | -0.06742 |
| 1 | threshold | 6 | paired | -0.08028 | -0.07949 |
| 1 | top_k | 6 | paired | -0.08028 | -0.07949 |
| 2 | – | 6 | paired | -0.31781 | -0.07523 |
| 4 | backward_elimination | 8 | paired | +0.01648 | +0.00000 |
| 4 | best_party | 8 | paired | +0.00765 | -0.00852 |
| 4 | cost_aware | 8 | paired | +0.00765 | -0.00852 |
| 4 | diversity_selection | 8 | paired | +0.01648 | +0.00000 |
| 4 | dynamic_selection | 8 | paired | -0.00356 | +0.01207 |
| 4 | equal_weights | 8 | paired | +0.01648 | +0.00000 |
| 4 | exhaustive_selection | 8 | paired | +0.01648 | +0.00000 |
| 4 | forward_selection | 8 | paired | +0.01648 | +0.00000 |
| 4 | learned_weights | 8 | paired | +0.01832 | +0.00142 |
| 4 | stacking | 8 | paired | -0.01722 | +0.00923 |
| 4 | threshold | 8 | paired | +0.01648 | +0.00000 |
| 4 | top_k | 8 | paired | +0.01648 | +0.00000 |
| 5 | – | 8 | paired | +0.00765 | -0.00852 |
| 7 | – | 3 | paired | -0.26887 | -0.01065 |
| 9 | backward_elimination | 3 | paired | -0.26887 | -0.01065 |
| 9 | best_party | 3 | paired | -0.26887 | -0.01065 |
| 9 | cost_aware | 3 | paired | -0.26887 | -0.01065 |
| 9 | diversity_selection | 3 | paired | -0.26887 | -0.01065 |
| 9 | dynamic_selection | 3 | paired | -0.26887 | -0.01065 |
| 9 | equal_weights | 3 | paired | -0.26887 | -0.01065 |
| 9 | exhaustive_selection | 3 | paired | -0.26887 | -0.01065 |
| 9 | forward_selection | 3 | paired | -0.26887 | -0.01065 |
| 9 | learned_weights | 3 | paired | -0.26887 | -0.01065 |
| 9 | stacking | 3 | paired | -0.26887 | -0.01065 |
| 9 | threshold | 3 | paired | -0.26887 | -0.01065 |
| 9 | top_k | 3 | paired | -0.26887 | -0.01065 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.13803 | -0.02295 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.19301 | -0.03146 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12103 | -0.02839 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11383 | -0.03288 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11383 | -0.03288 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.19675 | -0.02460 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12232 | -0.02460 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11089 | -0.03004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.1536 | – | backward_elimination 0.0321, best_party 0.0423, cost_aware 0.0252, diversity_selection 0.0252, dynamic_selection 0.0484, equal_weights 0.0513, exhaustive_selection 0.0257, forward_selection 0.0250, learned_weights 0.0485, stacking 0.0474, threshold 0.0237, top_k 0.0226 | 6279168 | – |
| 2 | – | – | 0.0614 | 0.0302 | – | 16384 | – |
| 3 | – | – | 7.4283 | 0.0785 | – | – | – |
| 4 | – | – | 9.1894 | – | backward_elimination 0.0488, best_party 0.0267, cost_aware 0.0253, diversity_selection 0.1454, dynamic_selection 0.0923, equal_weights 0.0882, exhaustive_selection 0.1177, forward_selection 0.0904, learned_weights 0.1036, stacking 0.0947, threshold 0.1049, top_k 0.0923 | 5431296 | – |
| 5 | – | – | 0.0667 | 0.0324 | – | 32768 | – |
| 6 | – | – | 6.6686 | 0.0564 | – | – | – |
| 7 | – | – | 0.0315 | 0.0305 | – | 57344 | – |
| 8 | – | – | 6.6362 | 0.0898 | – | – | – |
| 9 | – | – | 0.6315 | – | backward_elimination 0.0840, best_party 0.0637, cost_aware 0.0733, diversity_selection 0.0677, dynamic_selection 0.0469, equal_weights 0.0549, exhaustive_selection 0.0420, forward_selection 0.0268, learned_weights 0.0458, stacking 0.0576, threshold 0.0493, top_k 0.0243 | 6201344 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
