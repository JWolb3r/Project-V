# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.09617 | 0.11291 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14489 | 0.11563 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14005 | 0.07385 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14005 | 0.07385 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14489 | 0.11563 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14584 | 0.15185 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.09003 | 0.09575 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14489 | 0.11563 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14489 | 0.11563 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.11799 | 0.06766 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.25629 | 0.59764 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14005 | 0.07385 |
| 2 | forest-cover-type | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14489 | 0.11563 |
| 3 | forest-cover-type | naive_bayes | 42 | central | identity / 1 | 0.12480 | 0.08683 |
| 4 | forest-cover-type | naive_bayes | 123 | central | identity / 1 | 0.12831 | 0.08879 |
| 5 | forest-cover-type | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14005 | 0.07385 |
| 6 | forest-cover-type | naive_bayes | 456 | central | identity / 1 | 0.12910 | 0.08964 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.10343 | 0.09486 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.14630 | 0.19153 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.08140 | 0.06292 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.10266 | 0.09535 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.34121 | 0.61410 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.10343 | 0.09486 |
| 7 | forest-cover-type | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12952 | 0.09541 |
| 8 | forest-cover-type | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.06337 | 0.06532 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15361 | 0.11828 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12655 | 0.10545 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15361 | 0.11828 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15361 | 0.11828 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12616 | 0.17323 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.09585 | 0.09468 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15361 | 0.11828 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.15361 | 0.11828 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.09401 | 0.11251 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.26450 | 0.61703 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12655 | 0.10545 |
| 9 | forest-cover-type | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.12655 | 0.10545 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.03293 | +0.02327 |
| 2 | backward_elimination | 3 | paired | +0.02009 | +0.02880 |
| 2 | best_party | 3 | paired | +0.01525 | -0.01298 |
| 2 | cost_aware | 3 | paired | +0.01525 | -0.01298 |
| 2 | diversity_selection | 3 | paired | +0.02009 | +0.02880 |
| 2 | dynamic_selection | 3 | paired | +0.02103 | +0.06502 |
| 2 | equal_weights | 3 | paired | -0.03477 | +0.00892 |
| 2 | exhaustive_selection | 3 | paired | +0.02009 | +0.02880 |
| 2 | forward_selection | 3 | paired | +0.02009 | +0.02880 |
| 2 | learned_weights | 3 | paired | -0.00681 | -0.01917 |
| 2 | stacking | 3 | paired | +0.13149 | +0.51080 |
| 2 | threshold | 3 | paired | +0.01525 | -0.01298 |
| 2 | top_k | 3 | paired | +0.02009 | +0.02880 |
| 5 | – | 3 | paired | +0.01525 | -0.01298 |
| 7 | backward_elimination | 4 | paired | +0.00121 | +0.00662 |
| 7 | best_party | 4 | paired | -0.02488 | +0.00607 |
| 7 | cost_aware | 4 | paired | +0.00121 | +0.00662 |
| 7 | diversity_selection | 4 | paired | +0.00121 | +0.00662 |
| 7 | dynamic_selection | 4 | paired | +0.01799 | +0.10273 |
| 7 | equal_weights | 4 | paired | -0.04692 | -0.02587 |
| 7 | exhaustive_selection | 4 | paired | +0.00121 | +0.00662 |
| 7 | forward_selection | 4 | paired | +0.00121 | +0.00662 |
| 7 | learned_weights | 4 | paired | -0.02565 | +0.00656 |
| 7 | stacking | 4 | paired | +0.21290 | +0.52530 |
| 7 | threshold | 4 | paired | -0.02488 | +0.00607 |
| 7 | top_k | 4 | paired | +0.00121 | +0.00662 |
| 8 | – | 4 | paired | -0.06494 | -0.02348 |
| 9 | backward_elimination | 6 | paired | +0.02451 | +0.02864 |
| 9 | best_party | 6 | paired | -0.00255 | +0.01581 |
| 9 | cost_aware | 6 | paired | +0.02451 | +0.02864 |
| 9 | diversity_selection | 6 | paired | +0.02451 | +0.02864 |
| 9 | dynamic_selection | 6 | paired | -0.00294 | +0.08359 |
| 9 | equal_weights | 6 | paired | -0.03325 | +0.00503 |
| 9 | exhaustive_selection | 6 | paired | +0.02451 | +0.02864 |
| 9 | forward_selection | 6 | paired | +0.02451 | +0.02864 |
| 9 | learned_weights | 6 | paired | -0.03509 | +0.02287 |
| 9 | stacking | 6 | paired | +0.13540 | +0.52739 |
| 9 | threshold | 6 | paired | -0.00255 | +0.01581 |
| 9 | top_k | 6 | paired | -0.00255 | +0.01581 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.00625 | +0.01708 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03831 | -0.00397 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00406 | +0.00297 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01365 | +0.00743 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01203 | +0.08378 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.01527 | +0.02135 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02754 | -0.00439 |
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | +0.15993 | +0.52117 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02252 | +0.00342 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.00406 | +0.00297 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2043 | 0.9198 | – | 11681792 | – |
| 2 | – | – | 3.0196 | – | backward_elimination 2.3642, best_party 1.2935, cost_aware 1.5204, diversity_selection 2.0687, dynamic_selection 3.3952, equal_weights 2.8572, exhaustive_selection 2.0404, forward_selection 2.6657, learned_weights 3.4393, stacking 3.0221, threshold 1.2511, top_k 2.1918 | 25628672 | – |
| 3 | – | – | 2.7841 | 1.4423 | – | – | – |
| 4 | – | – | 2.9751 | 2.0972 | – | – | – |
| 5 | – | – | 0.1981 | 0.9967 | – | 17494016 | – |
| 6 | – | – | 3.0276 | 2.0226 | – | – | – |
| 7 | – | – | 2.4297 | – | backward_elimination 3.2016, best_party 1.0772, cost_aware 2.2184, diversity_selection 1.8674, dynamic_selection 3.8414, equal_weights 2.9498, exhaustive_selection 2.2469, forward_selection 2.3512, learned_weights 2.7200, stacking 4.0289, threshold 1.4399, top_k 2.0246 | 19324928 | – |
| 8 | – | – | 0.2230 | 0.7385 | – | 11956224 | – |
| 9 | – | – | 2.7670 | – | backward_elimination 1.9806, best_party 1.0082, cost_aware 2.2368, diversity_selection 2.2270, dynamic_selection 2.8210, equal_weights 3.8805, exhaustive_selection 1.9725, forward_selection 2.0450, learned_weights 5.1332, stacking 3.0967, threshold 1.0700, top_k 1.4627 | 18538496 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
