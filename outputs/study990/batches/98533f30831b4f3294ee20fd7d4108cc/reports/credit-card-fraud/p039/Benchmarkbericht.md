# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51457 | 0.98676 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56331 | 0.98611 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 2 | credit-card-fraud | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 3 | credit-card-fraud | naive_bayes | 123 | central | identity / 1 | 0.54048 | 0.97909 |
| 4 | credit-card-fraud | naive_bayes | 42 | central | identity / 1 | 0.54048 | 0.97909 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.53402 | 0.99019 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56409 | 0.98650 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 5 | credit-card-fraud | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56425 | 0.98653 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.50835 | 0.98794 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55554 | 0.98464 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.54673 | 0.98188 |
| 6 | credit-card-fraud | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 7 | credit-card-fraud | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.55541 | 0.98460 |
| 8 | credit-card-fraud | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.56362 | 0.98618 |
| 9 | credit-card-fraud | naive_bayes | 456 | central | identity / 1 | 0.54048 | 0.97909 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | +0.02377 | +0.00744 |
| 2 | backward_elimination | 4 | paired | +0.02315 | +0.00709 |
| 2 | best_party | 4 | paired | +0.02315 | +0.00709 |
| 2 | cost_aware | 4 | paired | +0.02315 | +0.00709 |
| 2 | diversity_selection | 4 | paired | +0.02315 | +0.00709 |
| 2 | dynamic_selection | 4 | paired | -0.02591 | +0.00767 |
| 2 | equal_weights | 4 | paired | +0.00625 | +0.00279 |
| 2 | exhaustive_selection | 4 | paired | +0.02315 | +0.00709 |
| 2 | forward_selection | 4 | paired | +0.02315 | +0.00709 |
| 2 | learned_weights | 4 | paired | +0.02283 | +0.00702 |
| 2 | stacking | 4 | paired | -0.04081 | +0.01959 |
| 2 | threshold | 4 | paired | +0.00625 | +0.00279 |
| 2 | top_k | 4 | paired | +0.02315 | +0.00709 |
| 5 | backward_elimination | 3 | paired | +0.02377 | +0.00744 |
| 5 | best_party | 3 | paired | +0.02377 | +0.00744 |
| 5 | cost_aware | 3 | paired | +0.02377 | +0.00744 |
| 5 | diversity_selection | 3 | paired | +0.02377 | +0.00744 |
| 5 | dynamic_selection | 3 | paired | -0.00646 | +0.01110 |
| 5 | equal_weights | 3 | paired | +0.00625 | +0.00279 |
| 5 | exhaustive_selection | 3 | paired | +0.02377 | +0.00744 |
| 5 | forward_selection | 3 | paired | +0.02377 | +0.00744 |
| 5 | learned_weights | 3 | paired | +0.02361 | +0.00741 |
| 5 | stacking | 3 | paired | -0.04081 | +0.01959 |
| 5 | threshold | 3 | paired | +0.00625 | +0.00279 |
| 5 | top_k | 3 | paired | +0.02377 | +0.00744 |
| 6 | backward_elimination | 9 | paired | +0.01493 | +0.00551 |
| 6 | best_party | 9 | paired | +0.01493 | +0.00551 |
| 6 | cost_aware | 9 | paired | +0.01493 | +0.00551 |
| 6 | diversity_selection | 9 | paired | +0.01493 | +0.00551 |
| 6 | dynamic_selection | 9 | paired | -0.03213 | +0.00885 |
| 6 | equal_weights | 9 | paired | +0.00625 | +0.00279 |
| 6 | exhaustive_selection | 9 | paired | +0.01493 | +0.00551 |
| 6 | forward_selection | 9 | paired | +0.01493 | +0.00551 |
| 6 | learned_weights | 9 | paired | +0.01506 | +0.00555 |
| 6 | stacking | 9 | paired | -0.04081 | +0.01959 |
| 6 | threshold | 9 | paired | +0.00625 | +0.00279 |
| 6 | top_k | 9 | paired | +0.01493 | +0.00551 |
| 7 | – | 9 | paired | +0.01493 | +0.00551 |
| 8 | – | 4 | paired | +0.02315 | +0.00709 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.02150 | +0.00920 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02050 | +0.00666 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.00625 | +0.00279 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.04081 | +0.01959 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | +0.02062 | +0.00668 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0485 | 0.2568 | – | 11161600 | – |
| 2 | – | – | 0.7171 | – | backward_elimination 0.1272, best_party 0.1124, cost_aware 0.1152, diversity_selection 0.1134, dynamic_selection 0.2556, equal_weights 0.2101, exhaustive_selection 0.1035, forward_selection 0.1306, learned_weights 0.2459, stacking 0.2193, threshold 0.2575, top_k 0.1153 | 10424320 | – |
| 3 | – | – | 0.8311 | 0.4262 | – | – | – |
| 4 | – | – | 0.9221 | 0.2678 | – | – | – |
| 5 | – | – | 0.7472 | – | backward_elimination 0.1173, best_party 0.0954, cost_aware 0.1144, diversity_selection 0.1157, dynamic_selection 0.2830, equal_weights 0.3535, exhaustive_selection 0.1282, forward_selection 0.1313, learned_weights 0.2409, stacking 0.2822, threshold 0.2138, top_k 0.1035 | 11456512 | – |
| 6 | – | – | 0.5810 | – | backward_elimination 0.1785, best_party 0.1004, cost_aware 0.1137, diversity_selection 0.1139, dynamic_selection 0.2754, equal_weights 0.2491, exhaustive_selection 0.1683, forward_selection 0.1284, learned_weights 0.2209, stacking 0.2910, threshold 0.2013, top_k 0.1268 | 11333632 | – |
| 7 | – | – | 0.0437 | 0.2040 | – | 9080832 | – |
| 8 | – | – | 0.0413 | 0.3896 | – | 6955008 | – |
| 9 | – | – | 0.6395 | 0.2505 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
