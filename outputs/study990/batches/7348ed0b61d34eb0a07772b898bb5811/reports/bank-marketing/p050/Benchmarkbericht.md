# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65833 | 0.85945 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63343 | 0.85226 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53965 | 0.88267 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61297 | 0.87305 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64910 | 0.86785 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.53705 | 0.88201 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63343 | 0.85226 |
| 5 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65991 | 0.86398 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64968 | 0.87250 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64144 | 0.86409 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64144 | 0.86409 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65190 | 0.86221 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.54815 | 0.88311 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.59661 | 0.87416 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64968 | 0.87250 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64968 | 0.87250 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / learned_weights (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64930 | 0.87416 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.56371 | 0.88201 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64144 | 0.86409 |
| 6 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65190 | 0.86221 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66634 | 0.86885 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65833 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65833 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66634 | 0.86885 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52695 | 0.88278 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62187 | 0.87604 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66634 | 0.86885 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66634 | 0.86885 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66441 | 0.87018 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.52569 | 0.88002 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.65833 | 0.85945 |
| 7 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.66634 | 0.86885 |
| 8 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63343 | 0.85226 |
| 9 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64144 | 0.86409 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.00445 | +0.01117 |
| 5 | backward_elimination | 1 | paired | +0.00298 | +0.01968 |
| 5 | best_party | 1 | paired | -0.02350 | +0.00796 |
| 5 | cost_aware | 1 | paired | +0.00298 | +0.01968 |
| 5 | diversity_selection | 1 | paired | +0.00298 | +0.01968 |
| 5 | dynamic_selection | 1 | paired | -0.11727 | +0.03837 |
| 5 | equal_weights | 1 | paired | -0.04396 | +0.02875 |
| 5 | exhaustive_selection | 1 | paired | +0.00298 | +0.01968 |
| 5 | forward_selection | 1 | paired | +0.00298 | +0.01968 |
| 5 | learned_weights | 1 | paired | -0.00783 | +0.02355 |
| 5 | stacking | 1 | paired | -0.11988 | +0.03771 |
| 5 | threshold | 1 | paired | -0.02350 | +0.00796 |
| 5 | top_k | 1 | paired | +0.00298 | +0.01968 |
| 6 | backward_elimination | 3 | paired | +0.00133 | +0.03461 |
| 6 | best_party | 3 | paired | -0.00691 | +0.02621 |
| 6 | cost_aware | 3 | paired | -0.00691 | +0.02621 |
| 6 | diversity_selection | 3 | paired | +0.00355 | +0.02433 |
| 6 | dynamic_selection | 3 | paired | -0.10020 | +0.04523 |
| 6 | equal_weights | 3 | paired | -0.05174 | +0.03627 |
| 6 | exhaustive_selection | 3 | paired | +0.00133 | +0.03461 |
| 6 | forward_selection | 3 | paired | +0.00133 | +0.03461 |
| 6 | learned_weights | 3 | paired | +0.00095 | +0.03627 |
| 6 | stacking | 3 | paired | -0.08464 | +0.04412 |
| 6 | threshold | 3 | paired | -0.00691 | +0.02621 |
| 6 | top_k | 3 | paired | +0.00355 | +0.02433 |
| 7 | backward_elimination | 4 | paired | +0.00356 | +0.02057 |
| 7 | best_party | 4 | paired | -0.00445 | +0.01117 |
| 7 | cost_aware | 4 | paired | -0.00445 | +0.01117 |
| 7 | diversity_selection | 4 | paired | +0.00356 | +0.02057 |
| 7 | dynamic_selection | 4 | paired | -0.13583 | +0.03450 |
| 7 | equal_weights | 4 | paired | -0.04091 | +0.02776 |
| 7 | exhaustive_selection | 4 | paired | +0.00356 | +0.02057 |
| 7 | forward_selection | 4 | paired | +0.00356 | +0.02057 |
| 7 | learned_weights | 4 | paired | +0.00163 | +0.02190 |
| 7 | stacking | 4 | paired | -0.13709 | +0.03174 |
| 7 | threshold | 4 | paired | -0.00445 | +0.01117 |
| 7 | top_k | 4 | paired | +0.00356 | +0.02057 |
| 8 | – | 1 | paired | -0.02350 | +0.00796 |
| 9 | – | 3 | paired | -0.00691 | +0.02621 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01162 | +0.01511 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.04554 | +0.03093 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00262 | +0.02495 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00262 | +0.02495 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11777 | +0.03937 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00279 | +0.01902 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00262 | +0.02495 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00337 | +0.02153 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00175 | +0.02724 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.11387 | +0.03786 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01162 | +0.01511 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01162 | +0.01511 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00337 | +0.02153 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3016 | 0.1356 | – | – | – |
| 2 | – | – | 0.0546 | 0.0927 | – | 1314816 | – |
| 3 | – | – | 0.3387 | 0.0855 | – | – | – |
| 4 | – | – | 0.3422 | 0.1641 | – | – | – |
| 5 | – | – | 0.4253 | – | backward_elimination 0.1262, best_party 0.0559, cost_aware 0.0969, diversity_selection 0.0933, dynamic_selection 0.1982, equal_weights 0.1698, exhaustive_selection 0.0873, forward_selection 0.1635, learned_weights 0.3140, stacking 0.2050, threshold 0.0562, top_k 0.1076 | 6397952 | – |
| 6 | – | – | 0.2771 | – | backward_elimination 0.1501, best_party 0.0814, cost_aware 0.0322, diversity_selection 0.1080, dynamic_selection 0.1226, equal_weights 0.1037, exhaustive_selection 0.0776, forward_selection 0.1076, learned_weights 0.1157, stacking 0.2837, threshold 0.0795, top_k 0.1261 | 6434816 | – |
| 7 | – | – | 0.4178 | – | backward_elimination 0.1210, best_party 0.0800, cost_aware 0.0627, diversity_selection 0.1108, dynamic_selection 0.1823, equal_weights 0.2329, exhaustive_selection 0.0898, forward_selection 0.1140, learned_weights 0.1278, stacking 0.1359, threshold 0.0868, top_k 0.1188 | 5525504 | – |
| 8 | – | – | 0.0424 | 0.0744 | – | 2244608 | – |
| 9 | – | – | 0.0337 | 0.0670 | – | 90112 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
