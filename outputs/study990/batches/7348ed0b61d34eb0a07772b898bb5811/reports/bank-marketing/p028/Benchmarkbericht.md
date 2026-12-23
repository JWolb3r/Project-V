# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.49840 | 0.88345 |
| 6 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 7 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.60437 | 0.89196 |
| 8 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.50903 | 0.88345 |
| 9 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47260 | 0.88278 |
| 10 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47161 | 0.88256 |
| 11 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47459 | 0.88322 |
| 12 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61185 | 0.89152 |
| 13 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.52519 | 0.88134 |
| 14 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47031 | 0.88134 |
| 15 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.61318 | 0.89218 |
| 16 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.46893 | 0.88300 |
| 17 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47651 | 0.88345 |
| 18 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.47271 | 0.88311 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.12127 | -0.00586 |
| 5 | – | 3 | paired | -0.09180 | -0.00542 |
| 6 | – | 4 | paired | -0.13575 | -0.00785 |
| 7 | – | 4 | paired | -0.00031 | +0.00111 |
| 8 | – | 4 | paired | -0.09566 | -0.00741 |
| 9 | – | 4 | paired | -0.13209 | -0.00807 |
| 10 | – | 1 | paired | -0.13469 | -0.00829 |
| 11 | – | 3 | paired | -0.11561 | -0.00564 |
| 12 | – | 3 | paired | +0.02164 | +0.00265 |
| 13 | – | 1 | paired | -0.08111 | -0.00951 |
| 14 | – | 4 | paired | -0.13437 | -0.00951 |
| 15 | – | 1 | paired | +0.00688 | +0.00133 |
| 16 | – | 1 | paired | -0.13736 | -0.00785 |
| 17 | – | 1 | paired | -0.12979 | -0.00741 |
| 18 | – | 3 | paired | -0.11750 | -0.00575 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08216 | -0.00420 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.01993 | -0.00192 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12958 | -0.00711 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10738 | -0.00704 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.12722 | -0.00756 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2471 | 0.0582 | – | – | – |
| 2 | – | – | 0.0716 | 0.0325 | – | 1404928 | – |
| 3 | – | – | 0.2929 | 0.0664 | – | – | – |
| 4 | – | – | 0.3208 | 0.0551 | – | – | – |
| 5 | – | – | 0.1013 | 0.0301 | – | 5013504 | – |
| 6 | – | – | 0.0655 | 0.0322 | – | 290816 | – |
| 7 | – | – | 0.0780 | 0.0308 | – | 970752 | – |
| 8 | – | – | 0.0775 | 0.0269 | – | 5742592 | – |
| 9 | – | – | 0.1417 | 0.0299 | – | 1454080 | – |
| 10 | – | – | 0.0740 | 0.0303 | – | 6123520 | – |
| 11 | – | – | 0.0816 | 0.0293 | – | 1335296 | – |
| 12 | – | – | 0.0732 | 0.0314 | – | 1400832 | – |
| 13 | – | – | 0.1049 | 0.0302 | – | 86016 | – |
| 14 | – | – | 0.0587 | 0.0268 | – | 733184 | – |
| 15 | – | – | 0.0965 | 0.0307 | – | 311296 | – |
| 16 | – | – | 0.0717 | 0.0292 | – | 32768 | – |
| 17 | – | – | 0.0640 | 0.0288 | – | 466944 | – |
| 18 | – | – | 0.0616 | 0.0272 | – | 757760 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
