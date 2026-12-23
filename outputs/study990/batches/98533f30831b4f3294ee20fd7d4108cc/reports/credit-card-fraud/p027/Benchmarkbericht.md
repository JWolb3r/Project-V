# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.52565 | 0.99872 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61736 | 0.99886 |
| 4 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.68453 | 0.99898 |
| 5 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.79342 | 0.99909 |
| 6 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.63511 | 0.99877 |
| 7 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51216 | 0.99863 |
| 8 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.78952 | 0.99921 |
| 9 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.54968 | 0.99874 |
| 10 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58303 | 0.99877 |
| 11 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.58403 | 0.99879 |
| 12 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.76902 | 0.99916 |
| 13 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.69562 | 0.99896 |
| 14 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 15 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.61465 | 0.99882 |
| 16 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.51283 | 0.99870 |
| 17 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 18 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.80537 | 0.99926 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 14 | paired | -0.29475 | -0.00046 |
| 3 | – | 14 | paired | -0.20304 | -0.00032 |
| 4 | – | 2 | paired | -0.13588 | -0.00019 |
| 5 | – | 2 | paired | -0.02698 | -0.00009 |
| 6 | – | 14 | paired | -0.18529 | -0.00040 |
| 7 | – | 17 | paired | -0.30825 | -0.00054 |
| 8 | – | 17 | paired | -0.03088 | +0.00004 |
| 9 | – | 2 | paired | -0.27072 | -0.00044 |
| 10 | – | 17 | paired | -0.23738 | -0.00040 |
| 11 | – | 17 | paired | -0.23637 | -0.00039 |
| 12 | – | 17 | paired | -0.05138 | -0.00002 |
| 13 | – | 14 | paired | -0.12479 | -0.00021 |
| 15 | – | 2 | paired | -0.20576 | -0.00035 |
| 16 | – | 2 | paired | -0.30757 | -0.00047 |
| 18 | – | 14 | paired | -0.01503 | +0.00009 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.11238 | -0.00012 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.21506 | -0.00035 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.17351 | -0.00035 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.15441 | -0.00022 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.22267 | -0.00035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3177 | 0.2278 | – | 11698176 | – |
| 2 | – | – | 1.0699 | 0.2330 | – | – | – |
| 3 | – | – | 0.3247 | 0.1362 | – | 9965568 | – |
| 4 | – | – | 0.3787 | 0.2013 | – | 7852032 | – |
| 5 | – | – | 0.3579 | 0.1572 | – | 10907648 | – |
| 6 | – | – | 0.3686 | 0.1605 | – | 11264000 | – |
| 7 | – | – | 0.3560 | 0.2000 | – | 8343552 | – |
| 8 | – | – | 0.3554 | 0.1924 | – | 6365184 | – |
| 9 | – | – | 0.3535 | 0.1755 | – | 7708672 | – |
| 10 | – | – | 0.4058 | 0.1756 | – | 6221824 | – |
| 11 | – | – | 0.3281 | 0.2034 | – | 9183232 | – |
| 12 | – | – | 0.4577 | 0.1602 | – | 5591040 | – |
| 13 | – | – | 0.3602 | 0.1917 | – | 6455296 | – |
| 14 | – | – | 0.9706 | 0.1799 | – | – | – |
| 15 | – | – | 0.3903 | 0.1920 | – | 5591040 | – |
| 16 | – | – | 0.3673 | 0.1940 | – | 7688192 | – |
| 17 | – | – | 1.0355 | 0.2346 | – | – | – |
| 18 | – | – | 0.3149 | 0.1440 | – | 6488064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
