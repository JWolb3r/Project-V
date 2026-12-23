# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48748 | 0.91930 |
| 2 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48610 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 5 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.48709 | 0.91930 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.00351 | -0.00008 |
| 2 | – | 8 | paired | -0.00418 | +0.00020 |
| 3 | – | 6 | paired | -0.01202 | -0.00011 |
| 5 | – | 4 | paired | -0.00311 | -0.00003 |
| 7 | – | 8 | paired | -0.01131 | +0.00020 |
| 9 | – | 8 | paired | -0.01131 | +0.00020 |
| 10 | – | 6 | paired | -0.01202 | -0.00011 |
| 11 | – | 4 | paired | -0.01123 | -0.00007 |
| 12 | – | 4 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.00360 | +0.00003 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.9992 | 1.0449 | – | 34807808 | – |
| 2 | – | – | 4.9661 | 0.7556 | – | 26255360 | – |
| 3 | – | – | 1.8421 | 0.8465 | – | 6070272 | – |
| 4 | – | – | 14.3834 | 1.2385 | – | – | – |
| 5 | – | – | 5.0637 | 0.7889 | – | 29614080 | – |
| 6 | – | – | 23.5415 | 1.7899 | – | – | – |
| 7 | – | – | 1.8146 | 0.5912 | – | 6107136 | – |
| 8 | – | – | 22.6019 | 1.5396 | – | – | – |
| 9 | – | – | 1.6795 | 0.9945 | – | 7663616 | – |
| 10 | – | – | 2.4890 | 0.6896 | – | 6221824 | – |
| 11 | – | – | 2.0713 | 0.7025 | – | 5701632 | – |
| 12 | – | – | 1.8979 | 0.5811 | – | 5701632 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
