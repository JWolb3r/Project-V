# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63275 | 0.87018 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60045 | 0.83965 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63291 | 0.88112 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63291 | 0.88112 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47367 | 0.88322 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56694 | 0.88732 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63291 | 0.88112 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63291 | 0.88112 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53881 | 0.88422 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55691 | 0.88698 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.56694 | 0.88732 |
| 2 | bank-marketing | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62301 | 0.88101 |
| 3 | bank-marketing | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57067 | 0.88179 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62399 | 0.85149 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60828 | 0.83037 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65478 | 0.88676 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65478 | 0.88676 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47742 | 0.88345 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55572 | 0.88787 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65478 | 0.88676 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.65478 | 0.88676 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.53130 | 0.88665 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.58536 | 0.88920 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57939 | 0.88466 |
| 4 | bank-marketing | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62417 | 0.86995 |
| 5 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 6 | bank-marketing | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60045 | 0.83965 |
| 7 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 8 | bank-marketing | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55114 | 0.87980 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.57051 | 0.88588 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62171 | 0.88897 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / cost_aware (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63528 | 0.87139 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62754 | 0.88190 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46887 | 0.88278 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51321 | 0.88256 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63528 | 0.87139 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.63528 | 0.87139 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61525 | 0.89052 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61794 | 0.88986 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62754 | 0.88190 |
| 9 | bank-marketing | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62754 | 0.88190 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.02417 | +0.02588 |
| 2 | best_party | 1 | paired | -0.05648 | -0.00464 |
| 2 | cost_aware | 1 | paired | -0.02402 | +0.03682 |
| 2 | diversity_selection | 1 | paired | -0.02402 | +0.03682 |
| 2 | dynamic_selection | 1 | paired | -0.18326 | +0.03893 |
| 2 | equal_weights | 1 | paired | -0.08998 | +0.04302 |
| 2 | exhaustive_selection | 1 | paired | -0.02402 | +0.03682 |
| 2 | forward_selection | 1 | paired | -0.02402 | +0.03682 |
| 2 | learned_weights | 1 | paired | -0.11812 | +0.03992 |
| 2 | stacking | 1 | paired | -0.10002 | +0.04268 |
| 2 | threshold | 1 | paired | -0.08998 | +0.04302 |
| 2 | top_k | 1 | paired | -0.03392 | +0.03671 |
| 3 | – | 7 | paired | -0.09211 | +0.03351 |
| 4 | backward_elimination | 7 | paired | -0.03879 | +0.00321 |
| 4 | best_party | 7 | paired | -0.05450 | -0.01791 |
| 4 | cost_aware | 7 | paired | -0.00800 | +0.03848 |
| 4 | diversity_selection | 7 | paired | -0.00800 | +0.03848 |
| 4 | dynamic_selection | 7 | paired | -0.18536 | +0.03517 |
| 4 | equal_weights | 7 | paired | -0.10706 | +0.03959 |
| 4 | exhaustive_selection | 7 | paired | -0.00800 | +0.03848 |
| 4 | forward_selection | 7 | paired | -0.00800 | +0.03848 |
| 4 | learned_weights | 7 | paired | -0.13148 | +0.03837 |
| 4 | stacking | 7 | paired | -0.07742 | +0.04092 |
| 4 | threshold | 7 | paired | -0.08339 | +0.03638 |
| 4 | top_k | 7 | paired | -0.03861 | +0.02167 |
| 6 | – | 1 | paired | -0.05648 | -0.00464 |
| 8 | – | 5 | paired | -0.09721 | +0.04191 |
| 9 | backward_elimination | 5 | paired | -0.07784 | +0.04799 |
| 9 | best_party | 5 | paired | -0.02664 | +0.05109 |
| 9 | cost_aware | 5 | paired | -0.01307 | +0.03351 |
| 9 | diversity_selection | 5 | paired | -0.02081 | +0.04401 |
| 9 | dynamic_selection | 5 | paired | -0.17948 | +0.04490 |
| 9 | equal_weights | 5 | paired | -0.13514 | +0.04468 |
| 9 | exhaustive_selection | 5 | paired | -0.01307 | +0.03351 |
| 9 | forward_selection | 5 | paired | -0.01307 | +0.03351 |
| 9 | learned_weights | 5 | paired | -0.03310 | +0.05264 |
| 9 | stacking | 5 | paired | -0.03041 | +0.05197 |
| 9 | threshold | 5 | paired | -0.02081 | +0.04401 |
| 9 | top_k | 5 | paired | -0.02081 | +0.04401 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06929 | +0.04519 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01503 | +0.03627 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18270 | +0.03966 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08193 | +0.02359 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03111 | +0.03413 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01503 | +0.03627 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04694 | +0.02569 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09423 | +0.04364 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01503 | +0.03627 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04587 | +0.00951 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01761 | +0.03977 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11073 | +0.04243 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06473 | +0.04114 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4893 | 0.1987 | – | – | – |
| 2 | – | – | 0.6119 | – | backward_elimination 0.1256, best_party 0.0388, cost_aware 0.0739, diversity_selection 0.1247, dynamic_selection 0.2101, equal_weights 0.1883, exhaustive_selection 0.0852, forward_selection 0.0972, learned_weights 0.1768, stacking 0.2814, threshold 0.1993, top_k 0.0939 | 5570560 | – |
| 3 | – | – | 0.0337 | 0.0911 | – | 831488 | – |
| 4 | – | – | 0.8418 | – | backward_elimination 0.0857, best_party 0.0297, cost_aware 0.0901, diversity_selection 0.1124, dynamic_selection 0.2380, equal_weights 0.2144, exhaustive_selection 0.0667, forward_selection 0.0941, learned_weights 0.2154, stacking 0.1762, threshold 0.1586, top_k 0.1049 | 5791744 | – |
| 5 | – | – | 0.3602 | 0.1079 | – | – | – |
| 6 | – | – | 0.0269 | 0.0921 | – | 675840 | – |
| 7 | – | – | 0.6216 | 0.0960 | – | – | – |
| 8 | – | – | 0.0361 | 0.1183 | – | 937984 | – |
| 9 | – | – | 0.5864 | – | backward_elimination 0.2247, best_party 0.0375, cost_aware 0.0709, diversity_selection 0.0900, dynamic_selection 0.2276, equal_weights 0.2197, exhaustive_selection 0.0764, forward_selection 0.0791, learned_weights 0.1878, stacking 0.2181, threshold 0.0792, top_k 0.0656 | 5922816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
