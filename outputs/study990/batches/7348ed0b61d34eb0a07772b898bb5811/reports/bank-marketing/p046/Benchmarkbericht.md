# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61664 | 0.85724 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53555 | 0.88367 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59944 | 0.87460 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60375 | 0.87515 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.54285 | 0.88488 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59944 | 0.87460 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65143 | 0.87394 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.62662 | 0.86807 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.53837 | 0.88544 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61464 | 0.88035 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63412 | 0.88311 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.57374 | 0.88787 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61464 | 0.88035 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.66345 | 0.88367 |
| 5 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60385 | 0.88123 |
| 6 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 7 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60404 | 0.81522 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56796 | 0.81500 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60267 | 0.87416 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.56823 | 0.88356 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63875 | 0.87095 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.61627 | 0.87559 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.55906 | 0.88300 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.63875 | 0.87095 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.65074 | 0.86332 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.00550 | +0.02964 |
| 2 | best_party | 1 | paired | -0.04029 | +0.01294 |
| 2 | cost_aware | 1 | paired | -0.00550 | +0.02964 |
| 2 | diversity_selection | 1 | paired | -0.00550 | +0.02964 |
| 2 | dynamic_selection | 1 | paired | -0.12138 | +0.03937 |
| 2 | equal_weights | 1 | paired | -0.05749 | +0.03030 |
| 2 | exhaustive_selection | 1 | paired | -0.00550 | +0.02964 |
| 2 | forward_selection | 1 | paired | -0.00550 | +0.02964 |
| 2 | learned_weights | 1 | paired | -0.05318 | +0.03085 |
| 2 | stacking | 1 | paired | -0.11408 | +0.04058 |
| 2 | threshold | 1 | paired | -0.05749 | +0.03030 |
| 2 | top_k | 1 | paired | -0.00550 | +0.02964 |
| 4 | backward_elimination | 6 | paired | +0.00067 | +0.03539 |
| 4 | best_party | 6 | paired | -0.03616 | +0.01979 |
| 4 | cost_aware | 6 | paired | +0.00067 | +0.03539 |
| 4 | diversity_selection | 6 | paired | +0.00067 | +0.03539 |
| 4 | dynamic_selection | 6 | paired | -0.12441 | +0.03716 |
| 4 | equal_weights | 6 | paired | -0.04814 | +0.03207 |
| 4 | exhaustive_selection | 6 | paired | +0.00067 | +0.03539 |
| 4 | forward_selection | 6 | paired | +0.00067 | +0.03539 |
| 4 | learned_weights | 6 | paired | -0.02866 | +0.03483 |
| 4 | stacking | 6 | paired | -0.08904 | +0.03959 |
| 4 | threshold | 6 | paired | -0.04814 | +0.03207 |
| 4 | top_k | 6 | paired | +0.00067 | +0.03539 |
| 5 | – | 6 | paired | -0.05893 | +0.03295 |
| 7 | – | 3 | paired | -0.04431 | -0.02267 |
| 8 | – | 1 | paired | -0.08897 | -0.02930 |
| 9 | backward_elimination | 3 | paired | +0.00239 | +0.02543 |
| 9 | best_party | 3 | paired | -0.04568 | +0.03627 |
| 9 | cost_aware | 3 | paired | +0.00239 | +0.02543 |
| 9 | diversity_selection | 3 | paired | +0.00239 | +0.02543 |
| 9 | dynamic_selection | 3 | paired | -0.08012 | +0.04567 |
| 9 | equal_weights | 3 | paired | -0.00960 | +0.03306 |
| 9 | exhaustive_selection | 3 | paired | +0.00239 | +0.02543 |
| 9 | forward_selection | 3 | paired | +0.00239 | +0.02543 |
| 9 | learned_weights | 3 | paired | -0.03208 | +0.03771 |
| 9 | stacking | 3 | paired | -0.08929 | +0.04512 |
| 9 | threshold | 3 | paired | -0.00960 | +0.03306 |
| 9 | top_k | 3 | paired | +0.00239 | +0.02543 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06407 | -0.00634 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10864 | +0.04073 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09747 | +0.04176 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04071 | +0.02300 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03797 | +0.03446 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03841 | +0.03181 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03841 | +0.03181 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00081 | +0.03015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2097 | 0.0831 | – | – | – |
| 2 | – | – | 0.2133 | – | backward_elimination 0.0659, best_party 0.0294, cost_aware 0.0628, diversity_selection 0.0590, dynamic_selection 0.1067, equal_weights 0.0905, exhaustive_selection 0.0658, forward_selection 0.0574, learned_weights 0.1030, stacking 0.1170, threshold 0.1254, top_k 0.0688 | 5120000 | – |
| 3 | – | – | 0.2093 | 0.0752 | – | – | – |
| 4 | – | – | 0.2305 | – | backward_elimination 0.0860, best_party 0.0226, cost_aware 0.0826, diversity_selection 0.0547, dynamic_selection 0.0706, equal_weights 0.1143, exhaustive_selection 0.0769, forward_selection 0.0636, learned_weights 0.1188, stacking 0.0829, threshold 0.0985, top_k 0.0608 | 6828032 | – |
| 5 | – | – | 0.0205 | 0.0406 | – | 765952 | – |
| 6 | – | – | 0.1988 | 0.0932 | – | – | – |
| 7 | – | – | 0.0182 | 0.0385 | – | 1589248 | – |
| 8 | – | – | 0.0199 | 0.0403 | – | 806912 | – |
| 9 | – | – | 0.2248 | – | backward_elimination 0.0852, best_party 0.0388, cost_aware 0.1374, diversity_selection 0.1035, dynamic_selection 0.1226, equal_weights 0.1279, exhaustive_selection 0.0699, forward_selection 0.0928, learned_weights 0.1136, stacking 0.1418, threshold 0.1348, top_k 0.1239 | 5513216 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
