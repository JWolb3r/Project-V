# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20151 | 0.20853 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20151 | 0.20853 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.25614 | 0.25858 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20027 | 0.20759 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20151 | 0.20853 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.20636 | 0.21583 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.33690 | 0.36987 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.22196 | 0.22459 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30649 | 0.33819 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.30720 | 0.34090 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.22028 | 0.21619 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.29632 | 0.29839 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.21641 | 0.21306 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24345 | 0.53959 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.24684 | 0.24848 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.16886 | 0.17827 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.22028 | 0.21619 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.00629 | -0.00227 |
| 2 | best_party | 3 | paired | -0.01114 | -0.00958 |
| 2 | cost_aware | 3 | paired | -0.01114 | -0.00958 |
| 2 | diversity_selection | 3 | paired | -0.00629 | -0.00227 |
| 2 | dynamic_selection | 3 | paired | +0.04349 | +0.04047 |
| 2 | equal_weights | 3 | paired | -0.00629 | -0.00227 |
| 2 | exhaustive_selection | 3 | paired | -0.00629 | -0.00227 |
| 2 | forward_selection | 3 | paired | -0.00629 | -0.00227 |
| 2 | learned_weights | 3 | paired | -0.01238 | -0.01051 |
| 2 | stacking | 3 | paired | +0.02203 | +0.32516 |
| 2 | threshold | 3 | paired | -0.01114 | -0.00958 |
| 2 | top_k | 3 | paired | -0.00629 | -0.00227 |
| 4 | – | 8 | paired | +0.10304 | +0.13296 |
| 5 | backward_elimination | 8 | paired | +0.10304 | +0.13296 |
| 5 | best_party | 8 | paired | +0.10304 | +0.13296 |
| 5 | cost_aware | 8 | paired | +0.10304 | +0.13296 |
| 5 | diversity_selection | 8 | paired | +0.10304 | +0.13296 |
| 5 | dynamic_selection | 8 | paired | +0.13274 | +0.16193 |
| 5 | equal_weights | 8 | paired | +0.01780 | +0.01665 |
| 5 | exhaustive_selection | 8 | paired | +0.10304 | +0.13296 |
| 5 | forward_selection | 8 | paired | +0.10304 | +0.13296 |
| 5 | learned_weights | 8 | paired | +0.10233 | +0.13025 |
| 5 | stacking | 8 | paired | +0.03032 | +0.33460 |
| 5 | threshold | 8 | paired | +0.10304 | +0.13296 |
| 5 | top_k | 8 | paired | +0.10304 | +0.13296 |
| 6 | backward_elimination | 1 | paired | +0.00265 | +0.00558 |
| 6 | best_party | 1 | paired | -0.02392 | -0.02672 |
| 6 | cost_aware | 1 | paired | +0.00265 | +0.00558 |
| 6 | diversity_selection | 1 | paired | +0.00265 | +0.00558 |
| 6 | dynamic_selection | 1 | paired | +0.05212 | +0.05549 |
| 6 | equal_weights | 1 | paired | +0.00265 | +0.00558 |
| 6 | exhaustive_selection | 1 | paired | +0.00265 | +0.00558 |
| 6 | forward_selection | 1 | paired | +0.00265 | +0.00558 |
| 6 | learned_weights | 1 | paired | -0.02778 | -0.02985 |
| 6 | stacking | 1 | paired | -0.00074 | +0.29668 |
| 6 | threshold | 1 | paired | +0.00265 | +0.00558 |
| 6 | top_k | 1 | paired | +0.00265 | +0.00558 |
| 7 | – | 3 | paired | -0.04378 | -0.03983 |
| 9 | – | 1 | paired | -0.02392 | -0.02672 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03313 | +0.04542 |
| naive_bayes | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03152 | +0.04299 |
| naive_bayes | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03313 | +0.04542 |
| naive_bayes | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03313 | +0.04542 |
| naive_bayes | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03313 | +0.04542 |
| naive_bayes | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01178 | +0.02214 |
| naive_bayes | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02266 | +0.03222 |
| naive_bayes | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02072 | +0.02996 |
| naive_bayes | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03152 | +0.04299 |
| naive_bayes | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07612 | +0.08596 |
| naive_bayes | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.03313 | +0.04542 |
| naive_bayes | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00472 | +0.00665 |
| naive_bayes | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.01720 | +0.31881 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.7682 | 1.8785 | – | – | – |
| 2 | – | – | 1.3015 | – | backward_elimination 1.6357, best_party 0.6621, cost_aware 0.7048, diversity_selection 1.4327, dynamic_selection 1.4363, equal_weights 1.4547, exhaustive_selection 1.4668, forward_selection 1.5703, learned_weights 1.4900, stacking 1.6064, threshold 0.8263, top_k 1.6730 | 93986816 | – |
| 3 | – | – | 4.3657 | 1.6345 | – | – | – |
| 4 | – | – | 0.0410 | 0.7261 | – | 15953920 | – |
| 5 | – | – | 1.2294 | – | backward_elimination 0.7922, best_party 0.8351, cost_aware 0.7632, diversity_selection 0.7751, dynamic_selection 1.7135, equal_weights 1.7020, exhaustive_selection 0.8191, forward_selection 0.6794, learned_weights 1.4764, stacking 1.6555, threshold 0.7276, top_k 0.7557 | 93749248 | – |
| 6 | – | – | 1.9115 | – | backward_elimination 1.4885, best_party 0.8657, cost_aware 1.8597, diversity_selection 1.5996, dynamic_selection 1.5451, equal_weights 1.5373, exhaustive_selection 1.5821, forward_selection 1.4607, learned_weights 1.4023, stacking 1.3611, threshold 1.5609, top_k 1.6123 | 96649216 | – |
| 7 | – | – | 0.0429 | 0.6860 | – | 13340672 | – |
| 8 | – | – | 4.3699 | 1.1770 | – | – | – |
| 9 | – | – | 0.0425 | 0.8300 | – | 13160448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
