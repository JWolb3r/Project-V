# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | naive_bayes | 42 | central | identity / 1 | 0.76252 | 0.96413 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78807 | 0.97275 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78472 | 0.97313 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78472 | 0.97313 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79000 | 0.97356 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78641 | 0.97819 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78252 | 0.97113 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78807 | 0.97275 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78807 | 0.97275 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78760 | 0.97306 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52953 | 0.97700 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78129 | 0.97231 |
| 2 | scania-aps-failure | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78807 | 0.97275 |
| 3 | scania-aps-failure | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77849 | 0.96969 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79022 | 0.97313 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78288 | 0.97325 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78288 | 0.97325 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79022 | 0.97313 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79080 | 0.97844 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77841 | 0.97125 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79022 | 0.97313 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79022 | 0.97313 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78481 | 0.97331 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51206 | 0.97656 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77841 | 0.97125 |
| 4 | scania-aps-failure | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79022 | 0.97313 |
| 5 | scania-aps-failure | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77590 | 0.96944 |
| 6 | scania-aps-failure | naive_bayes | 456 | central | identity / 1 | 0.76737 | 0.96550 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78166 | 0.97188 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77590 | 0.96944 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77590 | 0.96944 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77590 | 0.96944 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78176 | 0.97694 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77915 | 0.97106 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78166 | 0.97188 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77590 | 0.96944 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78641 | 0.97256 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.49407 | 0.97656 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77915 | 0.97106 |
| 7 | scania-aps-failure | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78166 | 0.97188 |
| 8 | scania-aps-failure | naive_bayes | 123 | central | identity / 1 | 0.76160 | 0.96388 |
| 9 | scania-aps-failure | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78626 | 0.97088 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.02554 | +0.00862 |
| 2 | best_party | 1 | paired | +0.02220 | +0.00900 |
| 2 | cost_aware | 1 | paired | +0.02220 | +0.00900 |
| 2 | diversity_selection | 1 | paired | +0.02747 | +0.00944 |
| 2 | dynamic_selection | 1 | paired | +0.02389 | +0.01406 |
| 2 | equal_weights | 1 | paired | +0.02000 | +0.00700 |
| 2 | exhaustive_selection | 1 | paired | +0.02554 | +0.00862 |
| 2 | forward_selection | 1 | paired | +0.02554 | +0.00862 |
| 2 | learned_weights | 1 | paired | +0.02508 | +0.00894 |
| 2 | stacking | 1 | paired | -0.23299 | +0.01287 |
| 2 | threshold | 1 | paired | +0.01876 | +0.00819 |
| 2 | top_k | 1 | paired | +0.02554 | +0.00862 |
| 3 | – | 1 | paired | +0.01596 | +0.00556 |
| 4 | backward_elimination | 6 | paired | +0.02285 | +0.00762 |
| 4 | best_party | 6 | paired | +0.01551 | +0.00775 |
| 4 | cost_aware | 6 | paired | +0.01551 | +0.00775 |
| 4 | diversity_selection | 6 | paired | +0.02285 | +0.00762 |
| 4 | dynamic_selection | 6 | paired | +0.02344 | +0.01294 |
| 4 | equal_weights | 6 | paired | +0.01104 | +0.00575 |
| 4 | exhaustive_selection | 6 | paired | +0.02285 | +0.00762 |
| 4 | forward_selection | 6 | paired | +0.02285 | +0.00762 |
| 4 | learned_weights | 6 | paired | +0.01745 | +0.00781 |
| 4 | stacking | 6 | paired | -0.25530 | +0.01106 |
| 4 | threshold | 6 | paired | +0.01104 | +0.00575 |
| 4 | top_k | 6 | paired | +0.02285 | +0.00762 |
| 5 | – | 8 | paired | +0.01430 | +0.00556 |
| 7 | backward_elimination | 8 | paired | +0.02006 | +0.00800 |
| 7 | best_party | 8 | paired | +0.01430 | +0.00556 |
| 7 | cost_aware | 8 | paired | +0.01430 | +0.00556 |
| 7 | diversity_selection | 8 | paired | +0.01430 | +0.00556 |
| 7 | dynamic_selection | 8 | paired | +0.02016 | +0.01306 |
| 7 | equal_weights | 8 | paired | +0.01755 | +0.00719 |
| 7 | exhaustive_selection | 8 | paired | +0.02006 | +0.00800 |
| 7 | forward_selection | 8 | paired | +0.01430 | +0.00556 |
| 7 | learned_weights | 8 | paired | +0.02482 | +0.00869 |
| 7 | stacking | 8 | paired | -0.26753 | +0.01269 |
| 7 | threshold | 8 | paired | +0.01755 | +0.00719 |
| 7 | top_k | 8 | paired | +0.02006 | +0.00800 |
| 9 | – | 6 | paired | +0.01889 | +0.00538 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01579 | +0.00704 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01734 | +0.00744 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01734 | +0.00744 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02154 | +0.00754 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02245 | +0.00848 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01639 | +0.00550 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02250 | +0.01335 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.01620 | +0.00665 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02282 | +0.00808 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.02090 | +0.00727 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.25194 | +0.01221 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.6887 | 0.4128 | – | – | – |
| 2 | – | – | 1.3961 | – | backward_elimination 0.2751, best_party 0.1059, cost_aware 0.0883, diversity_selection 0.2572, dynamic_selection 0.4072, equal_weights 0.4029, exhaustive_selection 0.1625, forward_selection 0.1507, learned_weights 0.4936, stacking 0.3892, threshold 0.3204, top_k 0.1893 | 24952832 | – |
| 3 | – | – | 0.0727 | 0.0982 | – | 4354048 | – |
| 4 | – | – | 1.3924 | – | backward_elimination 0.1639, best_party 0.0636, cost_aware 0.0711, diversity_selection 0.2092, dynamic_selection 0.3473, equal_weights 0.5375, exhaustive_selection 0.1423, forward_selection 0.1515, learned_weights 0.3788, stacking 0.3495, threshold 0.3609, top_k 0.1436 | 23937024 | – |
| 5 | – | – | 0.0803 | 0.1566 | – | 4964352 | – |
| 6 | – | – | 2.4355 | 0.4721 | – | – | – |
| 7 | – | – | 1.1873 | – | backward_elimination 0.1804, best_party 0.0692, cost_aware 0.0666, diversity_selection 0.0629, dynamic_selection 0.2831, equal_weights 0.3180, exhaustive_selection 0.1722, forward_selection 0.0715, learned_weights 0.3066, stacking 0.3710, threshold 0.3330, top_k 0.1674 | 23998464 | – |
| 8 | – | – | 1.5060 | 0.4878 | – | – | – |
| 9 | – | – | 0.0797 | 0.1249 | – | 4988928 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
