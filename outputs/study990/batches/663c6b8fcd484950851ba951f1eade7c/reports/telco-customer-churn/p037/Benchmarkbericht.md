# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | naive_bayes | 123 | central | identity / 1 | 0.68896 | 0.70972 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71849 | 0.75089 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70395 | 0.73101 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72279 | 0.77786 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69455 | 0.71966 |
| 2 | telco-customer-churn | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72017 | 0.74734 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69954 | 0.72037 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70042 | 0.72108 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.74575 | 0.79063 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69954 | 0.72037 |
| 3 | telco-customer-churn | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |
| 4 | telco-customer-churn | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70531 | 0.73314 |
| 5 | telco-customer-churn | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 6 | telco-customer-churn | naive_bayes | 42 | central | identity / 1 | 0.68988 | 0.71327 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.72100 | 0.75231 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70597 | 0.73172 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.73858 | 0.79134 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.69589 | 0.71824 |
| 7 | telco-customer-churn | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.71029 | 0.73740 |
| 8 | telco-customer-churn | naive_bayes | 456 | central | identity / 1 | 0.68871 | 0.70759 |
| 9 | telco-customer-churn | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 0.70126 | 0.72392 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 6 | paired | +0.01544 | +0.01987 |
| 2 | best_party | 6 | paired | +0.01544 | +0.01987 |
| 2 | cost_aware | 6 | paired | +0.01544 | +0.01987 |
| 2 | diversity_selection | 6 | paired | +0.01544 | +0.01987 |
| 2 | dynamic_selection | 6 | paired | +0.02861 | +0.03762 |
| 2 | equal_weights | 6 | paired | +0.00467 | +0.00639 |
| 2 | exhaustive_selection | 6 | paired | +0.01544 | +0.01987 |
| 2 | forward_selection | 6 | paired | +0.01544 | +0.01987 |
| 2 | learned_weights | 6 | paired | +0.01408 | +0.01774 |
| 2 | stacking | 6 | paired | +0.03291 | +0.06458 |
| 2 | threshold | 6 | paired | +0.00467 | +0.00639 |
| 2 | top_k | 6 | paired | +0.01544 | +0.01987 |
| 3 | backward_elimination | 8 | paired | +0.01255 | +0.01632 |
| 3 | best_party | 8 | paired | +0.01255 | +0.01632 |
| 3 | cost_aware | 8 | paired | +0.01255 | +0.01632 |
| 3 | diversity_selection | 8 | paired | +0.01255 | +0.01632 |
| 3 | dynamic_selection | 8 | paired | +0.03146 | +0.03974 |
| 3 | equal_weights | 8 | paired | +0.01082 | +0.01278 |
| 3 | exhaustive_selection | 8 | paired | +0.01255 | +0.01632 |
| 3 | forward_selection | 8 | paired | +0.01255 | +0.01632 |
| 3 | learned_weights | 8 | paired | +0.01171 | +0.01348 |
| 3 | stacking | 8 | paired | +0.05703 | +0.08304 |
| 3 | threshold | 8 | paired | +0.01082 | +0.01278 |
| 3 | top_k | 8 | paired | +0.01255 | +0.01632 |
| 4 | – | 6 | paired | +0.01544 | +0.01987 |
| 5 | – | 1 | paired | +0.02133 | +0.02768 |
| 7 | backward_elimination | 1 | paired | +0.02133 | +0.02768 |
| 7 | best_party | 1 | paired | +0.02133 | +0.02768 |
| 7 | cost_aware | 1 | paired | +0.02133 | +0.02768 |
| 7 | diversity_selection | 1 | paired | +0.00692 | +0.00852 |
| 7 | dynamic_selection | 1 | paired | +0.03203 | +0.04258 |
| 7 | equal_weights | 1 | paired | +0.00692 | +0.00852 |
| 7 | exhaustive_selection | 1 | paired | +0.02133 | +0.02768 |
| 7 | forward_selection | 1 | paired | +0.02133 | +0.02768 |
| 7 | learned_weights | 1 | paired | +0.01701 | +0.02200 |
| 7 | stacking | 1 | paired | +0.04961 | +0.08162 |
| 7 | threshold | 1 | paired | +0.00692 | +0.00852 |
| 7 | top_k | 1 | paired | +0.02133 | +0.02768 |
| 9 | – | 8 | paired | +0.01255 | +0.01632 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.04652 | +0.07641 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01164 | +0.01490 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.03070 | +0.03998 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01426 | +0.01774 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.00747 | +0.00923 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 2 / encoded_column / BALANCED | 3/3 | +0.01644 | +0.02129 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1763 | 0.0477 | – | – | – |
| 2 | – | – | 0.0839 | – | backward_elimination 0.1080, best_party 0.0501, cost_aware 0.0471, diversity_selection 0.1116, dynamic_selection 0.1241, equal_weights 0.1379, exhaustive_selection 0.0558, forward_selection 0.0354, learned_weights 0.0742, stacking 0.0815, threshold 0.0790, top_k 0.0527 | 6586368 | – |
| 3 | – | – | 0.1028 | – | backward_elimination 0.0372, best_party 0.0491, cost_aware 0.0355, diversity_selection 0.0525, dynamic_selection 0.0687, equal_weights 0.1578, exhaustive_selection 0.0385, forward_selection 0.0381, learned_weights 0.0694, stacking 0.0723, threshold 0.0772, top_k 0.0500 | 6492160 | – |
| 4 | – | – | 0.0785 | 0.0257 | – | 94208 | – |
| 5 | – | – | 0.0196 | 0.0252 | – | 16384 | – |
| 6 | – | – | 0.1561 | 0.0456 | – | – | – |
| 7 | – | – | 0.0839 | – | backward_elimination 0.0447, best_party 0.0260, cost_aware 0.0246, diversity_selection 0.0763, dynamic_selection 0.0707, equal_weights 0.0759, exhaustive_selection 0.0549, forward_selection 0.0418, learned_weights 0.0744, stacking 0.1064, threshold 0.0784, top_k 0.0417 | 6336512 | – |
| 8 | – | – | 0.1259 | 0.0377 | – | – | – |
| 9 | – | – | 0.0292 | 0.0253 | – | 16384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
