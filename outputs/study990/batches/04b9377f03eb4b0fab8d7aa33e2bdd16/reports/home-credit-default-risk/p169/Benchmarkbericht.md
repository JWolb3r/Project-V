# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | neural_network | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 2 | home-credit-default-risk | neural_network | 42 | central | identity / 1 | 0.50805 | 0.91743 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48067 | 0.91758 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48508 | 0.91747 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | neural_network | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47938 | 0.91930 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48253 | 0.91856 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49452 | 0.91758 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47938 | 0.91930 |
| 4 | home-credit-default-risk | neural_network | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49521 | 0.91748 |
| 5 | home-credit-default-risk | neural_network | 456 | central | identity / 1 | 0.50767 | 0.91596 |
| 6 | home-credit-default-risk | neural_network | 123 | central | identity / 1 | 0.50605 | 0.91820 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48268 | 0.91903 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49766 | 0.91836 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | neural_network | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 8 | home-credit-default-risk | neural_network | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49730 | 0.91838 |
| 9 | home-credit-default-risk | neural_network | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.52879 | 0.91397 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.01284 | +0.00005 |
| 3 | backward_elimination | 5 | paired | +0.02112 | -0.00198 |
| 3 | best_party | 5 | paired | +0.02112 | -0.00198 |
| 3 | cost_aware | 5 | paired | +0.02112 | -0.00198 |
| 3 | diversity_selection | 5 | paired | +0.02112 | -0.00198 |
| 3 | dynamic_selection | 5 | paired | -0.02870 | +0.00332 |
| 3 | equal_weights | 5 | paired | -0.02870 | +0.00332 |
| 3 | exhaustive_selection | 5 | paired | +0.02112 | -0.00198 |
| 3 | forward_selection | 5 | paired | +0.02112 | -0.00198 |
| 3 | learned_weights | 5 | paired | -0.02700 | +0.00163 |
| 3 | stacking | 5 | paired | -0.02259 | +0.00151 |
| 3 | threshold | 5 | paired | -0.02870 | +0.00332 |
| 3 | top_k | 5 | paired | +0.02112 | -0.00198 |
| 4 | backward_elimination | 2 | paired | -0.01284 | +0.00005 |
| 4 | best_party | 2 | paired | -0.01284 | +0.00005 |
| 4 | cost_aware | 2 | paired | -0.01284 | +0.00005 |
| 4 | diversity_selection | 2 | paired | -0.01284 | +0.00005 |
| 4 | dynamic_selection | 2 | paired | -0.02908 | +0.00184 |
| 4 | equal_weights | 2 | paired | -0.02867 | +0.00187 |
| 4 | exhaustive_selection | 2 | paired | -0.01284 | +0.00005 |
| 4 | forward_selection | 2 | paired | -0.01284 | +0.00005 |
| 4 | learned_weights | 2 | paired | -0.02552 | +0.00112 |
| 4 | stacking | 2 | paired | -0.01353 | +0.00015 |
| 4 | threshold | 2 | paired | -0.02867 | +0.00187 |
| 4 | top_k | 2 | paired | -0.01284 | +0.00005 |
| 7 | backward_elimination | 6 | paired | -0.00876 | +0.00018 |
| 7 | best_party | 6 | paired | -0.00876 | +0.00018 |
| 7 | cost_aware | 6 | paired | -0.00876 | +0.00018 |
| 7 | diversity_selection | 6 | paired | -0.00876 | +0.00018 |
| 7 | dynamic_selection | 6 | paired | -0.02708 | +0.00107 |
| 7 | equal_weights | 6 | paired | -0.02708 | +0.00107 |
| 7 | exhaustive_selection | 6 | paired | -0.00876 | +0.00018 |
| 7 | forward_selection | 6 | paired | -0.00876 | +0.00018 |
| 7 | learned_weights | 6 | paired | -0.02337 | +0.00083 |
| 7 | stacking | 6 | paired | -0.00840 | +0.00016 |
| 7 | threshold | 6 | paired | -0.02708 | +0.00107 |
| 7 | top_k | 6 | paired | -0.00876 | +0.00018 |
| 8 | – | 6 | paired | -0.00876 | +0.00018 |
| 9 | – | 5 | paired | +0.02112 | -0.00198 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02829 | +0.00208 |
| neural_network | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02815 | +0.00209 |
| neural_network | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01484 | +0.00061 |
| neural_network | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02815 | +0.00209 |
| neural_network | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.02530 | +0.00119 |
| neural_network | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |
| neural_network | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00016 | -0.00059 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2180 | 0.9330 | – | 8081408 | – |
| 2 | – | – | 579.7641 | 1.2695 | – | – | – |
| 3 | – | – | 344.5397 | – | backward_elimination 1.0029, best_party 1.1667, cost_aware 0.8571, diversity_selection 0.6302, dynamic_selection 3.6308, equal_weights 1.4197, exhaustive_selection 0.8607, forward_selection 0.4922, learned_weights 2.0403, stacking 2.7420, threshold 2.1087, top_k 1.0172 | 34787328 | – |
| 4 | – | – | 984.0361 | – | backward_elimination 0.8625, best_party 0.8894, cost_aware 1.1967, diversity_selection 0.9311, dynamic_selection 2.2755, equal_weights 1.3559, exhaustive_selection 0.5090, forward_selection 0.6837, learned_weights 2.1504, stacking 2.2610, threshold 1.3085, top_k 0.4992 | 26619904 | – |
| 5 | – | – | 430.8986 | 1.3358 | – | – | – |
| 6 | – | – | 599.7957 | 1.4827 | – | – | – |
| 7 | – | – | 330.7445 | – | backward_elimination 0.4563, best_party 0.7964, cost_aware 0.6456, diversity_selection 0.4692, dynamic_selection 2.1212, equal_weights 3.0227, exhaustive_selection 0.7226, forward_selection 0.9860, learned_weights 2.1292, stacking 2.2840, threshold 2.6121, top_k 0.4537 | 33873920 | – |
| 8 | – | – | 0.1114 | 0.6792 | – | 8065024 | – |
| 9 | – | – | 0.1759 | 0.8517 | – | 7655424 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
