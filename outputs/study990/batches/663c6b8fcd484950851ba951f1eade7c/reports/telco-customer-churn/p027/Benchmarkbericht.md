# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69812 | 0.78921 |
| 3 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64802 | 0.75727 |
| 4 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63262 | 0.77076 |
| 5 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62047 | 0.76153 |
| 6 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.57761 | 0.73314 |
| 7 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70202 | 0.78070 |
| 8 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52811 | 0.74308 |
| 9 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 10 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70277 | 0.78211 |
| 11 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.62356 | 0.75231 |
| 12 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.64990 | 0.75940 |
| 13 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63962 | 0.76437 |
| 14 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.72907 | 0.80625 |
| 15 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.65479 | 0.75444 |
| 16 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 17 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.71293 | 0.79844 |
| 18 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.70941 | 0.79418 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 16 | paired | -0.05212 | -0.02697 |
| 3 | – | 1 | paired | -0.08552 | -0.04897 |
| 4 | – | 16 | paired | -0.11762 | -0.04542 |
| 5 | – | 1 | paired | -0.11307 | -0.04471 |
| 6 | – | 9 | paired | -0.17197 | -0.07949 |
| 7 | – | 16 | paired | -0.04822 | -0.03549 |
| 8 | – | 1 | paired | -0.20543 | -0.06317 |
| 10 | – | 16 | paired | -0.04747 | -0.03407 |
| 11 | – | 9 | paired | -0.12602 | -0.06033 |
| 12 | – | 9 | paired | -0.09968 | -0.05323 |
| 13 | – | 1 | paired | -0.09392 | -0.04187 |
| 14 | – | 16 | paired | -0.02116 | -0.00994 |
| 15 | – | 9 | paired | -0.09479 | -0.05820 |
| 17 | – | 9 | paired | -0.03666 | -0.01419 |
| 18 | – | 1 | paired | -0.02413 | -0.01207 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10190 | -0.05465 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05696 | -0.02295 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11252 | -0.04921 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.05701 | -0.03241 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11753 | -0.05015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1549 | 0.0494 | – | – | – |
| 2 | – | – | 0.0548 | 0.0265 | – | 102400 | – |
| 3 | – | – | 0.0531 | 0.0243 | – | 131072 | – |
| 4 | – | – | 0.0474 | 0.0237 | – | 5378048 | – |
| 5 | – | – | 0.0421 | 0.0276 | – | 184320 | – |
| 6 | – | – | 0.0555 | 0.0296 | – | 28672 | – |
| 7 | – | – | 0.0505 | 0.0525 | – | 40960 | – |
| 8 | – | – | 0.0527 | 0.0290 | – | 20480 | – |
| 9 | – | – | 0.2145 | 0.0708 | – | – | – |
| 10 | – | – | 0.1297 | 0.0306 | – | 36864 | – |
| 11 | – | – | 0.0643 | 0.0326 | – | 5255168 | – |
| 12 | – | – | 0.0893 | 0.0341 | – | 20480 | – |
| 13 | – | – | 0.0821 | 0.0258 | – | 6643712 | – |
| 14 | – | – | 0.0500 | 0.0271 | – | 172032 | – |
| 15 | – | – | 0.0644 | 0.0282 | – | 0 | – |
| 16 | – | – | 0.2973 | 0.0378 | – | – | – |
| 17 | – | – | 0.0601 | 0.0258 | – | 20480 | – |
| 18 | – | – | 0.1118 | 0.0269 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
