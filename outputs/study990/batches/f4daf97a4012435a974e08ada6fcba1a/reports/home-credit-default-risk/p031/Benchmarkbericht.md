# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 2 | home-credit-default-risk | naive_bayes | 123 | central | identity / 1 | 0.13729 | 0.13755 |
| 3 | home-credit-default-risk | naive_bayes | 42 | central | identity / 1 | 0.13492 | 0.13531 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19784 | 0.20001 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14299 | 0.14310 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17982 | 0.18058 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 4 | home-credit-default-risk | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.18011 | 0.18089 |
| 5 | home-credit-default-risk | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17631 | 0.17689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.13764 | 0.13793 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.12710 | 0.12785 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 6 | home-credit-default-risk | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.19759 | 0.19986 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14758 | 0.14762 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17143 | 0.17183 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 7 | home-credit-default-risk | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.17171 | 0.17212 |
| 8 | home-credit-default-risk | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.14685 | 0.14689 |
| 9 | home-credit-default-risk | naive_bayes | 456 | central | identity / 1 | 0.14307 | 0.14318 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | +0.04282 | +0.04333 |
| 4 | backward_elimination | 2 | paired | +0.04282 | +0.04333 |
| 4 | best_party | 2 | paired | +0.04282 | +0.04333 |
| 4 | cost_aware | 2 | paired | +0.04282 | +0.04333 |
| 4 | diversity_selection | 2 | paired | +0.04282 | +0.04333 |
| 4 | dynamic_selection | 2 | paired | +0.06054 | +0.06245 |
| 4 | equal_weights | 2 | paired | +0.00570 | +0.00554 |
| 4 | exhaustive_selection | 2 | paired | +0.04282 | +0.04333 |
| 4 | forward_selection | 2 | paired | +0.04282 | +0.04333 |
| 4 | learned_weights | 2 | paired | +0.04253 | +0.04302 |
| 4 | stacking | 2 | paired | +0.34168 | +0.78172 |
| 4 | threshold | 2 | paired | +0.04282 | +0.04333 |
| 4 | top_k | 2 | paired | +0.04282 | +0.04333 |
| 5 | – | 9 | paired | +0.02865 | +0.02894 |
| 6 | backward_elimination | 3 | paired | +0.01193 | +0.01158 |
| 6 | best_party | 3 | paired | +0.01193 | +0.01158 |
| 6 | cost_aware | 3 | paired | +0.01193 | +0.01158 |
| 6 | diversity_selection | 3 | paired | +0.01193 | +0.01158 |
| 6 | dynamic_selection | 3 | paired | +0.04139 | +0.04158 |
| 6 | equal_weights | 3 | paired | +0.00272 | +0.00262 |
| 6 | exhaustive_selection | 3 | paired | +0.01193 | +0.01158 |
| 6 | forward_selection | 3 | paired | +0.01193 | +0.01158 |
| 6 | learned_weights | 3 | paired | -0.00782 | -0.00746 |
| 6 | stacking | 3 | paired | +0.34405 | +0.78396 |
| 6 | threshold | 3 | paired | +0.01193 | +0.01158 |
| 6 | top_k | 3 | paired | +0.01193 | +0.01158 |
| 7 | backward_elimination | 9 | paired | +0.02865 | +0.02894 |
| 7 | best_party | 9 | paired | +0.02865 | +0.02894 |
| 7 | cost_aware | 9 | paired | +0.02865 | +0.02894 |
| 7 | diversity_selection | 9 | paired | +0.02865 | +0.02894 |
| 7 | dynamic_selection | 9 | paired | +0.05453 | +0.05668 |
| 7 | equal_weights | 9 | paired | +0.00452 | +0.00444 |
| 7 | exhaustive_selection | 9 | paired | +0.02865 | +0.02894 |
| 7 | forward_selection | 9 | paired | +0.02865 | +0.02894 |
| 7 | learned_weights | 9 | paired | +0.02836 | +0.02865 |
| 7 | stacking | 9 | paired | +0.33590 | +0.77609 |
| 7 | threshold | 9 | paired | +0.02865 | +0.02894 |
| 7 | top_k | 9 | paired | +0.02865 | +0.02894 |
| 8 | – | 3 | paired | +0.01193 | +0.01158 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00431 | +0.00420 |
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.34054 | +0.78059 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.05215 | +0.05357 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02102 | +0.02140 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02780 | +0.02795 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3922 | 2.2825 | – | 6201344 | – |
| 2 | – | – | 8.5392 | 2.6250 | – | – | – |
| 3 | – | – | 11.8721 | 2.7006 | – | – | – |
| 4 | – | – | 3.0942 | – | backward_elimination 1.0343, best_party 1.7297, cost_aware 1.6534, diversity_selection 1.9486, dynamic_selection 3.2853, equal_weights 3.0578, exhaustive_selection 1.4234, forward_selection 2.5512, learned_weights 3.4217, stacking 3.7040, threshold 1.6390, top_k 1.7526 | 34045952 | – |
| 5 | – | – | 0.1606 | 2.1042 | – | 5701632 | – |
| 6 | – | – | 4.5970 | – | backward_elimination 0.9804, best_party 1.0346, cost_aware 1.2116, diversity_selection 1.6485, dynamic_selection 3.0039, equal_weights 3.6293, exhaustive_selection 1.3014, forward_selection 1.4418, learned_weights 2.0477, stacking 2.9648, threshold 1.1954, top_k 0.9498 | 22339584 | – |
| 7 | – | – | 2.4108 | – | backward_elimination 1.4184, best_party 1.7355, cost_aware 1.3628, diversity_selection 1.4944, dynamic_selection 2.4250, equal_weights 3.0019, exhaustive_selection 1.5026, forward_selection 1.3732, learned_weights 3.2844, stacking 4.0701, threshold 1.5707, top_k 1.7722 | 30814208 | – |
| 8 | – | – | 0.1818 | 1.4765 | – | 6889472 | – |
| 9 | – | – | 10.8175 | 2.3939 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
