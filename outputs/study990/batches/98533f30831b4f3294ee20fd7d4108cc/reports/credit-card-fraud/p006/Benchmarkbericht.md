# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78282 | 0.99919 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.79640 | 0.99916 |
| 4 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.77845 | 0.99905 |
| 5 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.73209 | 0.99907 |
| 6 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.78903 | 0.99910 |
| 7 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.76450 | 0.99916 |
| 8 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.03759 | +0.00002 |
| 3 | – | 9 | paired | -0.02400 | -0.00002 |
| 4 | – | 2 | paired | -0.04195 | -0.00012 |
| 5 | – | 8 | paired | -0.08831 | -0.00011 |
| 6 | – | 8 | paired | -0.03137 | -0.00007 |
| 7 | – | 2 | paired | -0.05591 | -0.00002 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05595 | -0.00007 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03710 | -0.00004 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4555 | 0.1941 | – | 8056832 | – |
| 2 | – | – | 1.1906 | 0.2242 | – | – | – |
| 3 | – | – | 0.8778 | 0.2575 | – | 9781248 | – |
| 4 | – | – | 0.6701 | 0.2537 | – | 7217152 | – |
| 5 | – | – | 0.6097 | 0.2616 | – | 7471104 | – |
| 6 | – | – | 0.5972 | 0.2617 | – | 10444800 | – |
| 7 | – | – | 0.8005 | 0.2455 | – | 11558912 | – |
| 8 | – | – | 1.3305 | 0.2536 | – | – | – |
| 9 | – | – | 1.6838 | 0.2968 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
