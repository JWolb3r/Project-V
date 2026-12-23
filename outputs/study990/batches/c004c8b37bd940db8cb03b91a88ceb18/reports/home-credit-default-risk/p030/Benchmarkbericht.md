# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 6 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 7 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 8 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 11 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48570 | 0.91924 |
| 12 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48644 | 0.91913 |
| 14 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 16 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48873 | 0.91953 |
| 18 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01123 | -0.00007 |
| 2 | – | 7 | paired | -0.01123 | -0.00007 |
| 3 | – | 8 | paired | -0.01202 | -0.00011 |
| 4 | – | 8 | paired | -0.01202 | -0.00011 |
| 5 | – | 10 | paired | -0.01131 | +0.00020 |
| 6 | – | 7 | paired | -0.01123 | -0.00007 |
| 9 | – | 10 | paired | -0.01131 | +0.00020 |
| 11 | – | 10 | paired | -0.00458 | +0.00016 |
| 12 | – | 7 | paired | -0.01123 | -0.00007 |
| 13 | – | 8 | paired | -0.00455 | -0.00026 |
| 14 | – | 10 | paired | -0.01131 | +0.00020 |
| 15 | – | 8 | paired | -0.01202 | -0.00011 |
| 16 | – | 10 | paired | -0.01131 | +0.00020 |
| 17 | – | 7 | paired | -0.00147 | +0.00020 |
| 18 | – | 8 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.00353 | +0.00003 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2192 | 0.4638 | – | 7110656 | – |
| 2 | – | – | 1.0036 | 0.5247 | – | 6295552 | – |
| 3 | – | – | 1.4304 | 0.6381 | – | 6516736 | – |
| 4 | – | – | 1.4279 | 0.4873 | – | 8134656 | – |
| 5 | – | – | 1.4694 | 0.6117 | – | 7323648 | – |
| 6 | – | – | 1.2261 | 0.4768 | – | 6221824 | – |
| 7 | – | – | 12.6900 | 1.1460 | – | – | – |
| 8 | – | – | 18.7148 | 1.1746 | – | – | – |
| 9 | – | – | 2.5507 | 0.6610 | – | 7610368 | – |
| 10 | – | – | 23.1406 | 1.3831 | – | – | – |
| 11 | – | – | 3.4917 | 0.6140 | – | 23121920 | – |
| 12 | – | – | 1.0063 | 0.4641 | – | 5701632 | – |
| 13 | – | – | 5.8967 | 0.7383 | – | 22204416 | – |
| 14 | – | – | 1.4133 | 0.5351 | – | 6717440 | – |
| 15 | – | – | 1.3130 | 0.6147 | – | 7725056 | – |
| 16 | – | – | 0.9029 | 0.8110 | – | 6135808 | – |
| 17 | – | – | 4.7971 | 1.0334 | – | 29540352 | – |
| 18 | – | – | 1.5111 | 0.5713 | – | 8552448 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
