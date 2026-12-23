# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25019 | 0.32432 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62282 | 0.62288 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24226 | 0.31950 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62280 | 0.62286 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71187 | 0.71367 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 2 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 4 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.62290 | 0.62296 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55632 | 0.55873 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24253 | 0.31966 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55446 | 0.55696 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71488 | 0.71700 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 5 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55460 | 0.55707 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.36807 | 0.40225 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.54860 | 0.55180 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.24344 | 0.32021 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30431 | 0.35843 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.69483 | 0.69611 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 7 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.55448 | 0.55725 |
| 8 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 9 | paired | -0.37154 | -0.29749 |
| 2 | best_party | 9 | paired | +0.00117 | +0.00114 |
| 2 | cost_aware | 9 | paired | +0.00117 | +0.00114 |
| 2 | diversity_selection | 9 | paired | +0.00117 | +0.00114 |
| 2 | dynamic_selection | 9 | paired | +0.00109 | +0.00107 |
| 2 | equal_weights | 9 | paired | -0.37947 | -0.30232 |
| 2 | exhaustive_selection | 9 | paired | +0.00117 | +0.00114 |
| 2 | forward_selection | 9 | paired | +0.00117 | +0.00114 |
| 2 | learned_weights | 9 | paired | +0.00107 | +0.00104 |
| 2 | stacking | 9 | paired | +0.09013 | +0.09186 |
| 2 | threshold | 9 | paired | +0.00117 | +0.00114 |
| 2 | top_k | 9 | paired | +0.00117 | +0.00114 |
| 3 | – | 1 | paired | -0.06747 | -0.06507 |
| 4 | – | 9 | paired | +0.00117 | +0.00114 |
| 5 | backward_elimination | 1 | paired | -0.06747 | -0.06507 |
| 5 | best_party | 1 | paired | -0.06747 | -0.06507 |
| 5 | cost_aware | 1 | paired | -0.06747 | -0.06507 |
| 5 | diversity_selection | 1 | paired | -0.06747 | -0.06507 |
| 5 | dynamic_selection | 1 | paired | -0.06574 | -0.06341 |
| 5 | equal_weights | 1 | paired | -0.37953 | -0.30248 |
| 5 | exhaustive_selection | 1 | paired | -0.06747 | -0.06507 |
| 5 | forward_selection | 1 | paired | -0.06747 | -0.06507 |
| 5 | learned_weights | 1 | paired | -0.06760 | -0.06518 |
| 5 | stacking | 1 | paired | +0.09281 | +0.09486 |
| 5 | threshold | 1 | paired | -0.06747 | -0.06507 |
| 5 | top_k | 1 | paired | -0.06747 | -0.06507 |
| 6 | – | 8 | paired | -0.25364 | -0.21955 |
| 7 | backward_elimination | 8 | paired | -0.06723 | -0.06455 |
| 7 | best_party | 8 | paired | -0.06723 | -0.06455 |
| 7 | cost_aware | 8 | paired | -0.06723 | -0.06455 |
| 7 | diversity_selection | 8 | paired | -0.06723 | -0.06455 |
| 7 | dynamic_selection | 8 | paired | -0.07311 | -0.07000 |
| 7 | equal_weights | 8 | paired | -0.37827 | -0.30159 |
| 7 | exhaustive_selection | 8 | paired | -0.06723 | -0.06455 |
| 7 | forward_selection | 8 | paired | -0.06723 | -0.06455 |
| 7 | learned_weights | 8 | paired | -0.31740 | -0.26337 |
| 7 | stacking | 8 | paired | +0.07312 | +0.07431 |
| 7 | threshold | 8 | paired | -0.06723 | -0.06455 |
| 7 | top_k | 8 | paired | -0.06723 | -0.06455 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12798 | -0.10917 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10665 | -0.09449 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | +0.08536 | +0.08701 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16875 | -0.14237 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04451 | -0.04283 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37909 | -0.30213 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04592 | -0.04412 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.1195 | 3.5269 | – | – | – |
| 2 | – | – | 1.3592 | – | backward_elimination 4.1208, best_party 1.2498, cost_aware 1.1778, diversity_selection 1.7080, dynamic_selection 7.3521, equal_weights 7.3368, exhaustive_selection 1.5538, forward_selection 1.4322, learned_weights 7.9426, stacking 7.2522, threshold 1.9569, top_k 1.4698 | 25276416 | – |
| 3 | – | – | 0.0382 | 1.9449 | – | 4489216 | – |
| 4 | – | – | 0.0706 | 1.4065 | – | 4161536 | – |
| 5 | – | – | 1.1300 | – | backward_elimination 1.4590, best_party 1.7597, cost_aware 1.6426, diversity_selection 1.4060, dynamic_selection 6.5483, equal_weights 6.7483, exhaustive_selection 1.5609, forward_selection 1.6648, learned_weights 7.8115, stacking 7.3148, threshold 1.5426, top_k 1.5227 | 26034176 | – |
| 6 | – | – | 0.0503 | 1.6197 | – | 3743744 | – |
| 7 | – | – | 1.4167 | – | backward_elimination 1.2527, best_party 1.1673, cost_aware 1.5437, diversity_selection 1.1392, dynamic_selection 7.2176, equal_weights 7.1915, exhaustive_selection 1.1985, forward_selection 1.3286, learned_weights 5.8407, stacking 6.5301, threshold 1.1481, top_k 1.2331 | 24621056 | – |
| 8 | – | – | 1.0705 | 3.2605 | – | – | – |
| 9 | – | – | 1.3298 | 3.0137 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
