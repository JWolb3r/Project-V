# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78738 | 0.98425 |
| 2 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80852 | 0.98556 |
| 3 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79416 | 0.98500 |
| 4 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77034 | 0.98337 |
| 5 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.82398 | 0.98675 |
| 6 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79802 | 0.98506 |
| 7 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79142 | 0.98475 |
| 8 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79244 | 0.98487 |
| 9 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.79329 | 0.98481 |
| 10 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 11 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.78538 | 0.98444 |
| 12 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.81509 | 0.98613 |
| 13 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.75490 | 0.98237 |
| 14 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.77034 | 0.98337 |
| 15 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.83268 | 0.98706 |
| 16 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.80216 | 0.98525 |
| 17 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 18 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.08977 | -0.00550 |
| 2 | – | 18 | paired | -0.07003 | -0.00419 |
| 3 | – | 17 | paired | -0.09063 | -0.00525 |
| 4 | – | 10 | paired | -0.10681 | -0.00638 |
| 5 | – | 17 | paired | -0.06081 | -0.00350 |
| 6 | – | 10 | paired | -0.07913 | -0.00469 |
| 7 | – | 10 | paired | -0.08573 | -0.00500 |
| 8 | – | 17 | paired | -0.09235 | -0.00538 |
| 9 | – | 18 | paired | -0.08525 | -0.00494 |
| 11 | – | 18 | paired | -0.09316 | -0.00531 |
| 12 | – | 18 | paired | -0.06345 | -0.00362 |
| 13 | – | 17 | paired | -0.12989 | -0.00787 |
| 14 | – | 18 | paired | -0.10820 | -0.00638 |
| 15 | – | 10 | paired | -0.04447 | -0.00269 |
| 16 | – | 17 | paired | -0.08263 | -0.00500 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10995 | -0.00652 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.07134 | -0.00421 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09485 | -0.00554 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08234 | -0.00488 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06895 | -0.00408 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5395 | 0.0943 | – | 4841472 | – |
| 2 | – | – | 0.5159 | 0.0987 | – | 4382720 | – |
| 3 | – | – | 0.3927 | 0.0944 | – | 2359296 | – |
| 4 | – | – | 0.5297 | 0.1188 | – | 3993600 | – |
| 5 | – | – | 0.3248 | 0.2549 | – | 2093056 | – |
| 6 | – | – | 0.2983 | 0.1165 | – | 24846336 | – |
| 7 | – | – | 0.3676 | 0.1464 | – | 6144000 | – |
| 8 | – | – | 0.5710 | 0.1314 | – | 2904064 | – |
| 9 | – | – | 0.7238 | 0.1342 | – | 24399872 | – |
| 10 | – | – | 3.9666 | 0.3992 | – | – | – |
| 11 | – | – | 0.5204 | 0.1282 | – | 4575232 | – |
| 12 | – | – | 0.8207 | 0.1229 | – | 5382144 | – |
| 13 | – | – | 0.2542 | 0.1092 | – | 5197824 | – |
| 14 | – | – | 0.3497 | 0.1213 | – | 4497408 | – |
| 15 | – | – | 0.5225 | 0.1386 | – | 5677056 | – |
| 16 | – | – | 0.3714 | 0.1169 | – | 24371200 | – |
| 17 | – | – | 3.3734 | 0.2700 | – | – | – |
| 18 | – | – | 4.1234 | 0.3648 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
