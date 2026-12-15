# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | naive_bayes | 123 | central | identity / 1 | 0.65693 | 0.84430 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63730 | 0.85812 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61822 | 0.86044 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63730 | 0.85812 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63200 | 0.86354 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.52230 | 0.88466 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59968 | 0.87924 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63730 | 0.85812 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63730 | 0.85812 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60139 | 0.87902 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57645 | 0.88754 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.59968 | 0.87924 |
| 2 | bank-marketing | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63200 | 0.86354 |
| 3 | bank-marketing | naive_bayes | 42 | central | identity / 1 | 0.64835 | 0.83789 |
| 4 | bank-marketing | naive_bayes | 456 | central | identity / 1 | 0.66278 | 0.84828 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65728 | 0.87040 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63601 | 0.86830 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65728 | 0.87040 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65728 | 0.87040 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55055 | 0.88588 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.62422 | 0.88057 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65728 | 0.87040 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65728 | 0.87040 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.63303 | 0.88190 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58322 | 0.88721 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65682 | 0.87935 |
| 5 | bank-marketing | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.65682 | 0.87935 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / backward_elimination (selektierter Predictor) | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61546 | 0.86708 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.51203 | 0.88444 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58198 | 0.87537 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.60438 | 0.87869 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.55584 | 0.88654 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58198 | 0.87537 |
| 6 | bank-marketing | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.64611 | 0.86586 |
| 7 | bank-marketing | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.57996 | 0.82650 |
| 8 | bank-marketing | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.58840 | 0.83103 |
| 9 | bank-marketing | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 0.61822 | 0.86044 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.01105 | +0.02024 |
| 2 | best_party | 3 | paired | -0.03013 | +0.02256 |
| 2 | cost_aware | 3 | paired | -0.01105 | +0.02024 |
| 2 | diversity_selection | 3 | paired | -0.01635 | +0.02566 |
| 2 | dynamic_selection | 3 | paired | -0.12605 | +0.04678 |
| 2 | equal_weights | 3 | paired | -0.04867 | +0.04136 |
| 2 | exhaustive_selection | 3 | paired | -0.01105 | +0.02024 |
| 2 | forward_selection | 3 | paired | -0.01105 | +0.02024 |
| 2 | learned_weights | 3 | paired | -0.04696 | +0.04114 |
| 2 | stacking | 3 | paired | -0.07190 | +0.04965 |
| 2 | threshold | 3 | paired | -0.04867 | +0.04136 |
| 2 | top_k | 3 | paired | -0.01635 | +0.02566 |
| 5 | backward_elimination | 4 | paired | -0.00550 | +0.02212 |
| 5 | best_party | 4 | paired | -0.02677 | +0.02002 |
| 5 | cost_aware | 4 | paired | -0.00550 | +0.02212 |
| 5 | diversity_selection | 4 | paired | -0.00550 | +0.02212 |
| 5 | dynamic_selection | 4 | paired | -0.11223 | +0.03760 |
| 5 | equal_weights | 4 | paired | -0.03856 | +0.03229 |
| 5 | exhaustive_selection | 4 | paired | -0.00550 | +0.02212 |
| 5 | forward_selection | 4 | paired | -0.00550 | +0.02212 |
| 5 | learned_weights | 4 | paired | -0.02975 | +0.03362 |
| 5 | stacking | 4 | paired | -0.07956 | +0.03893 |
| 5 | threshold | 4 | paired | -0.00596 | +0.03107 |
| 5 | top_k | 4 | paired | -0.00596 | +0.03107 |
| 6 | backward_elimination | 1 | paired | -0.01082 | +0.02156 |
| 6 | best_party | 1 | paired | -0.04147 | +0.02278 |
| 6 | cost_aware | 1 | paired | -0.01082 | +0.02156 |
| 6 | diversity_selection | 1 | paired | -0.01082 | +0.02156 |
| 6 | dynamic_selection | 1 | paired | -0.14490 | +0.04014 |
| 6 | equal_weights | 1 | paired | -0.07495 | +0.03107 |
| 6 | exhaustive_selection | 1 | paired | -0.01082 | +0.02156 |
| 6 | forward_selection | 1 | paired | -0.01082 | +0.02156 |
| 6 | learned_weights | 1 | paired | -0.05255 | +0.03439 |
| 6 | stacking | 1 | paired | -0.10109 | +0.04224 |
| 6 | threshold | 1 | paired | -0.07495 | +0.03107 |
| 6 | top_k | 1 | paired | -0.01082 | +0.02156 |
| 7 | – | 1 | paired | -0.07697 | -0.01780 |
| 8 | – | 4 | paired | -0.07438 | -0.01725 |
| 9 | – | 3 | paired | -0.03013 | +0.02256 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04320 | +0.03450 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01104 | +0.02610 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.03279 | +0.02178 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.12772 | +0.04151 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.05406 | +0.03491 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00912 | +0.02131 |
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.08418 | +0.04361 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.04309 | +0.03638 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00912 | +0.02131 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00912 | +0.02131 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.00912 | +0.02131 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.01089 | +0.02311 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / encoded_column / BALANCED | 3/3 | -0.06049 | -0.00417 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2241 | 0.0940 | – | – | – |
| 2 | – | – | 0.2857 | – | backward_elimination 0.0976, best_party 0.0549, cost_aware 0.1300, diversity_selection 0.1450, dynamic_selection 0.3053, equal_weights 0.1880, exhaustive_selection 0.0985, forward_selection 0.1210, learned_weights 0.2122, stacking 0.1414, threshold 0.1820, top_k 0.1145 | 5574656 | – |
| 3 | – | – | 0.2202 | 0.0852 | – | – | – |
| 4 | – | – | 0.2312 | 0.2065 | – | – | – |
| 5 | – | – | 0.2842 | – | backward_elimination 0.1332, best_party 0.0568, cost_aware 0.0934, diversity_selection 0.1534, dynamic_selection 0.1789, equal_weights 0.1489, exhaustive_selection 0.1475, forward_selection 0.1000, learned_weights 0.1371, stacking 0.2705, threshold 0.1319, top_k 0.0950 | 6291456 | – |
| 6 | – | – | 0.2329 | – | backward_elimination 0.1678, best_party 0.0599, cost_aware 0.1433, diversity_selection 0.1113, dynamic_selection 0.1201, equal_weights 0.2362, exhaustive_selection 0.1130, forward_selection 0.1215, learned_weights 0.1621, stacking 0.2335, threshold 0.1521, top_k 0.0918 | 5136384 | – |
| 7 | – | – | 0.0241 | 0.0483 | – | 335872 | – |
| 8 | – | – | 0.0241 | 0.0772 | – | 1540096 | – |
| 9 | – | – | 0.0278 | 0.0639 | – | 1040384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
