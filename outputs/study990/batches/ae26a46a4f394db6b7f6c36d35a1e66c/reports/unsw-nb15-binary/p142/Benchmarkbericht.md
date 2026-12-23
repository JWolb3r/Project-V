# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88903 | 0.89826 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90065 | 0.90962 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89799 | 0.90678 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88812 | 0.89682 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89563 | 0.90408 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89799 | 0.90678 |
| 2 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88817 | 0.89710 |
| 3 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.86014 | 0.87020 |
| 4 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 5 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88825 | 0.89907 |
| 6 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88606 | 0.89463 |
| 7 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89348 | 0.90178 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88606 | 0.89463 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88606 | 0.89463 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89348 | 0.90178 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90410 | 0.91307 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90403 | 0.91259 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89348 | 0.90178 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89348 | 0.90178 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.88876 | 0.89722 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90119 | 0.90949 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90403 | 0.91259 |
| 8 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89348 | 0.90178 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89135 | 0.89991 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89273 | 0.90156 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89135 | 0.89991 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89135 | 0.89991 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90253 | 0.91179 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90381 | 0.91282 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89135 | 0.89991 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89135 | 0.89991 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89895 | 0.90711 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89931 | 0.90760 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.90381 | 0.91282 |
| 9 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.89757 | 0.90576 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | -0.00212 | -0.00139 |
| 2 | best_party | 4 | paired | -0.00125 | -0.00024 |
| 2 | cost_aware | 4 | paired | -0.00212 | -0.00139 |
| 2 | diversity_selection | 4 | paired | -0.00212 | -0.00139 |
| 2 | dynamic_selection | 4 | paired | +0.01036 | +0.01112 |
| 2 | equal_weights | 4 | paired | +0.00770 | +0.00829 |
| 2 | exhaustive_selection | 4 | paired | -0.00212 | -0.00139 |
| 2 | forward_selection | 4 | paired | -0.00212 | -0.00139 |
| 2 | learned_weights | 4 | paired | -0.00216 | -0.00167 |
| 2 | stacking | 4 | paired | +0.00534 | +0.00558 |
| 2 | threshold | 4 | paired | +0.00770 | +0.00829 |
| 2 | top_k | 4 | paired | -0.00212 | -0.00139 |
| 3 | – | 4 | paired | -0.03015 | -0.02829 |
| 5 | – | 7 | paired | -0.00170 | +0.00091 |
| 6 | – | 1 | paired | -0.00476 | -0.00433 |
| 8 | backward_elimination | 1 | paired | +0.00266 | +0.00282 |
| 8 | best_party | 1 | paired | -0.00476 | -0.00433 |
| 8 | cost_aware | 1 | paired | -0.00476 | -0.00433 |
| 8 | diversity_selection | 1 | paired | +0.00266 | +0.00282 |
| 8 | dynamic_selection | 1 | paired | +0.01328 | +0.01411 |
| 8 | equal_weights | 1 | paired | +0.01321 | +0.01362 |
| 8 | exhaustive_selection | 1 | paired | +0.00266 | +0.00282 |
| 8 | forward_selection | 1 | paired | +0.00266 | +0.00282 |
| 8 | learned_weights | 1 | paired | -0.00206 | -0.00174 |
| 8 | stacking | 1 | paired | +0.01037 | +0.01053 |
| 8 | threshold | 1 | paired | +0.01321 | +0.01362 |
| 8 | top_k | 1 | paired | +0.00266 | +0.00282 |
| 9 | backward_elimination | 7 | paired | +0.00141 | +0.00175 |
| 9 | best_party | 7 | paired | +0.00278 | +0.00340 |
| 9 | cost_aware | 7 | paired | +0.00141 | +0.00175 |
| 9 | diversity_selection | 7 | paired | +0.00141 | +0.00175 |
| 9 | dynamic_selection | 7 | paired | +0.01259 | +0.01363 |
| 9 | equal_weights | 7 | paired | +0.01387 | +0.01466 |
| 9 | exhaustive_selection | 7 | paired | +0.00141 | +0.00175 |
| 9 | forward_selection | 7 | paired | +0.00141 | +0.00175 |
| 9 | learned_weights | 7 | paired | +0.00901 | +0.00894 |
| 9 | stacking | 7 | paired | +0.00937 | +0.00943 |
| 9 | threshold | 7 | paired | +0.01387 | +0.01466 |
| 9 | top_k | 7 | paired | +0.00763 | +0.00760 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00272 | +0.00301 |
| xgboost | party_local / backward_elimination | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00065 | +0.00106 |
| xgboost | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01220 | -0.01057 |
| xgboost | party_local / forward_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00065 | +0.00106 |
| xgboost | party_local / equal_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01159 | +0.01219 |
| xgboost | party_local / cost_aware | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00182 | -0.00133 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00065 | +0.00106 |
| xgboost | party_local / diversity_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00065 | +0.00106 |
| xgboost | party_local / learned_weights | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00159 | +0.00184 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01208 | +0.01295 |
| xgboost | party_local / threshold | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01159 | +0.01219 |
| xgboost | party_local / best_party | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00108 | -0.00039 |
| xgboost | party_local / stacking | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00836 | +0.00851 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.2364 | 2.3898 | – | – | – |
| 2 | – | – | 7.6475 | – | backward_elimination 1.1189, best_party 0.6071, cost_aware 1.1615, diversity_selection 1.0394, dynamic_selection 3.8560, equal_weights 4.1130, exhaustive_selection 1.2847, forward_selection 1.6108, learned_weights 4.5381, stacking 3.7757, threshold 4.2059, top_k 1.5015 | 24690688 | – |
| 3 | – | – | 0.0896 | 1.2041 | – | 3633152 | – |
| 4 | – | – | 5.5084 | 2.1584 | – | – | – |
| 5 | – | – | 0.1044 | 1.1023 | – | 3440640 | – |
| 6 | – | – | 0.1260 | 1.0381 | – | 4063232 | – |
| 7 | – | – | 7.8775 | 2.1970 | – | – | – |
| 8 | – | – | 7.7332 | – | backward_elimination 1.4455, best_party 0.6998, cost_aware 0.5273, diversity_selection 1.3977, dynamic_selection 4.3592, equal_weights 4.3309, exhaustive_selection 1.5573, forward_selection 1.8144, learned_weights 4.8183, stacking 4.1109, threshold 4.1971, top_k 1.5798 | 24379392 | – |
| 9 | – | – | 8.5977 | – | backward_elimination 1.0114, best_party 0.5594, cost_aware 1.0294, diversity_selection 0.9744, dynamic_selection 3.4631, equal_weights 4.3013, exhaustive_selection 1.5726, forward_selection 1.4585, learned_weights 5.8253, stacking 3.7074, threshold 5.1157, top_k 2.6992 | 25751552 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
